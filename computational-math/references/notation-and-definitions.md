# Notation and Definitions

Use this reference before drafting any answer that introduces mathematical
notation, defines an object by equation, or contains multiple displayed
equations.

## Choose the Output Mode

Use Unicode-screen mode for chat, CLI, and other direct responses unless the
user explicitly requests TeX/LaTeX. Use TeX mode when writing a `.tex` file or
when the user explicitly asks for TeX source. Do not mix the modes unless the
target format requires it.

In Unicode-screen mode:

- print mathematical glyphs directly, such as `α`, `θ`, `φ`, `∇`, `Δ`, `∂`, `∫`, `∑`,
  `√`, `≤`, `≥`, `≠`, `→`, `∞`, `ℝ`, and `ℂ`;
- never emit TeX math delimiters or commands such as dollar-delimited math,
  `\(...)`, `\[...]`, `\phi`, `\frac`, `\mathbf`, `\begin`, or `\tag`;
- use readable plain notation such as `w_θ(ξ)`, `∂u/∂t`, `‖u‖`, `Aᵀ`, and
  `(a + b)/(c + d)`; retain parentheses whenever a linearized fraction could
  be ambiguous;
- put `(1)`, `(2)`, and so on at the ends of numbered equation lines. Use a
  plain-text block only when it materially improves multiline alignment.

In TeX mode, emit valid TeX syntax and use `\label{...}` with `\eqref{...}`
according to the target file's conventions. These TeX instructions do not
authorize TeX source in ordinary screen output.

## Admit Only Necessary Symbols

Introduce a symbol only for:

- an independent unknown, parameter, state, observable, space, or operator; or
- a long compound expression reused enough to reduce reading effort.

Keep a short expression inline. Never name one gradient, Laplacian, divergence,
time derivative, curl, transpose, norm, trace, projection, sign change, or
other short rewrite. Delete every symbol that is not used materially after its
definition. In qualitative plans, prefer the user's notation and plain
language.

## Define Each Object Exactly Once

Within a declared scope:

- give every symbol one meaning;
- give every object assigned notation one canonical symbol;
- define every symbol at first use with relevant domain/codomain, dependence,
  space, index set, and assumptions;
- distinguish exact, discrete, time-level, updated, restricted, dimensional,
  and nondimensional objects visibly.

Any inline or displayed equality that introduces a symbol is a defining
equation. Move an inline definition used later into a numbered display. Give
each equation-defined object exactly one canonical number in Unicode-screen
mode or one canonical `\label{...}` in TeX mode. Treat later equivalent
formulas as identities, not second definitions with `:=`.

Number any displayed equality that establishes notation, including a
component/index convention such as
`[∇_θ w(θ; ξ)]ᵢₐ = ∂w_i(θ; ξ)/∂θₐ`. An operator application need not
receive an alias, but its displayed component convention still needs an
equation number and later-block references.

Use this Unicode-screen pattern:

```text
I(a) := ∫ exp(−a x²) dx over x ∈ (−∞, ∞).    (1)
```

At a later block, write “using `I(a)` defined in equation (1).”

## Keep Definitions Traceable

At the start of a contiguous calculation, cite every defining equation it
uses. A new heading, case, proof step, verification paragraph, or intervening
discussion starts a new block and requires a fresh citation. Repeated lines
inside one uninterrupted calculation do not. Put the citation in the lead-in
sentence before the first formula; “then,” “therefore,” and proximity do not
count.

Bound dummy variables may be reused only when their local scopes are
unmistakable. Reuse other symbols only after an explicit self-contained scope
reset with no possible cross-reference ambiguity. Qualify overloaded norms or
inner products by their space when context does not determine it.

## Run the Pre-Delivery Audit

Scan every “let,” “set,” “denote,” `:=`, equality introducing notation, and
nonstandard symbol. Maintain a temporary ledger:

| Symbol | Meaning | Defining equation | Later block references |
|---|---|---|---|

Reject the draft if any symbol is unnecessary, unused, undefined, overloaded,
renamed, defined twice, missing a defining-equation label, or missing a
required later reference. Revise until the audit passes; do not merely disclose
the notation defect. As a mechanical final check, inspect every displayed
equality for an unnumbered definition or convention, then inspect the first
formula of every calculation block for uncited equation-defined symbols.
