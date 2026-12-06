---
name: computational-math
description: Solve symbolic or numerical problems and develop mathematical proofs. Use for solver implementation and verification involving discretization, conditioning, stability, convergence, or conservation, including deal.II and CFD.
---

# Computational Math

Answer a short calculation directly. Carry restrictions from the original
expression through simplification and preserve exact values until an
approximation is useful. Follow the user's notation and requested depth.

## What establishes the result

Consult a linked reference when its details affect the answer.

- **Proof or derivation.** State the claim under the supplied hypotheses.
  Show the identities, boundary terms, or theorem hypotheses on which the
  conclusion depends. When a missing assumption changes the answer, give the
  cases or qualify the result. Disprove a false claim with an admissible
  counterexample. If the argument remains formal or incomplete, identify
  the first unsupported step. Cite inspected sources for specialized results
  or requested attribution. [Proofs and citations](references/rigor-and-citations.md) · [Weak forms and energy estimates](references/mathematical-derivation.md)
- **Notation.** Define each symbol once per scope and use one symbol per named
  object. Number reused defining equations and cite them in later calculation
  blocks. [Notation and definitions](references/notation-and-definitions.md) · [Symbolic computation and branches](references/symbolic-computation.md)
- **Numerical study.** Name the quantity, norm or scale, and what varied.
  Report the observed rate or balance. A theoretical guarantee needs a
  derivation or an applicable estimate. Attribute error to space, time,
  iteration, or roundoff only when a bound or comparison isolates it. To infer
  solution accuracy from a residual, account for conditioning.
  [Numerical analysis](references/numerical-analysis.md) · [Linear algebra](references/linear-algebra.md) · [Optimization and inverse problems](references/optimization-modeling.md)
- **Solver change.** Keep edits scoped to the requested behavior. Trace the
  affected term to the code that runs it. Choose a check that could expose the
  defect, such as testing a Jacobian action against differences of the residual
  or balancing mass against boundary fluxes and sources. Exercise the changed
  path in the project environment and report what ran.
  [deal.II implementation](references/dealii-implementation.md) · [CFD verification](references/cfd-verification.md)

## Computations and working files

Use the project's tools and check version-sensitive APIs against its installed
libraries. Run computations behind software-derived values and report the
inputs, precision, tolerances, or command needed to reproduce them. Identify
any consequential check that could not run.

Bundled helpers resolve from this skill directory and describe their inputs
with `--help`.

- Refinement rates from positive monotone scales and positive errors in CSV. [Convergence rates](scripts/convergence_rates.py)
- Drift and monotonicity of time series in CSV. [Conservation audit](scripts/conservation_audit.py)
- Dense and sparse matrix diagnostics with NumPy, plus SciPy for sparse or Matrix Market input. [Matrix diagnostics](scripts/matrix_diagnostics.py)

Keep results in chat unless the task calls for an artifact. Record scientific
simulations launched or imported for the user in their run register. The
simulation-runs skill handles this when available. Use a task-specific
temporary directory for scratch work. After its jobs stop, remove only your
own disposable outputs. Preserve user files, active runs, deliverables,
regression cases, and evidence needed to reproduce or continue the work.
Briefly report cleanup and any files retained because ownership is unclear.

## Equation format

In chat and CLI output, write literal Unicode math, for example ‖Ax − b‖₂ ≤ ε.
Use TeX commands and delimiters only for a TeX request or a `.tex` file.
Keep code identifiers and file syntax valid in their destination.
