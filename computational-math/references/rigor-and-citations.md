# Rigor and Citations

Use for requested proofs, substantial derivations, or theoretical stability,
convergence, and error guarantees. Scale exposition to the claim; an empirical
rate calculation does not need a theorem report.

## Establish the Claim

State the conclusion and its quantifiers, domain, and norm or topology. Include
the assumptions that matter: coefficient and parameter bounds, initial and
boundary compatibility, regularity, discretization, and parameter regimes.
Distinguish pointwise, almost-everywhere, weak, distributional, and probabilistic
statements when relevant.

Use [notation-and-definitions](notation-and-definitions.md) when notation is
substantial. Keep assumptions visible where used. A convenient extra
hypothesis gives a conditional result, not a proof of the original statement.

## Close the Argument

- Use lemmas when they clarify distinct dependencies, not for every algebraic
  step. Connect each intermediate result to the requested conclusion.
- Show consequential boundary, interface, and remainder terms before cancelling
  them; identify the condition behind each cancellation.
- Track constant dependence on mesh size, timestep, final time, parameters,
  and solution norms when making uniform estimates.
- Justify inequalities, absorption, differentiation, integration by parts,
  traces, compactness, and limit passages. For a substantive interchange of
  limits, derivatives, or integrals, state the relevant result and exhibit its
  hypotheses, such as an integrable dominating function.
- Label an argument formal if an existence, regularity, density, or limiting
  step is still needed. Symbolic simplification and numerical samples alone
  do not settle those steps.

## Use Theorems and Sources Precisely

For a substantive theorem, state the version needed, map its objects to the
problem, verify its hypotheses, and apply its conclusion with all restrictions.
Be explicit about variant-sensitive results such as Lax–Milgram, Babuška–Brezzi,
Céa, Lax–Richtmyer, Grönwall, and compactness theorems.

A self-contained elementary proof or directly derived estimate needs no
external citation. For specialized results, uncertain statements, precise
attribution, or requested references, inspect an authoritative source. Use
relevant supplied files, project bibliographies, and installed documentation;
search primary papers or official documentation when needed. Verify APIs
against the project's actual version.

Cite only details actually verified: author, title, edition/year, and the
inspected theorem, section, page, DOI, or URL as available. A search snippet or
remembered theorem number does not verify a source. Place citations beside the
claims they support and disclose mismatches between the source and the current
hypotheses.

If an essential result cannot be inspected or established independently, use
[reference acquisition](reference-acquisition.md). An unavailable citation does
not make a self-contained proof false. If validity depends on an unverified
theorem variant, identify that dependency and keep the conclusion conditional.

## Report What Was Established

For a requested proof or guarantee, clearly distinguish:

| Outcome | Meaning |
|---|---|
| Proved | The argument closes under the stated assumptions. |
| Proved under additional conditions | State the added conditions and the corrected claim separately. |
| Incomplete | Identify the first unclosed step; failure to find a proof is not a counterexample. |
| Disproved | Give a counterexample satisfying the assumptions and violating the conclusion. |

For a requested claim not proved as stated, explicitly say
`Proof status: FAILED`, or `Proof status: FAILED — claim disproved` for a
counterexample. Identify missing conditions. Otherwise plain prose is sufficient
unless the user requests a formal status report.
If correcting a disproved statement, report both its counterexample and the
separately proved correction. Do not collapse them into one ambiguous status.

When an argument does not close, explain the unsupported conclusion, the first
invalid or unjustified step, and the strongest result obtained. Identify repair
conditions as necessary, known sufficient, or merely candidates; propose the
smallest useful next step. Announce a known gap early instead of presenting a
long calculation as an unconditional proof.

Before delivery, match the final claim to the hypotheses, norm, constant
dependencies, boundary terms, and justified limiting steps. Fix notation issues
separately from evaluating logical validity.
