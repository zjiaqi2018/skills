#!/usr/bin/env python3
"""Report reproducible structural and numerical diagnostics for a matrix."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys
from typing import Any, Iterable

import numpy as np

try:
    import scipy.io
    import scipy.sparse
    import scipy.sparse.linalg
except ImportError:  # pragma: no cover - handled with a clear runtime error
    scipy = None  # type: ignore[assignment]


def load_matrix(path: Path) -> tuple[Any, str]:
    suffix = path.suffix.lower()
    if suffix == ".npy":
        return np.load(path, allow_pickle=False), "dense"
    if suffix == ".npz":
        if scipy is None:
            raise RuntimeError("SciPy is required to read sparse .npz files")
        return scipy.sparse.load_npz(path), "sparse"
    if suffix in {".mtx", ".mm"}:
        if scipy is None:
            raise RuntimeError("SciPy is required to read Matrix Market files")
        matrix = scipy.io.mmread(path)
        return matrix, "sparse" if scipy.sparse.issparse(matrix) else "dense"
    if suffix == ".csv":
        return np.loadtxt(path, delimiter=","), "dense"
    if suffix in {".txt", ".dat"}:
        return np.loadtxt(path), "dense"
    raise ValueError("supported formats: .npy, sparse .npz, .mtx/.mm, .csv, .txt/.dat")


def safe_float(value: Any) -> float | None:
    result = float(np.real(value))
    return result if math.isfinite(result) else None


def dense_diagnostics(matrix: np.ndarray, max_dense: int) -> dict[str, Any]:
    if matrix.ndim != 2:
        raise ValueError("matrix must be two-dimensional")
    rows, columns = matrix.shape
    finite = bool(np.isfinite(matrix).all())
    nnz = int(np.count_nonzero(matrix))
    frobenius = float(np.linalg.norm(matrix, ord="fro"))
    result: dict[str, Any] = {
        "storage": "dense",
        "shape": [int(rows), int(columns)],
        "dtype": str(matrix.dtype),
        "finite": finite,
        "nonzeros": nnz,
        "density": nnz / (rows * columns) if rows and columns else 0.0,
        "frobenius_norm": frobenius if math.isfinite(frobenius) else None,
    }
    if not finite or rows != columns:
        if finite and max(rows, columns) <= max_dense:
            result["rank"] = int(np.linalg.matrix_rank(matrix))
            singular = np.linalg.svd(matrix, compute_uv=False)
            result["largest_singular_value"] = safe_float(singular[0]) if len(singular) else None
            result["smallest_singular_value"] = safe_float(singular[-1]) if len(singular) else None
        return result

    difference = matrix - matrix.conj().T
    symmetry_residual = float(np.linalg.norm(difference, ord="fro"))
    result["relative_symmetry_residual"] = (
        symmetry_residual / frobenius if frobenius else symmetry_residual
    )

    if rows <= max_dense:
        singular = np.linalg.svd(matrix, compute_uv=False)
        result["rank"] = int(np.linalg.matrix_rank(matrix))
        result["largest_singular_value"] = safe_float(singular[0]) if len(singular) else None
        result["smallest_singular_value"] = safe_float(singular[-1]) if len(singular) else None
        result["condition_number_2"] = safe_float(np.linalg.cond(matrix))

        if result["relative_symmetry_residual"] <= 1e-10:
            eigenvalues = np.linalg.eigvalsh(matrix)
            result["smallest_eigenvalue"] = safe_float(eigenvalues[0])
            result["largest_eigenvalue"] = safe_float(eigenvalues[-1])
            try:
                np.linalg.cholesky(matrix)
                result["cholesky_succeeded"] = True
            except np.linalg.LinAlgError:
                result["cholesky_succeeded"] = False
        else:
            eigenvalues = np.linalg.eigvals(matrix)
            result["spectral_radius"] = safe_float(np.max(np.abs(eigenvalues)))
    else:
        result["dense_factorization_skipped"] = (
            f"dimension {rows} exceeds --max-dense={max_dense}"
        )
    return result


def sparse_diagnostics(matrix: Any, spectrum_k: int) -> dict[str, Any]:
    if scipy is None:
        raise RuntimeError("SciPy is required for sparse diagnostics")
    matrix = matrix.tocsr()
    rows, columns = matrix.shape
    finite = bool(np.isfinite(matrix.data).all())
    frobenius = float(scipy.sparse.linalg.norm(matrix))
    result: dict[str, Any] = {
        "storage": "sparse",
        "shape": [int(rows), int(columns)],
        "dtype": str(matrix.dtype),
        "finite": finite,
        "nonzeros": int(matrix.nnz),
        "density": matrix.nnz / (rows * columns) if rows and columns else 0.0,
        "frobenius_norm": frobenius if math.isfinite(frobenius) else None,
    }
    if not finite or rows != columns:
        return result

    difference = matrix - matrix.getH()
    symmetry_residual = float(scipy.sparse.linalg.norm(difference))
    relative_symmetry = symmetry_residual / frobenius if frobenius else symmetry_residual
    result["relative_symmetry_residual"] = relative_symmetry

    if rows >= 2 and relative_symmetry <= 1e-10 and spectrum_k > 0:
        k = min(spectrum_k, rows - 1)
        try:
            smallest = scipy.sparse.linalg.eigsh(
                matrix, k=k, which="SA", return_eigenvectors=False
            )
            largest = scipy.sparse.linalg.eigsh(
                matrix, k=k, which="LA", return_eigenvectors=False
            )
            result["estimated_smallest_eigenvalues"] = [
                safe_float(value) for value in np.sort(smallest)
            ]
            result["estimated_largest_eigenvalues"] = [
                safe_float(value) for value in np.sort(largest)
            ]
            result["likely_positive_definite"] = bool(np.min(smallest) > 0.0)
        except Exception as exc:  # iterative eigensolvers may not converge
            result["spectrum_estimation_error"] = str(exc)
    return result


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Inspect dense .npy/.csv/.txt matrices or sparse .npz/Matrix Market "
            "matrices and emit JSON diagnostics."
        )
    )
    parser.add_argument("matrix_file", type=Path)
    parser.add_argument(
        "--max-dense",
        type=int,
        default=500,
        help="maximum dimension for dense SVD/eigenvalue diagnostics (default: 500)",
    )
    parser.add_argument(
        "--spectrum-k",
        type=int,
        default=3,
        help="number of sparse extreme eigenvalue estimates per end (default: 3)",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    if args.max_dense < 1 or args.spectrum_k < 0:
        print("error: --max-dense must be positive and --spectrum-k nonnegative", file=sys.stderr)
        return 2
    try:
        matrix, storage = load_matrix(args.matrix_file)
        if storage == "sparse":
            result = sparse_diagnostics(matrix, args.spectrum_k)
        else:
            result = dense_diagnostics(np.asarray(matrix), args.max_dense)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
