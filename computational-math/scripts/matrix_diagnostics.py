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
        return np.loadtxt(path, delimiter=",", ndmin=2), "dense"
    if suffix in {".txt", ".dat"}:
        return np.loadtxt(path, ndmin=2), "dense"
    raise ValueError("supported formats: .npy, sparse .npz, .mtx/.mm, .csv, .txt/.dat")


def safe_float(value: Any) -> float | None:
    result = float(np.real(value))
    return result if math.isfinite(result) else None


def frobenius_norm(values: np.ndarray) -> float:
    """Scale magnitudes before squaring to avoid spurious under/overflow."""
    dtype = np.complex128 if np.iscomplexobj(values) else np.float64
    magnitudes = np.abs(np.asarray(values, dtype=dtype)).ravel()
    scale = float(magnitudes.max(initial=0.0))
    if scale == 0.0 or not math.isfinite(scale):
        return scale
    return scale * float(np.linalg.norm(magnitudes / scale))


def dense_diagnostics(
    matrix: np.ndarray,
    max_dense: int,
    symmetry_tolerance: float,
) -> dict[str, Any]:
    if matrix.ndim != 2:
        raise ValueError("matrix must be two-dimensional")
    rows, columns = matrix.shape
    if rows == 0 or columns == 0:
        raise ValueError("matrix dimensions must be nonzero")
    finite = bool(np.isfinite(matrix).all())
    nnz = int(np.count_nonzero(matrix))
    with np.errstate(over="ignore", invalid="ignore"):
        frobenius = frobenius_norm(matrix)
    result: dict[str, Any] = {
        "storage": "dense",
        "shape": [int(rows), int(columns)],
        "dtype": str(matrix.dtype),
        "finite": finite,
        "nonzeros": nnz,
        "density": nnz / (rows * columns) if rows and columns else 0.0,
        "frobenius_norm": frobenius if math.isfinite(frobenius) else None,
    }
    if not finite:
        result["advanced_diagnostics_skipped"] = "matrix contains non-finite entries"
        return result
    if not math.isfinite(frobenius):
        result["advanced_diagnostics_skipped"] = (
            "Frobenius norm overflowed; rescale the matrix"
        )
        return result
    if rows != columns:
        if max(rows, columns) <= max_dense:
            result["rank"] = int(np.linalg.matrix_rank(matrix))
            singular = np.linalg.svd(matrix, compute_uv=False)
            result["largest_singular_value"] = (
                safe_float(singular[0]) if len(singular) else None
            )
            result["smallest_singular_value"] = (
                safe_float(singular[-1]) if len(singular) else None
            )
        else:
            result["dense_factorization_skipped"] = (
                f"dimension {max(rows, columns)} exceeds --max-dense={max_dense}"
            )
        return result

    with np.errstate(over="ignore", invalid="ignore"):
        difference = matrix - matrix.conj().T
        symmetry_residual = frobenius_norm(difference)
    if not math.isfinite(symmetry_residual):
        result["advanced_diagnostics_skipped"] = (
            "symmetry residual overflowed; rescale the matrix"
        )
        return result
    result["relative_symmetry_residual"] = (
        symmetry_residual / frobenius if frobenius else symmetry_residual
    )
    result["hermitian_within_tolerance"] = bool(
        result["relative_symmetry_residual"] <= symmetry_tolerance
    )

    if rows <= max_dense:
        singular = np.linalg.svd(matrix, compute_uv=False)
        result["rank"] = int(np.linalg.matrix_rank(matrix))
        result["largest_singular_value"] = (
            safe_float(singular[0]) if len(singular) else None
        )
        result["smallest_singular_value"] = (
            safe_float(singular[-1]) if len(singular) else None
        )
        condition_number = float(np.linalg.cond(matrix))
        result["condition_number_2"] = (
            condition_number if math.isfinite(condition_number) else None
        )
        result["finite_condition_number"] = math.isfinite(condition_number)

        if result["hermitian_within_tolerance"]:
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


def sparse_diagnostics(
    matrix: Any,
    spectrum_k: int,
    symmetry_tolerance: float,
) -> dict[str, Any]:
    if scipy is None:
        raise RuntimeError("SciPy is required for sparse diagnostics")
    matrix = matrix.tocsr(copy=True)
    matrix.sum_duplicates()
    matrix.eliminate_zeros()
    rows, columns = matrix.shape
    if rows == 0 or columns == 0:
        raise ValueError("matrix dimensions must be nonzero")
    finite = bool(np.isfinite(matrix.data).all())
    with np.errstate(over="ignore", invalid="ignore"):
        frobenius = frobenius_norm(matrix.data)
    result: dict[str, Any] = {
        "storage": "sparse",
        "shape": [int(rows), int(columns)],
        "dtype": str(matrix.dtype),
        "finite": finite,
        "nonzeros": int(matrix.nnz),
        "density": matrix.nnz / (rows * columns) if rows and columns else 0.0,
        "frobenius_norm": frobenius if math.isfinite(frobenius) else None,
    }
    if not finite:
        result["advanced_diagnostics_skipped"] = "matrix contains non-finite entries"
        return result
    if not math.isfinite(frobenius):
        result["advanced_diagnostics_skipped"] = (
            "Frobenius norm overflowed; rescale the matrix"
        )
        return result
    if rows != columns:
        result["spectrum_estimation_skipped"] = "matrix is not square"
        return result

    with np.errstate(over="ignore", invalid="ignore"):
        difference = matrix - matrix.getH()
        symmetry_residual = frobenius_norm(difference.data)
    if not math.isfinite(symmetry_residual):
        result["advanced_diagnostics_skipped"] = (
            "symmetry residual overflowed; rescale the matrix"
        )
        return result
    relative_symmetry = (
        symmetry_residual / frobenius if frobenius else symmetry_residual
    )
    result["relative_symmetry_residual"] = relative_symmetry
    result["hermitian_within_tolerance"] = bool(relative_symmetry <= symmetry_tolerance)

    if rows == 1 and result["hermitian_within_tolerance"]:
        eigenvalue = safe_float(matrix[0, 0])
        result["estimated_smallest_eigenvalues"] = [eigenvalue]
        result["estimated_largest_eigenvalues"] = [eigenvalue]
        result["likely_positive_definite"] = bool(
            eigenvalue is not None and eigenvalue > 0.0
        )
    elif rows >= 2 and result["hermitian_within_tolerance"] and spectrum_k > 0:
        k = min(spectrum_k, rows - 1)
        try:
            spectral_matrix = matrix.asfptype()
            smallest = scipy.sparse.linalg.eigsh(
                spectral_matrix, k=k, which="SA", return_eigenvectors=False
            )
            largest = scipy.sparse.linalg.eigsh(
                spectral_matrix, k=k, which="LA", return_eigenvectors=False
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
    elif not result["hermitian_within_tolerance"]:
        result["spectrum_estimation_skipped"] = (
            "matrix is not Hermitian within --symmetry-tolerance"
        )
    else:
        result["spectrum_estimation_skipped"] = "--spectrum-k is zero"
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
    parser.add_argument(
        "--symmetry-tolerance",
        type=float,
        default=1e-10,
        help="relative Hermitian-residual tolerance (default: 1e-10)",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    if args.max_dense < 1 or args.spectrum_k < 0:
        print(
            "error: --max-dense must be positive and --spectrum-k nonnegative",
            file=sys.stderr,
        )
        return 2
    if not math.isfinite(args.symmetry_tolerance) or args.symmetry_tolerance < 0.0:
        print(
            "error: --symmetry-tolerance must be nonnegative and finite",
            file=sys.stderr,
        )
        return 2
    try:
        matrix, storage = load_matrix(args.matrix_file)
        if storage == "sparse":
            result = sparse_diagnostics(
                matrix,
                args.spectrum_k,
                args.symmetry_tolerance,
            )
        else:
            result = dense_diagnostics(
                np.asarray(matrix),
                args.max_dense,
                args.symmetry_tolerance,
            )
    except (OSError, ValueError, RuntimeError, np.linalg.LinAlgError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
