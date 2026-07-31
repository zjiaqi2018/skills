# Rigor and Citations

Use this reference for every proof, theorem-based derivation, numerical
analysis, stability/convergence argument, or error estimate.

## Establish the Contract

Before arguing:

1. State the quantified claim and exact conclusion.
2. List hypotheses: domains, coefficient and parameter bounds, initial/boundary
   compatibility, regularity, discretization assumptions, and the norm or
   topology of the result.
3. Define every symbol at first use. Give relevant domains, codomains,
   dependencies, spaces, index sets, and sign/normal/branch conventions.
4. Say whether statements hold pointwise, almost everywhere, weakly,
   distributionally, or in expectation.
5. Label every equation defining a symbol, functional, sequence, operator,
   residual, norm, energy, or auxiliary quantity.
6. Check that each symbol has exactly one meaning and each object assigned
   notation has one canonical symbol within the declared scope.

A later notation table may summarize definitions but cannot replace first-use
definitions.

## Keep Notation Unique, Minimal, and Traceable

Treat the notation ledger as a two-way uniqueness check:

- one symbol maps to one mathematical object and meaning;
- one object that is assigned notation has one canonical symbol, not several
  aliases; an inline expression need not receive a name;
- one equation is the canonical definition of an equation-defined object.

Do not use the same symbol for, for example, an exact solution and its discrete
approximation, a dimensional and nondimensional variable, or old and updated
iterates. Use distinguishable notation such as \(u\), \(u_h\), and \(u_h^n\),
and state each relationship. If an object is changed, restricted, or
specialized, assign new notation unless the scope makes the restriction
formally explicit. A later equivalent formula is an identity or
characterization, not a second definition with `:=`.

Locally bound dummy variables or indices may be reused in disjoint expressions
only when their scopes are unmistakable. Other reuse requires an explicit scope
reset, such as a separate self-contained example, with no cross-reference that
could create ambiguity. Standard overloaded norms or inner products are
acceptable only when their space is unmistakable; otherwise add a space
subscript. Never overload a symbol for unrelated roles or introduce a synonym
merely for stylistic variation.

Do not create shorthand for one standard operator application:

\[
\mathbf W_\theta(\boldsymbol\xi)
:=\nabla_\theta\mathbf w_\theta(\boldsymbol\xi),\qquad
L(u):=\Delta u,\qquad d(u):=\nabla\!\cdot u.
\]

Write the right-hand expressions directly. The same applies to a lone time
derivative, curl, transpose, norm, trace, projection, or other short familiar
operation. Introduce shorthand only when its expression is long, compound, or
nested **and** repeated enough to reduce cognitive load. A genuine mixed
unknown, state variable, or independently meaningful observable is not an
alias; neither is a reusable operator with its own domain, codomain, or
properties. State that role explicitly. Do not mirror code temporaries in the
mathematics.

Maintain a definition ledger:

| Symbol | Meaning | Defining equation |
|---|---|---|
| \(E^n\) | Discrete energy | equation (7) |

When a defined symbol reappears in prose or begins a new derivation block,
write, for example, “\(E^n\), defined in equation (7).” At the start of a
contiguous calculation, cite all definitions it uses; do not repeat citations
on every algebraic line. Cite again after intervening material or ambiguity.
Never reuse a symbol for a changed definition.

## Prove Step by Step

1. Split distinct ideas into lemmas.
2. At each step, state the operation and the hypothesis, definition, identity,
   earlier lemma, or theorem that makes it valid.
3. Display boundary, interface, and remainder terms before simplifying them.
4. Track constants and their dependencies.
5. For differentiation, integration by parts, limits, nonlinear passages, or
   exchanges of limit and integral, state the required regularity and
   convergence theorem.
6. Name each inequality used and verify its conditions.
7. Close every lemma, then connect the lemmas to the original conclusion.

Label an argument `formal` if existence, regularity, density, trace,
compactness, or another needed step is missing. A formal calculation, partial
estimate, computer-algebra check, or numerical experiment is not a proof.

## Apply Theorems with a Hypothesis Map

For each substantive theorem:

1. state the exact version and cite an inspected source;
2. map its abstract objects to the current notation;
3. verify every hypothesis using stated assumptions or cited equations;
4. state its conclusion in the current notation and any new restriction.

Do not invoke Lax--Milgram, Babuška--Brezzi, Céa, Lax--Richtmyer, Banach
fixed-point, Grönwall, or compactness results by name alone; variants differ.

## Analyze Numerical Claims Precisely

Define the continuous and discrete problems, spaces, operators, projections,
norms, mesh/timestep parameters, and regularity. Define consistency, stability,
and convergence separately. Specify the stability notion—energy, spectral,
contractive, inf-sup, entropy, linear/nonlinear, or otherwise—and whether it is
conditional.

Derive estimates line by line. Track restrictions and constants depending on
mesh size, timestep, parameters, Reynolds number, and final time. Distinguish:

- local truncation error from global error;
- algebraic residual from discretization error;
- semidiscrete from fully discrete and exactly solved algebraic results;
- an a priori theorem from an observed convergence study.

If a stability estimate leaves an uncontrolled term or unverified restriction,
the proof fails. Display that term and state the coercivity, sign, boundary,
regularity, CFL, mesh, timestep, or parameter condition that could close it.
Experiments may corroborate a theorem but cannot replace a missing step.

## Cite Verifiable Sources

Place citations beside the claims they support. Prefer primary sources,
authoritative monographs or papers, and official software documentation. Give
only metadata verified from the source: author, title, edition/journal, year,
and a theorem/section/page or DOI/URL when inspected. Never invent precise
details from memory.

Before using a source:

1. inspect user-provided files, the project bibliography, and local
   documentation;
2. otherwise open the primary paper, publisher record, official preprint, or
   official documentation—not just a search snippet;
3. verify the theorem variant and bibliographic metadata;
4. map its hypotheses to the proof.

If the necessary source remains inaccessible, do not present its citation as
verified. Ask the user for help using `reference-acquisition.md`.

## Decide and Report Proof Status

End with exactly one:

- `Proof status: PROVED`
- `Proof status: FAILED`
- `Proof status: FAILED — claim disproved`
- `Proof status: FAILED AS STATED; PROVED UNDER ADDITIONAL CONDITIONS`

Use `PROVED` only if definitions, theorem hypotheses, regularity, boundary
terms, estimates, limits, and citations all close under the stated hypotheses.
Do not silently add assumptions or replace failure with “probably true,”
“appears stable,” or “routine.”

Choose plain `FAILED` for an unclosed argument or missing hypothesis,
`FAILED — claim disproved` when a counterexample refutes the conclusion, and
the conditional status when added assumptions close a proof that fails as
stated. Announce a known failure near the beginning and repeat the exact status
at the end.

For every status containing `FAILED`, provide a failure ledger:

1. the unproved conclusion;
2. the first failed or unjustified step;
3. each missing condition, where it is needed, and whether it is necessary,
   known sufficient, or only a candidate;
4. the strongest result actually established;
5. the smallest next action that could close or disprove the gap.

## Final Audit

Before delivery, verify:

- all symbols have first-use definitions;
- every assigned symbol/object pair passes the two-way uniqueness check;
- every shorthand passes the long/compound-and-reused test;
- equation-defined symbols are labeled and cross-referenced;
- claim, hypotheses, norm, and conclusion match;
- theorem applications have complete hypothesis maps and real citations;
- signs, boundary terms, constants, regularity, and restrictions are visible;
- no formal, symbolic, or numerical evidence is called proof.

If any item fails, do not emit `Proof status: PROVED`.
