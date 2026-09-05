---
name: computational-math
description: Solve symbolic and numerical mathematics problems, develop proofs and error estimates, and implement or verify scientific solvers. Use when correctness depends on mathematical assumptions, conditioning, stability, convergence, or conservation, including finite elements, deal.II, and CFD. Routine code or document edits do not need this skill unless they change mathematical behavior.
---

# Computational Math

Produce mathematics and computations whose conclusions match their evidence.
Preserve the user's problem, notation, output format, and requested depth.

## Choose the Necessary Depth

- **Short calculation:** solve directly, state relevant domain restrictions,
  and make a useful check. Do not require reference loading, a notation ledger,
  software execution, or a proof report for elementary work.
- **Proof or substantial derivation:** identify the exact claim and assumptions;
  use [rigor-and-citations](references/rigor-and-citations.md). For many symbols
  or reused equations, also use
  [notation-and-definitions](references/notation-and-definitions.md).
- **Scientific code or numerical study:** inspect the existing formulation,
  project conventions, environment, and verification cases. Derive the terms
  being changed; select checks that can expose a wrong implementation.

Read a domain reference only when its guidance is needed. Combine relevant
references for coupled work; there is no mandatory reading order.

| Task | Reference |
|---|---|
| Exact algebra, calculus, branches, SymPy | [Symbolic computation](references/symbolic-computation.md) |
| Models, weak forms, energy estimates | [Mathematical derivation](references/mathematical-derivation.md) |
| Discretization, stability, convergence, error | [Numerical analysis](references/numerical-analysis.md) |
| Conditioning, eigenproblems, Krylov methods | [Linear algebra](references/linear-algebra.md) |
| Optimization, inverse problems, parameter estimation | [Optimization and modeling](references/optimization-modeling.md) |
| C++ finite elements with deal.II | [deal.II implementation](references/dealii-implementation.md) |
| CFD verification and conservation studies | [CFD verification](references/cfd-verification.md) |

## Preserve Mathematical Correctness

- Define symbols once per scope, including domains, dependencies, units, and
  spaces where they affect the result. Reuse the user's notation and avoid
  unnecessary aliases. Label reused defining equations and important results;
  reference them when the dependency would otherwise be unclear.
- Track branches, singularities, boundary terms, regularity, and constant
  dependencies. Preserve exact values until approximation is needed.
- Never silently add a hypothesis to prove the requested claim. If information
  is missing, handle cases or state a conditional result; ask only when the
  missing fact materially prevents useful progress.
- Justify substantive theorem uses and check their hypotheses. Cite inspected
  sources for specialized results or requested attribution; elementary,
  self-contained arguments do not require a literature search. Consult
  [reference acquisition](references/reference-acquisition.md) only if an
  essential source remains unavailable.
- Distinguish a proof, a formal argument, and symbolic or numerical evidence.
  Identify the first unresolved step or a counterexample when a proof does
  not close. Separate observed convergence rates from justified guarantees.
- Separate model, discretization, iteration, and roundoff error. A small
  algebraic residual does not establish solution accuracy; agreement with
  experiments addresses validation, not code verification.

## Compute and Check

Use SymPy for useful exact checks, NumPy/SciPy for numerical work, and the
project's established solver stack for implementation. Inspect installed
versions and version-sensitive APIs. Execute code behind reported computed
values; if execution is unavailable, distinguish unrun code from results.

Choose independent evidence appropriate to the claim: substitution into the
original relation, a reduced exact case, a directional derivative check,
manufactured solutions, refinement, or balances including sources and fluxes.
Record consequential inputs, precision, tolerances, and reproducible commands.

Resolve bundled paths from this `SKILL.md` directory, not the project's working
directory. Use the project Python environment and inspect a helper's `--help`
when its interface is unfamiliar.

| Helper | Input / dependency |
|---|---|
| [convergence_rates.py](scripts/convergence_rates.py) | CSV with positive monotone scales and positive errors; Python standard library |
| [conservation_audit.py](scripts/conservation_audit.py) | CSV with time and quantities; Python standard library |
| [matrix_diagnostics.py](scripts/matrix_diagnostics.py) | Dense or sparse matrix; NumPy, plus SciPy for sparse/Matrix Market input |

Helpers provide diagnostics, not proofs. Interpret tolerances, asymptotic range,
and conditioning before drawing conclusions.

## Present the Result

Default screen equations to readable Unicode math; use TeX when requested or
required by the target artifact. Preserve valid code and file syntax.

Lead with the result and include the assumptions, reasoning, checks, and
limitations needed to assess it. For proofs, make the conclusion and any gap
explicit. For code, report changes and actual validation results; include a
mathematics-to-code map when it clarifies a substantial formulation change.
Scale the report to the task instead of emitting every checklist.
