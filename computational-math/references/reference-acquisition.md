# Reference Acquisition

Load this file only when a proof needs a theorem statement or bibliographic
detail that cannot be inspected through available local or authoritative
sources.

## Ask the User for the Smallest Useful Source Set

Do not request a vague library of papers. For each needed source, specify:

- verified identifying details only—author, title, edition/year, DOI, or URL;
- the theorem, section, or claim to inspect;
- the proof step it unlocks;
- a clear filename;
- the absolute destination
  `<active-skill-directory>/references/user-provided/<filename>`.

Use this form:

```text
I need your help obtaining a reference for [proof step].
Source: [verified identifying details, or only the non-fabricated details known]
Need to inspect: [theorem/result and hypotheses]
Please save it as: [absolute skill path]/references/user-provided/[filename]
Accepted form: searchable PDF, Markdown, or plain text.
Tell me the filename when it is ready, and I will verify it before continuing.
```

Create `references/user-provided/` if absent and permitted. Ask for the source
itself, not the user's transcription or interpretation. A subagent without a
user channel must send the complete request to its parent agent.

## Verify a Supplied Source

After the user supplies a file:

1. locate the exact file in `references/user-provided/`;
2. inspect the theorem and nearby definitions, assumptions, and numbering;
3. verify bibliographic metadata from the file;
4. map every hypothesis to the current proof;
5. cite the supplied source precisely and disclose any mismatch.

An unreadable scan, isolated excerpt, or secondary quotation is insufficient
for a precise theorem citation unless that limitation is explicit. Until the
source and its hypotheses are checked, the proof cannot receive
`Proof status: PROVED`.
