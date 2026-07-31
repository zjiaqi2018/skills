# Numerical Linear Algebra

Use this reference for matrix operations, eigenproblems, conditioning, linear
systems, Krylov methods, block systems, and preconditioning.

## Start with Structure

Record matrix:

- dimensions and sparsity;
- real or complex type;
- symmetric/Hermitian, skew, normal, triangular, banded, or block structure;
- positive definite, semidefinite, indefinite, singular, or rectangular status;
- known nullspaces and constraints;
- scaling and units;
- assembly origin and expected spectrum.

Do not choose a solver before establishing the properties it requires.

## Match Algorithms to Properties

- Use dense factorization only when problem size and memory permit.
- Preserve sparsity for PDE matrices.
- Use Cholesky or conjugate gradients only after justifying positive
  definiteness.
- Use MINRES for suitable symmetric indefinite systems and GMRES or another
  nonsymmetric Krylov method when symmetry is absent.
- Treat saddle-point and constrained systems through their block structure,
  nullspaces, and Schur complements.
- Choose eigenvalue methods according to symmetry, requested spectrum portion,
  and generalized versus standard form.
- For least squares, prefer orthogonal or rank-revealing approaches over normal
  equations when conditioning matters.

These are selection principles, not automatic prescriptions; use the actual
backend and preconditioner capabilities of the project.

## Distinguish Error Measures

For \(Ax=b\), report:

- absolute residual \(\|b-Ax\|\);
- relative or appropriately scaled residual;
- backward error when relevant;
- forward error only when a reference or condition estimate supports it.

A small residual can coexist with a large forward error for an ill-conditioned
problem. State norm choices and scaling.

## Diagnose Conditioning

- Check row/column magnitude disparities and physical-unit scaling.
- Estimate condition numbers only with methods appropriate to size and
  sparsity.
- Identify near-nullspace modes, pressure nullspaces, rigid-body modes, and
  disconnected components.
- Distinguish poor conditioning from nonnormal transient behavior.
- Compare iteration counts under mesh refinement to assess preconditioner
  scalability.

Run `../scripts/matrix_diagnostics.py --help` for supported dense and sparse
formats. Use full rank, condition, or dense spectrum calculations only for
moderate matrices. Set `--symmetry-tolerance` from the data scale and numerical
precision; a tolerance-based diagnostic does not prove exact symmetry or
positive definiteness.

## Verify Linear Algebra Implementations

- Test matrix-vector products against an independently assembled small case.
- Check symmetry through bilinear-form identities as well as stored entries.
- Use directional finite differences to verify Jacobian-vector products.
- Test nullspace vectors explicitly.
- Check solver results against a direct solve on a reduced problem.
- Record solver, preconditioner, restart, tolerance, iteration cap, and residual
  definition.
- For parallel matrices, verify ownership, ghost updates, compression/finalize
  operations, and reproducibility expectations.
