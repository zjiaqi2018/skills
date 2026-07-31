---
name: computational-math
description: Rigorous mathematical derivation, computation, numerical analysis, solver implementation, and CFD verification. Use to solve equations; compute integrals or derivatives; do symbolic math, proofs, matrices, eigenvalues, linear algebra, differential equations, ODEs/PDEs, stability/convergence, optimization, or modeling; implement SymPy/NumPy/SciPy or deal.II solvers; or verify CFD. Requires traceable definitions and explicit proof failure when hypotheses are insufficient.
---

# Computational Math

Solve mathematical problems and build verified scientific software. Keep
derivation, numerical approximation, implementation, and physical validation
distinct.

## Load Only What the Task Needs

| Task | Read |
|---|---|
| Any proof, multi-step/theorem-based derivation, or stability/convergence/error analysis | `references/rigor-and-citations.md` |
| Models, weak forms, nondimensionalization, estimates | `references/mathematical-derivation.md` and the rigor reference |
| Symbolic equations, calculus, exact algebra | `references/symbolic-computation.md` |
| Numerical methods for algebraic systems, ODEs, or PDEs | `references/numerical-analysis.md` |
| Matrices, eigenproblems, conditioning, Krylov methods | `references/linear-algebra.md` |
| Optimization, inverse problems, parameter estimation | `references/optimization-modeling.md` |
| C++ finite elements with deal.II | `references/dealii-implementation.md` |
| CFD code/solution verification or conservation studies | `references/cfd-verification.md` |
| A necessary source cannot be inspected | `references/reference-acquisition.md` |

For coupled work, read the applicable references in workflow order. Do not load
all references by default.

## Follow the Core Workflow

1. **Specify:** state variables, domains, equations, data, constraints,
   parameters, units, regularity, and requested result.
2. **Derive:** expose transformations, weak forms, boundary terms,
   linearizations, and discrete operators before coding.
3. **Select:** choose methods from problem structure—symmetry, definiteness,
   sparsity, stiffness, conservation, and scale separation.
4. **Compute or implement:** preserve exact objects when possible; otherwise
   state precision, tolerances, discretization, and software versions.
5. **Verify independently:** use substitution, residuals, invariants, limiting
   cases, manufactured solutions, and refinement studies as appropriate.
6. **Report:** separate assumptions, proved facts, computed evidence,
   limitations, and next checks.

Ask for a materially missing domain, boundary condition, function space, norm,
parameter range, discretization, tolerance, or version when guessing would
change the result. Otherwise state a conservative assumption and continue.

## Enforce the Mathematical Contract

For every proof or numerical/stability/convergence argument, obey
`references/rigor-and-citations.md` and these nonnegotiable rules:

- Define each symbol at first use, including domains, codomains, dependencies,
  spaces, indices, and assumptions when relevant.
- Keep definitions unique within their declared scope: one symbol denotes one
  object, and every object assigned notation has one canonical symbol. Inline
  expressions need not be named. Define a symbol once; give exact, discrete,
  updated, restricted, or nondimensional variants visibly distinct notation.
- Label every equation that defines a symbol. When reintroducing that symbol in
  prose or a new derivation block, cite its defining equation. One citation at
  the start of a contiguous calculation is enough.
- Keep familiar short operations inline. Do not define an alias merely for one
  application of \(\nabla\), \(\Delta\), divergence, a time derivative, curl,
  transpose, norm, trace, or projection. Introduce shorthand only for a long,
  compound expression reused enough to improve readability. An independent
  unknown, physical quantity, or reusable operator with its own properties is
  allowed, but state its role.
- Derive step by step. State why every nontrivial operation is legal and map
  every cited theorem hypothesis to the present objects and assumptions.
- Cite an inspected, authoritative source near each substantive theorem use.
  Never invent bibliographic details. Numerical or symbolic agreement is
  evidence, not proof.

End each requested proof, theorem-level derivation, or stability/convergence
analysis with exactly one:

- `Proof status: PROVED`
- `Proof status: FAILED`
- `Proof status: FAILED — claim disproved`
- `Proof status: FAILED AS STATED; PROVED UNDER ADDITIONAL CONDITIONS`

Use `PROVED` only for a closed argument under the stated hypotheses. With any
failure, identify the first unjustified step, every missing condition and why
it is needed, the strongest established result, and the next action. Never
silently repair a claim or call a formal calculation a proof.

Use plain `FAILED` for an unclosed argument, `FAILED — claim disproved` when a
counterexample refutes it, and the conditional status when an added assumption
closes a proof that fails as stated. If failure is already known, announce it
near the beginning and repeat the status at the end.

If a required theorem or citation cannot be verified, ask whether the user can
provide it. Read `references/reference-acquisition.md`, request the precise
source, and give its destination under
`references/user-provided/`.

## Use Computation Deliberately

- **SymPy:** exact algebra, calculus, symbolic solving, series, Jacobians, and
  identity checks.
- **NumPy/SciPy:** numerical linear algebra, sparse systems, integration, ODEs,
  optimization, eigenproblems, and prototypes.
- **deal.II:** production finite-element assembly, constraints, adaptivity,
  block systems, nonlinear solves, and scalable PDE solvers.

Inspect versions before using version-sensitive APIs. Run computations when
reported values depend on them; record inputs, precision, tolerances, command,
and relevant versions. Never fabricate computed values or confuse algebraic
residual with discretization error.

Available deterministic helpers:

- `scripts/convergence_rates.py`
- `scripts/matrix_diagnostics.py`
- `scripts/conservation_audit.py`

Read `--help` before use and treat helper output as diagnostic evidence.

## Deliver the Right Evidence

| Work | Include |
|---|---|
| Computation | Result, domain/assumptions, method, verification |
| Derivation or analysis | Definitions, equation cross-references, hypotheses, stepwise argument, theorem citations, proof status |
| Implementation | Mathematical-to-code map, changed files, build/run commands, tests |
| Debugging | Reproduction, tested hypotheses, evidence, root cause, remedy |
| Verification | Reference truth, study matrix, acceptance criteria, results |
| Modeling | Variables, equations/objective, constraints, units, identifiability, sensitivity |

For CFD, distinguish code verification, solution verification, and experimental
validation. Use academic-research workflows for literature discovery,
manuscript writing, or peer review; hand them only verified technical results
with assumptions and limitations.
