---
name: computational-math
description: Solve and rigorously analyze mathematical problems; implement and verify scientific solvers. Use for equations, integrals, derivatives, symbolic math, proofs, linear algebra/eigenvalues, ODEs/PDEs, numerical/stability/convergence analysis, optimization/modeling, SymPy/NumPy/SciPy computation, deal.II finite elements, or CFD verification. Enforce unique traceable notation, theorem-backed arguments, and explicit proof failure when assumptions are insufficient.
---

# Computational Math

Produce auditable mathematics and software. Distinguish derivation,
discretization, algebraic solution, code/solution verification, and
experimental validation.

## Route Before Reasoning

Read the smallest applicable set:

| Request | Read |
|---|---|
| Equations, calculus, exact algebra, symbolic checks | `references/symbolic-computation.md` |
| Models, weak forms, nondimensionalization, energy estimates | `references/mathematical-derivation.md` |
| Numerical methods, stability, convergence, error analysis | `references/numerical-analysis.md` |
| Matrices, eigenproblems, Krylov methods, preconditioning | `references/linear-algebra.md` |
| Optimization, inverse problems, parameter estimation | `references/optimization-modeling.md` |
| C++ finite elements with deal.II | `references/dealii-implementation.md` |
| CFD code/solution verification or conservation studies | `references/cfd-verification.md` |

Also read `references/rigor-and-citations.md` for every proof, multi-step
mathematical derivation, theorem-based claim, or numerical
stability/convergence/error argument, including any claimed theoretical order
or guarantee. If a necessary source cannot be inspected, read
`references/reference-acquisition.md`; do not preload it.

Read `references/notation-and-definitions.md` before drafting any answer that
introduces a mathematical symbol, defines an object by equation, or contains
multiple displayed equations.

For coupled work, read only relevant files in this order: notation, rigor,
mathematical derivation, numerical analysis, linear algebra, implementation,
CFD verification.

## Execute an Evidence-First Workflow

1. State the target claim or quantity and its scope.
2. Record variables, domains, equations, data, constraints, units, ranges,
   regularity, and target norm or accuracy.
3. Ask when missing information would materially change the result; otherwise
   state a conservative assumption.
4. Derive before coding; expose boundary terms, signs, linearizations, and
   discrete operators.
5. Record inputs, versions, precision, tolerances, and reproducible commands.
6. Verify by substitution, residuals, invariants, limiting
   cases, manufactured solutions, or refinement studies as appropriate.
7. Separate proved facts, computed evidence, assumptions, and limitations.

## Enforce the Output Gates

For chat/CLI output, use Unicode math symbols and plain equation numbers; emit
no TeX commands or delimiters. Use TeX only when explicitly requested or
writing a `.tex` file. Follow the notation reference's two output modes.

Apply the necessity, uniqueness, definition-label, and cross-reference audit in
`references/notation-and-definitions.md`. Do not deliver with an unused,
undefined, overloaded, multiply defined, unnumbered, or untraceable symbol.
Scan every displayed equality for an unnumbered notation or component
convention.

Keep standard operator applications inline. Write `∇_θ w_θ(ξ)`, `Δ_θ w_i`,
and `∇·u` directly; never rename them as `W_θ`, `D_θ w`, `L(u)`, or
similar. Likewise, do not name a short residual such as `w_θ(ξ) − y` solely
to shorten a derivation. Require a new symbol to have an independent role or to
compress a genuinely long repeated expression.

Before each calculation block containing an equation-defined symbol, cite its
definition—for example, “using `I(a)` defined in equation (1).”
This includes the first formula after prose, a heading, case split, proof
step, or displayed result. Do not rely on proximity or “then.”

Never call a convergence order “usual,” “expected,” or “theoretical” without an
inspected source and complete hypothesis map. If none is available, label it
`Provisional target` and ask the user for the specific reference needed.

## Gate Proof Claims

Apply the exact proof-status decision and failure-ledger protocol in
`references/rigor-and-citations.md`. Never silently add a hypothesis, hide an
unclosed estimate, or call a formal, symbolic, or numerical check a proof. If
the proof fails, identify the first invalid step and the conditions needed to
repair it.

Cite inspected authoritative sources beside substantive theorem uses and map
every hypothesis. Never invent details. If a required source is unavailable,
ask the user for it and give the exact destination under
`references/user-provided/`.
Name and source any result used to exchange integrals, derivatives, or limits;
do not hide such a theorem behind “permits” or “therefore.”

## Compute Deliberately

- Use SymPy for exact work and identity checks.
- Use NumPy/SciPy for numerical prototypes, sparse systems, ODEs,
  optimization, and eigenproblems.
- Use the target project's deal.II version and conventions for production
  finite-element code.

Preserve exact values until approximation is necessary. Inspect
version-sensitive APIs, execute value-producing code, and preserve existing
architecture unless redesign is requested. Never confuse algebraic residual
with discretization error.

Use deterministic helpers when applicable:

| Helper | Purpose |
|---|---|
| `scripts/convergence_rates.py` | Pairwise/fitted refinement orders |
| `scripts/matrix_diagnostics.py` | Matrix structure, conditioning, spectrum |
| `scripts/conservation_audit.py` | Invariant drift and monotonicity |

Read `--help` before execution. Treat helper output as diagnostic evidence, not
mathematical proof.

## Deliver Reviewable Evidence

Include results, assumptions, method, and independent checks. Derivations need
labeled definitions, cross-references, theorem maps/citations, limitations, and
proof status. Code needs a mathematics-to-code map, changed files, commands,
and tests. CFD needs separate code verification, solution verification, and
experimental validation.
