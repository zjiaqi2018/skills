---
name: computational-math
description: Solve symbolic/numerical mathematics, prove claims, and implement or verify scientific solvers, including deal.II and CFD. Use for mathematical assumptions, conditioning, stability, convergence, or conservation; ordinary code/document edits need no mathematical workflow.
---

# Computational Math

Produce mathematics and computations whose conclusions match their evidence.
Follow the user's scope, notation, format, and depth; explicit user instructions
take precedence over this skill's defaults.

## Choose the Necessary Depth

- **Short calculation:** solve directly with relevant restrictions and a useful
  check; load references only if needed.
- **Proof/derivation:** state the claim and assumptions; use
  [rigor-and-citations](references/rigor-and-citations.md) and, for substantial
  notation, [notation-and-definitions](references/notation-and-definitions.md).
- **Scientific code/study:** inspect the formulation, environment, and project
  conventions; derive affected terms and check the changed behavior.

Read only relevant domain references; combine them for coupled work.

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

- Define each symbol once per scope, with relevant domains, dependencies,
  units, and spaces. Keep one canonical symbol per named object. Avoid aliases
  for simple operator applications. Number defining equations and cite them
  when reused in later calculation blocks.
- Derive step by step; justify branches, boundary terms, regularity, constant
  dependencies, and theorem hypotheses. Preserve exact values until
  approximation is needed.
- Never silently add hypotheses. Handle cases or state conditional results;
  ask when a missing fact prevents useful progress.
- Cite inspected sources for specialized results or requested attribution;
  elementary self-contained proofs need no search. Use
  [reference acquisition](references/reference-acquisition.md) when an essential
  source is unavailable.
- Distinguish proofs, formal arguments, and computational evidence. If a proof
  fails, say so and identify the first gap and missing conditions. Separate
  observed convergence from guarantees, and model/discretization/iteration/
  roundoff errors. A small residual alone does not establish solution accuracy.

## Compute and Check

Use SymPy, NumPy/SciPy, and the project's solver stack as appropriate. Check
version-sensitive APIs and execute code behind reported computed values.
Choose independent checks such as substitution, directional derivatives,
manufactured solutions, refinement, or balances with sources/fluxes. Record
consequential inputs, precision, tolerances, and commands.

Resolve bundled paths from this skill directory; use the project environment.
Inspect unfamiliar helper interfaces with `--help`.

| Helper | Input / dependency |
|---|---|
| [convergence_rates.py](scripts/convergence_rates.py) | CSV with positive monotone scales and positive errors; Python standard library |
| [conservation_audit.py](scripts/conservation_audit.py) | CSV with time and quantities; Python standard library |
| [matrix_diagnostics.py](scripts/matrix_diagnostics.py) | Dense or sparse matrix; NumPy, plus SciPy for sparse/Matrix Market input |

Interpret helper diagnostics using tolerances, asymptotic range, and conditioning.

## Limit Files and Clean Up

Answer in chat unless the task needs a persistent deliverable. Create only
necessary files; avoid unsolicited reports, plots, duplicate exports, or logs.
Prefer inline checks/stdout; put required scratch work in a task-specific
temporary directory and track its paths.

When diagnosis/debugging is finished, remove agent-created scratch scripts,
temporary logs, plots, and disposable run/build output that are no longer
needed after task-owned jobs stop. Preserve user files, pre-existing and active
job outputs, source changes, requested deliverables, regression tests, and
necessary scientific evidence. If work is unresolved, retain the scratch
evidence needed to continue. Delete only verified task-owned paths; avoid broad
globs or repository-wide cleanup. If
ownership is uncertain, retain the file and report it. Summarize cleanup briefly.

## Present the Result

Use Unicode screen math, with TeX only when requested or writing a `.tex` file.
Preserve valid code/file syntax.

Lead with the result, relevant assumptions, reasoning, checks, and limitations.
For proofs, state the conclusion and gaps; for code, report actual validation
and map substantial formulation changes to code. Keep reports proportional and
in the response unless a file is requested.
