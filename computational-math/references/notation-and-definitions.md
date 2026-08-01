# Notation and Definitions

Use before answers with new notation, equation-defined objects, or multiple
displayed equations.

## Choose the Output Mode

Default chat, CLI, and direct responses to Unicode-screen mode; use TeX only
when requested or targeting `.tex`. Print `θ`, `φ`, `∇`, `Δ`, `∂`, `∫`, `√`,
`≤`, `∞`, and `ℝ` directly; never spell Greek variables as `theta` or `phi`
outside code. Emit no TeX delimiters or commands such as dollar-delimited math,
`\(...)`, `\[...]`, `\phi`, `\frac`, `\begin`, or `\tag`.

Use unambiguous linear notation such as `w_θ(ξ)`, `∂u/∂t`, `‖u‖`, `Aᵀ`,
`x ∈ ℝⁿ ∖ {0}`, and `(a + b)/(c + d)`. End numbered screen equations with
`(1)`, `(2)`, and so on; use a plain-text block only for useful multiline
alignment. For example:

```text
I(φ) := ∫₀¹ exp(−φx²) dx.    (1)
```

In TeX mode, follow the target and use `\label{...}` with `\eqref{...}`. Never
mix modes or treat this exception as permission for screen TeX. Keep program
identifiers and file syntax valid; apply Unicode to surrounding prose and
equations.

## Admit Only Necessary Symbols

Introduce notation only for an independent object or a long compound expression
whose reuse improves readability. Never name one gradient, Laplacian,
divergence, derivative, curl, transpose, norm, trace, projection, or other short
rewrite. Delete unused symbols; prefer the user's notation and plain language.

## Define Each Object Exactly Once

Within each scope, give every symbol one meaning and every object assigned
notation one canonical symbol. At first use, define relevant domain/codomain,
dependence, space, index set, and assumptions. Visibly distinguish exact,
discrete, time-level, updated, restricted, dimensional, and nondimensional
objects.

Any inline or displayed equality that introduces a symbol is a defining
equation. Move an inline definition used later into a numbered display. Give
each equation-defined object exactly one canonical number in Unicode-screen
mode or one canonical `\label{...}` in TeX mode. Treat later equivalent
formulas as identities, not second definitions with `:=`.

Number any displayed equality that establishes notation, including a
component/index convention such as
`[∇_θ w(θ; ξ)]ᵢₐ := ∂w_i(θ; ξ)/∂θₐ    (2)`. Do not alias the operator
application, but number and later reference its component convention.

## Keep Definitions Traceable

At the start of a contiguous calculation, cite every defining equation it
uses. A heading, case, proof step, verification paragraph, or intervening prose
starts a new block and requires fresh citations. Cite before the first formula;
“then,” “therefore,” and proximity do not count. For example, write “using
`I(φ)` defined in equation (1).”

Reuse bound dummy variables only with unmistakable local scopes. Reuse other
symbols only after a self-contained scope reset. Qualify norms or inner
products by space when context does not determine it.

## Run the Pre-Delivery Audit

Scan every “let,” “set,” “denote,” `:=`, equality introducing notation, and
nonstandard symbol. Maintain a temporary ledger:

| Symbol | Meaning | Defining equation | Later block references |
|---|---|---|---|

Reject drafts containing unnecessary, unused, undefined, overloaded, renamed,
or multiply defined symbols, or any missing a defining-equation label or a
required later reference. Revise until the audit passes. Finally inspect each
displayed equality for unnumbered definitions and each calculation block for
uncited definitions.
