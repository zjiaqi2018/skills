# Rigor and Citations

Use this reference for every proof, multi-step mathematical derivation,
theorem-based claim, numerical stability/convergence argument, or error
estimate.

## Contents

- Statement contract
- Notation contract
- Stepwise proof protocol
- Theorem and citation protocol
- Proof-status decision
- Final audit

## Establish the Statement Contract

Before arguing:

1. State the claim with explicit quantifiers and conclusion.
2. List domains, coefficient/parameter bounds, initial and boundary
   compatibility, regularity, discretization assumptions, and the norm or
   topology of the result.
3. Define each symbol at first use, including relevant domain, codomain,
   dependence, space, index set, and convention.
4. Say whether statements hold pointwise, almost everywhere, weakly,
   distributionally, or in expectation.
5. Label every equation defining a symbol, operator, functional, sequence,
   residual, norm, energy, or auxiliary quantity.

A notation table may summarize definitions but never replace their first
occurrences.

## Enforce the Notation Contract

Read `notation-and-definitions.md` before drafting. Its symbol-admission,
unique-definition, equation-label, cross-reference, and pre-delivery audits are
mandatory. A proof with a failed notation audit cannot receive
`Proof status: PROVED`.

## Prove Step by Step

1. Split logically distinct steps into lemmas.
2. State the operation at each step and the hypothesis, definition, identity,
   prior lemma, or theorem that makes it legal.
3. Display boundary, interface, and remainder terms before simplifying them;
   identify each cancellation.
4. Name inequalities, verify their hypotheses, and track every constant's
   dependencies and independence.
5. Justify differentiation, integration by parts, compactness, limits,
   nonlinear passages, and exchanges of limits/integrals in the required
   topology. Name and cite the theorem that authorizes each non-elementary
   interchange; “absolute convergence permits” is not a theorem map.
6. Close every lemma and explicitly connect the lemmas to the quantified
   conclusion.

Label an argument `formal` when an existence, regularity, density, trace,
compactness, or limiting step is missing. A formal calculation, partial
estimate, computer-algebra check, or numerical experiment is not a proof.

## Map Theorems and Verify Citations

For each substantive theorem:

1. state the exact version and cite an inspected source beside its use;
2. map abstract objects to the current notation;
3. verify every hypothesis using stated assumptions or labeled estimates;
4. state the conclusion in current notation and every restriction it adds.

Do not invoke Lax--Milgram, Babuška--Brezzi, Céa, Lax--Richtmyer, Banach
fixed-point, Grönwall, or compactness results by name alone; variants differ.

Prefer primary sources, authoritative monographs or peer-reviewed papers, and
official software documentation. Report only metadata verified from the source:
author, title, edition/journal, year, and an inspected theorem/section/page or
DOI/URL. Never fabricate precision from memory or treat a search snippet as
verification.

Search user-provided files, the project bibliography, and local documentation
first; otherwise inspect the primary paper, publisher record, official
preprint, or official documentation. Verify both bibliographic metadata and the
theorem variant. If access remains blocked, use
`reference-acquisition.md` and ask the user for the smallest specific source
set needed.

## Decide Proof Status

End every requested proof, theorem-level derivation, stability/convergence
analysis, or error estimate with exactly one:

- `Proof status: PROVED`
- `Proof status: FAILED`
- `Proof status: FAILED — claim disproved`
- `Proof status: FAILED AS STATED; PROVED UNDER ADDITIONAL CONDITIONS`

Use `PROVED` only when definitions, theorem hypotheses, regularity, boundary
terms, estimates, limits, and citations close under the stated assumptions.
Use plain `FAILED` for an unclosed argument or missing hypothesis,
`FAILED — claim disproved` for a counterexample, and the conditional status
when added assumptions close a proof that fails as stated. Announce a known
failure near the beginning and repeat the exact status at the end.

If a counterexample disproves the original statement and a corrected theorem is
also proved, use the conditional status and include the counterexample. Reserve
`FAILED — claim disproved` for answers that do not prove a corrected theorem.

Render the selected status verbatim on its own plain line, with no bold,
italics, bullet marker, or terminal punctuation.

For every failed status, report:

1. the unproved conclusion;
2. the first failed or unjustified step;
3. every missing condition, where it is needed, and whether it is necessary,
   known sufficient, or only a candidate;
4. the strongest result established;
5. the smallest next action that could close or disprove the gap.

Never silently repair the statement or replace failure with “probably true,”
“appears stable,” “standard,” or “routine.”

## Run the Final Audit

Before delivery, verify:

- the complete audit in `notation-and-definitions.md`;
- matching claim, hypotheses, norm, and conclusion;
- complete theorem-hypothesis maps and verified citations;
- visible signs, boundary terms, constants, regularity, and restrictions;
- no formal, symbolic, or numerical evidence mislabeled as proof.

If any check fails, do not emit `Proof status: PROVED`.
