---
name: computational-math
description: Perform mathematical computation and develop verified scientific solvers. Use when the user asks to solve equations; compute integrals, derivatives, limits, or series; manipulate symbolic expressions; prove or check mathematical claims; perform matrix, eigenvalue, or linear-algebra operations; solve or analyze ODEs/PDEs; design numerical methods; optimize functions; build mathematical models; implement finite-element solvers with deal.II; or verify CFD simulations. Triggers include "solve equation", "integral", "derivative", "matrix", "eigenvalue", "differential equation", "optimization", "linear algebra", "symbolic math", "proof", "deal.II", "finite element", and "CFD verification". Use Python with SymPy, NumPy, and SciPy for auditable computations and C++ with deal.II for finite-element implementations.
---

# Computational Math

Solve mathematical problems and develop scientific software through explicit
assumptions, reproducible computation, and verification. Treat mathematical
derivation, numerical approximation, implementation, and physical validation as
distinct stages.

## Route the Task

Load only the references needed for the current request:

| Task | Read |
|---|---|
| Any proof, mathematical derivation, numerical/stability analysis, or theorem-based claim | `references/rigor-and-citations.md` |
| Model derivation, weak forms, nondimensionalization, energy estimates, proof construction | `references/mathematical-derivation.md` |
| Symbolic equations, calculus, exact algebra, symbolic checks | `references/symbolic-computation.md` |
| Discretization, truncation error, stability, convergence, ODE/PDE methods | `references/numerical-analysis.md` |
| Matrices, eigenproblems, conditioning, Krylov methods, preconditioning | `references/linear-algebra.md` |
| Optimization, inverse problems, parameter estimation, mathematical modeling | `references/optimization-modeling.md` |
| C++ finite-element implementation or debugging with deal.II | `references/dealii-implementation.md` |
| CFD code verification, solution verification, conservation, mesh/time studies | `references/cfd-verification.md` |

For coupled work, read the references in workflow order. For example, a new
deal.II Navier--Stokes solver normally requires mathematical derivation,
numerical analysis, deal.II implementation, and CFD verification.

## Classify the Requested Mode

Choose one primary mode and state it when the task is substantial:

- `compute`: obtain an exact or numerical mathematical result.
- `derive`: construct a model, weak form, discrete scheme, estimate, or proof.
- `analyze`: study consistency, stability, convergence, conditioning, or error.
- `implement`: create or modify executable Python or deal.II code.
- `debug`: isolate a mathematical, discretization, solver, or software defect.
- `verify`: test an implementation or computed solution against defined evidence.
- `model`: formulate an applied mathematical or optimization model.

If the requested result depends materially on an unspecified domain, parameter
range, boundary condition, function space, norm, discretization, tolerance, or
software version, ask for that item before committing to a result. Otherwise,
state a conservative assumption and continue.

## Use the Core Workflow

1. **Specify the problem.** Record variables, domains, equations, constraints,
   initial and boundary conditions, parameter ranges, units, regularity, and the
   requested output.
2. **Choose the representation.** Prefer exact symbolic objects when possible;
   identify when a numerical approximation is unavoidable.
3. **Derive before coding.** Expose transformations, weak forms, linearizations,
   signs, boundary terms, and discrete operators before implementing them.
4. **Select algorithms from structure.** Use symmetry, definiteness, sparsity,
   stiffness, conservation laws, and scale separation to guide method choice.
5. **Implement auditable computation.** Use SymPy for exact work, NumPy/SciPy
   for numerical prototypes, and the target project's deal.II version and
   conventions for production finite-element code.
6. **Verify independently.** Substitute symbolic results, check residuals and
   invariants, test limiting cases, and perform refinement or manufactured-
   solution studies where appropriate.
7. **Audit the proof status.** Attempt to close every logical and analytical
   step under the stated hypotheses; never silently add a condition.
8. **Report evidence.** Separate exact results, computed results, assumptions,
   observed evidence, unresolved risks, and recommended next checks.

## Declare Proof Status

For every requested proof, derivation with a theorem-level claim, or numerical
stability/convergence analysis, end with an explicit status:

- `Proof status: PROVED` only when every step is justified under the stated
  hypotheses.
- `Proof status: FAILED` whenever the requested conclusion cannot be
  established as stated. Use this status for a missing hypothesis, an unclosed
  estimate, an unjustified limit or regularity step, an inaccessible necessary
  theorem, circular reasoning, or reliance on symbolic/numerical evidence.
- If a counterexample shows the claim is false, write
  `Proof status: FAILED — claim disproved` and give the counterexample.
- If a proof works only after adding assumptions, write
  `Proof status: FAILED AS STATED; PROVED UNDER ADDITIONAL CONDITIONS`, then
  list those conditions before presenting the conditional conclusion.

Never replace `FAILED` with “probably true,” “appears stable,” “standard,” or
“the remaining details are routine.” After a failed proof, identify the first
unjustified step and list each missing condition, why it is needed, and whether
it is known sufficient or merely a candidate condition.

## Preserve Mathematical Integrity

- Define every symbol and state the domain and assumptions that make each
  operation valid.
- Define each variable, function, operator, space, norm, index, and parameter
  when it first appears. Include domains, codomains, and dependencies whenever
  they matter.
- Minimize notation. Do not introduce a new symbol merely to rename one
  application of a standard operator. Write
  \(\nabla_\theta\mathbf w_\theta(\boldsymbol\xi)\), \(\Delta u\), and
  \(\nabla\!\cdot u\) directly instead of defining aliases for them. Introduce
  shorthand only for a long, compound, or nested expression whose repeated use
  would otherwise impede the derivation. A genuine additional unknown or
  independently meaningful model quantity is not a shorthand alias, but state
  that role explicitly.
- Label every equation that defines a symbol. When that symbol is later
  reintroduced in prose or at the start of a new derivation block, cite its
  defining equation explicitly, for example, “the discrete energy \(E^n\)
  defined in equation (7).” Cite the relevant definitions once at the start of
  a contiguous calculation; do not burden every repeated algebraic occurrence
  inside that calculation with the same reference.
- Preserve conditional solutions, branch choices, singular cases, and parameter
  restrictions instead of silently selecting a convenient branch.
- Distinguish a formal derivation, a theorem-level proof, a computer-assisted
  check, and numerical evidence. Never label numerical agreement as proof.
- Treat a formal calculation, partial estimate, or plausible argument as a
  failed proof unless the user explicitly requested only that weaker artifact.
- For proofs and numerical or stability analyses, proceed step by step, justify
  every nontrivial implication, and map every cited theorem's hypotheses to the
  current problem before applying it.
- Cite the necessary theorem and an authoritative, verifiable source close to
  its use. Never invent theorem numbers, page numbers, authors, titles, or
  bibliographic details; mark an unverified citation explicitly.
- When a necessary source cannot be accessed or verified, ask the user whether
  they can provide it. Identify the exact source and theorem needed, explain
  what it supports, and give the absolute destination under
  `references/user-provided/`; do not present the citation as verified until
  the supplied file has been inspected.
- Check dimensions, signs, orientations, boundary terms, and limiting cases.
- Do not convert exact values to floating point before exact manipulation is
  complete.
- Measure both algebraic residuals and errors against known or independently
  constructed truth; do not treat a small solver residual as small
  discretization error.
- Never invent computed values. Run code when results depend on computation and
  report the command, inputs, precision, tolerances, and relevant versions.
- When modifying existing code, preserve its architecture and interfaces unless
  the user asks for redesign.

## Use the Computational Stack Deliberately

- **SymPy:** exact algebra, calculus, equation solving, series, symbolic
  differentiation, model manipulation, and independent identity checks.
- **NumPy:** array construction, dense numerical linear algebra, vectorized
  prototypes, and reproducible data processing.
- **SciPy:** sparse matrices, numerical integration, ODE solvers, optimization,
  eigenproblems, and iterative/direct solver prototypes.
- **deal.II:** production C++ finite-element assembly, constraints, adaptive
  meshes, block systems, nonlinear solves, and scalable PDE solvers.

Inspect installed package and deal.II versions before relying on version-
sensitive APIs. Prefer the existing repository's build commands, finite-element
choices, linear-algebra backend, and testing conventions.

## Use Deterministic Helpers

- Run `scripts/convergence_rates.py` for observed pairwise and fitted
  convergence orders from CSV refinement data.
- Run `scripts/matrix_diagnostics.py` for reproducible dense or sparse matrix
  structure, symmetry, rank, conditioning, and spectrum diagnostics.
- Run `scripts/conservation_audit.py` for drift summaries of mass, energy,
  momentum, or other time-series invariants.

Read each script's `--help` before execution. Treat its output as diagnostic
evidence, not as a substitute for mathematical reasoning.

## Produce Mode-Appropriate Outputs

| Mode | Minimum output |
|---|---|
| `compute` | Result, assumptions/domain, method, verification |
| `derive` | First-use definitions, defining-equation cross-references, hypotheses, stepwise derivation, theorem/source citations, final statement |
| `analyze` | Definitions and defining-equation cross-references, property and norm, hypotheses, stepwise argument, theorem/source citations, limitations |
| `implement` | Mathematical-to-code map, changed files, build/run command, tests |
| `debug` | Reproduction, competing hypotheses, evidence, root cause, targeted remedy |
| `verify` | Verification question, reference truth, refinement matrix, pass/fail criteria, results |
| `model` | Variables, objective/equations, constraints, units, identifiability, sensitivity plan |

For long derivations, use labeled equations and maintain a notation table. For
solver work, include a compact mapping from mathematical terms to code
components. For CFD verification, keep code verification, solution
verification, and experimental validation in separate sections.

## Coordinate with Academic Workflows

Use this skill for mathematical reasoning, computation, solver engineering, and
verification. Use an academic-research workflow for literature discovery,
citation management, manuscript drafting, or peer review. When both are needed,
complete and verify the technical artifact first, then hand its assumptions,
equations, computed evidence, and limitations to the writing workflow.
