# Rigor and Citations

Use this reference for every mathematical proof, derivation, numerical-analysis
argument, stability analysis, or theorem-based claim. A polished chain of
formal manipulations is not automatically a proof.

## Contents

- Statement and notation contract
- Notation economy
- Definition-to-equation traceability
- Mandatory proof-status decision
- Step-by-step proof protocol
- Theorem application protocol
- Numerical and stability claims
- Citation protocol
- User-assisted reference acquisition
- Final rigor audit

## Establish the Statement and Notation Contract

Before the argument:

1. State the claim with explicit quantifiers and the exact conclusion.
2. List the hypotheses, including domain regularity, coefficient bounds,
   parameter ranges, initial and boundary compatibility, and solution
   regularity.
3. Define each symbol when it first appears. For a function or operator, give
   its domain, codomain, and relevant dependence; for a norm or inner product,
   identify its space; for indexed objects, define the index set.
4. State whether equalities and inequalities hold pointwise, almost
   everywhere, weakly, distributionally, or in expectation.
5. Fix conventions for signs, normals, traces, transforms, complex branches,
   and generic constants.
6. Assign a stable number or label to every equation that defines a symbol,
   operator, functional, sequence, residual, norm, energy, or auxiliary
   quantity.

Do not rely on a notation table to excuse an undefined first occurrence. A
notation table may summarize definitions after they have appeared in the text.

## Enforce Notation Economy

Prefer the original mathematical expression until a new symbol clearly reduces
the reader's workload. Do not introduce an alias solely because an expression
may be differentiated, estimated, or used more than once.

Never create shorthand for a single application of a standard operator, such
as

\[
\mathbf W_\theta(\boldsymbol\xi)
:=\nabla_\theta\mathbf w_\theta(\boldsymbol\xi),\qquad
L(u):=\Delta u,\qquad d(u):=\nabla\!\cdot u.
\]

Instead, write \(\nabla_\theta\mathbf w_\theta(\boldsymbol\xi)\),
\(\Delta u\), or \(\nabla\!\cdot u\) directly. Apply the same rule to a lone
time derivative, curl, transpose, norm, trace, projection, or other familiar
unary operation when the full expression remains short and readable.

Introduce a shorthand only when both conditions hold:

1. the defining expression is genuinely long, compound, nested, or contains
   several terms whose repetition obscures the argument; and
2. the symbol is reused enough that it reduces total cognitive load rather
   than creating another definition to remember.

An additional unknown in a mixed formulation, a physical state variable, an
observable, or a mathematical object with its own space, assumptions, equation,
or estimate is not merely shorthand and may be introduced even when its
formula is short. Explain that independent role at first use. For example, a
flux introduced as a mixed unknown is different from renaming \(\nabla u\) in
an otherwise primal formulation.

Do not mirror every code temporary in the mathematical notation. Before adding
a symbol, ask whether removing it makes the argument easier to read. If so,
remove it and use the underlying expression.

## Keep Equation-Defined Symbols Traceable

Maintain a definition ledger while writing:

| Symbol | Meaning | Defining equation |
|---|---|---|
| \(E^n\) | Discrete energy at time level \(n\) | equation (7) |

Use stable equation numbers or semantic labels. When a symbol defined by an
equation later appears in prose, a new section, or a new derivation block,
write “\(E^n\), defined in equation (7),” “the residual \(R_h\) from equation
(12),” or an equally explicit cross-reference. Never force the reader to search
for an unnumbered definition or rely on “as defined above.”

At the beginning of a contiguous calculation, cite all defining equations
needed by that calculation. Repeated occurrences within the same uninterrupted
calculation may then omit redundant references. Cite the definition again
after intervening material, when multiple similarly named objects exist, or
whenever the symbol's meaning could be ambiguous.

If a definition is changed, assign a new equation number and state explicitly
whether the new object replaces, specializes, or differs from the earlier one.
Do not reuse a symbol silently. For an equation imported from a source, retain
the source's equation number when available and cite the source; otherwise
assign a local label and say that it is a local restatement.

## Make a Mandatory Proof-Status Decision

Judge the requested claim against the hypotheses actually supplied or
explicitly accepted by the user. Do not repair the statement silently.

Use exactly one of these outcomes:

- `Proof status: PROVED`
- `Proof status: FAILED`
- `Proof status: FAILED — claim disproved`
- `Proof status: FAILED AS STATED; PROVED UNDER ADDITIONAL CONDITIONS`

Reserve `PROVED` for a closed argument whose definitions, theorem hypotheses,
regularity, boundary terms, estimates, limits, and citations have all passed
the final audit. A formal derivation, partial proof, numerical experiment,
computer-algebra check, or appeal to an unverified theorem is not enough.

When the status contains `FAILED`, give a failure ledger:

1. quote or restate the conclusion that was not established;
2. identify the first failed or unjustified proof step;
3. list every missing condition discovered, such as coefficient positivity,
   coercivity, continuity, inf-sup stability, solution regularity, compatible
   initial/boundary data, mesh shape regularity, a CFL restriction, compactness,
   an integrability bound, or a verified external theorem;
4. explain exactly where and why each condition is needed;
5. distinguish conditions proved necessary, known sufficient, and merely
   plausible candidates;
6. state the strongest result that was established before the failure;
7. give the smallest next action that could close or disprove the gap.

Do not postpone the status until after an apparently conclusive summary. Put it
prominently at the end, and also near the beginning when the requested claim is
false or a blocking condition is already known.

## Follow a Step-by-Step Proof Protocol

1. Split the conclusion into lemmas when distinct ideas are required.
2. At each step, state the operation and why it is legal under the hypotheses.
3. Cite the definition, previously proved lemma, algebraic identity, or theorem
   that justifies every nontrivial implication.
4. Display intermediate boundary, interface, and remainder terms before
   simplifying them.
5. Track constants and state their dependence and independence. Never reuse the
   same symbol for constants whose required dependencies conflict.
6. When taking a limit, identify the topology and justify compactness,
   convergence, interchange of limits/integrals, and passage through nonlinear
   terms.
7. When differentiating or integrating by parts, state the regularity or weak
   result that permits it.
8. Close each lemma explicitly, then show that the lemmas imply the original
   quantified conclusion.

Label a calculation `formal` when a required existence, regularity, density,
trace, compactness, or limiting argument has not been established. State the
missing step rather than concealing it.

## Apply Theorems with a Hypothesis Map

For every substantive theorem:

1. Name the theorem and state the exact version being used, or state the needed
   conclusion and all hypotheses if names vary across sources.
2. Map each abstract object in the theorem to the current object.
3. Verify each hypothesis individually; cite earlier equations or estimates.
4. State the resulting conclusion in the current notation.
5. Explain any restriction introduced by the theorem.

Do not invoke results such as Lax--Milgram, Babuška--Brezzi, Céa's lemma,
Lax--Richtmyer equivalence, Banach's fixed-point theorem, compactness results,
or Grönwall inequalities by name alone. Their variants have materially
different hypotheses and conclusions.

## Make Numerical and Stability Claims Rigorous

For a numerical method:

- define the continuous and discrete problems, approximation spaces, operators,
  projections, norms, mesh parameters, timestep, and regularity assumptions;
- define consistency, stability, and convergence separately before claiming
  them;
- state whether stability is linear/nonlinear, conditional/unconditional,
  energy, spectral, contractive, inf-sup, entropy, or another precise notion;
- derive the estimate line by line, including timestep, mesh, Reynolds-number,
  final-time, and parameter restrictions;
- distinguish local truncation error from global error and algebraic residual
  from discretization error;
- state whether a result is semidiscrete, fully discrete, or valid only for an
  exactly solved algebraic system;
- use a named equivalence or convergence theorem only after checking that its
  problem class, well-posedness, linearity, consistency, and stability
  hypotheses match;
- distinguish an a priori theorem from an observed convergence-rate study.

Numerical experiments may corroborate a theorem or expose a failure, but they
do not replace a missing analytical step.

For a stability proof, failure to define the stability notion, obtain a closed
bound, control every remainder, or satisfy every timestep/mesh/parameter
restriction requires `Proof status: FAILED`. Report the unresolved term and the
condition that would control or absorb it.

## Cite Necessary Theorems and References

Place a citation next to the theorem or result it supports and include a compact
reference list. Prefer, in order:

1. the original or primary source when attribution matters;
2. an authoritative monograph, peer-reviewed paper, or official documentation
   that states the exact variant used;
3. a reliable secondary source when the primary source is inaccessible.

Give enough information to verify the source: author, title, edition or journal,
year, and theorem/section/page or DOI/URL when verified. Check bibliographic
details against the actual source before reporting them. Do not invent a
theorem number, page, quotation, DOI, or URL from memory.

If no source can be inspected, state the result fully, label the bibliographic
pointer as unverified, and tell the user what must be checked. If the user
provides a required citation style or source corpus, follow it consistently.
Use direct quotations only when wording matters; otherwise paraphrase the
result accurately.

### Follow a Citation-Discovery Route

When the task requires external references:

1. Search user-provided papers, the project bibliography, and locally available
   documentation first.
2. If those are insufficient and source access is available, search an
   authoritative publisher or society record, the original paper, an author's
   official preprint, or official software documentation.
3. Open the source that states the result; a search-result snippet or a
   bibliography copied from another answer is not verification.
4. Check that the theorem variant, notation, hypotheses, and conclusion match
   the use in the proof.
5. Cross-check bibliographic metadata against the publisher, journal, DOI
   record, or official repository.
6. Record the exact theorem, section, equation, or page only after inspecting
   it, and link to the most direct stable source available.

If access is blocked, ask the user for the source or deliver a clearly marked
provisional proof with a citation-verification checklist. Do not downgrade an
unverified memory into an apparently precise citation.

### Request User-Provided References

When a necessary theorem statement or bibliographic detail remains inaccessible
after the citation-discovery route, ask the user for help before treating the
argument as complete. Do not ask for a vague collection of books or papers.
Request the smallest prioritized set of sources needed.

For each requested source, state:

- author, title, edition and year, DOI, or stable URL, using only details
  already verified;
- the theorem, section, or mathematical claim that must be checked;
- why that source is needed and which proof step it unlocks;
- an unambiguous suggested filename;
- the absolute destination obtained by resolving the active skill directory:
  `<active-skill-directory>/references/user-provided/<filename>`.

Use a request shaped like:

```text
I need your help obtaining a reference for [proof step].
Source: [verified identifying details; otherwise the non-fabricated details known]
Need to inspect: [theorem/result and hypotheses]
Please save it as: [absolute skill path]/references/user-provided/[filename]
Accepted form: searchable PDF, Markdown, or plain text.
Tell me the filename when it is ready, and I will verify it before continuing.
```

Create `references/user-provided/` if it is absent and the filesystem permits
it. Never ask the user to interpret or transcribe the theorem when they can
provide the source itself. If operating as a subagent without a direct user
channel, send the complete reference request to the parent agent.

After the user supplies a file:

1. inventory `references/user-provided/` and resolve the exact file;
2. inspect the theorem statement and nearby definitions, assumptions, and
   numbering;
3. verify bibliographic metadata from the supplied source;
4. map its hypotheses to the current proof;
5. cite the supplied source precisely and note any unresolved mismatch.

Treat an unreadable scan, partial excerpt, or secondary quotation as
insufficient for a precise theorem citation unless the limitation is disclosed.

## Run the Final Rigor Audit

Before delivering the answer, verify:

- every symbol is defined at first use;
- the claim, hypotheses, norm, and conclusion match;
- every theorem application has a complete hypothesis map;
- equality and inequality directions are valid;
- boundary terms, constants, regularity, and parameter restrictions are
  visible;
- no formal, symbolic, or numerical check is mislabeled as proof;
- every shorthand symbol represents a genuinely long or compound expression
  whose reuse justifies the added notation; no alias merely renames one
  standard operator application;
- every equation-defined symbol is labeled and later prose or derivation blocks
  point back to its defining equation;
- all citations are real, relevant, and sufficiently precise;
- remaining gaps or unverified references are explicitly identified.

If any item fails, do not emit `Proof status: PROVED`; use the applicable
`FAILED` status and include the failure ledger.
