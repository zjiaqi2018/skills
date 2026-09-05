# Notation and Definitions

Use for substantial derivations with many symbols or reused equations. Keep
short calculations readable without turning them into a notation audit.

## Output Mode

Default chat and CLI equations to Unicode: `θ`, `φ`, `∇`, `Δ`, `∂`, `∫`, `√`,
`≤`, `∞`, and `ℝ`. Use unambiguous notation such as `w_θ(ξ)`, `∂u/∂t`,
`‖u‖`, `Aᵀ`, `x ∈ ℝⁿ ∖ {0}`, and `(a + b)/(c + d)`. Avoid raw TeX commands
or delimiters in this mode. Preserve valid program identifiers and file syntax.

Use plain equation numbers when equations are referenced later:

```text
I(φ) := ∫₀¹ exp(−φx²) dx,  φ ∈ ℝ.    (1)
```

Use TeX when the user requests it or the target artifact requires it, with
`\label{...}` and `\eqref{...}` where supported. Keep notation consistent within
the target format; use a plain-text block only when multiline alignment helps.

## Define and Reuse Notation

- Give each symbol one meaning within its scope and each named object a
  canonical symbol. Prefer the user's conventions; explain necessary changes.
- Define relevant domain, codomain, dependence, function space, index range,
  and assumptions at first use. Qualify norms and inner products when context
  does not determine them.
- Distinguish exact, discrete, time-level, updated, dimensional, and
  nondimensional objects.
- Introduce an auxiliary symbol when it has an independent mathematical role
  or materially simplifies reuse. Prefer `∇_θ w_θ(ξ)` or `∇·u` to a one-use
  alias. A residual or operator central to an algorithm can warrant a name
  even when its expression is short.
- Number defining equations reused across a derivation and results cited
  later. Inline definitions and intermediate equalities need no number unless
  they need a later cross-reference.
- Refer back to definitions at a nonlocal use, scope change, or possible
  ambiguity. Do not repeat a definition citation before every nearby formula.

Reuse dummy variables only with clear local scopes. Treat equivalent formulas
as identities, not competing definitions.

## Check Traceability

Before delivering a substantial derivation, check for undefined or overloaded
symbols, unused aliases, ambiguous dependencies, and broken equation references.
For a long argument, a private symbol ledger can help; show a notation table
only if useful to the reader or requested.

If the user explicitly requests an equation-by-equation notation audit, give
every equation-defined object a canonical label and cite it at the start of
each calculation block that uses it. Otherwise, use the proportional rules
above. Notation defects call for editing; they do not by themselves disprove a
mathematical claim.
