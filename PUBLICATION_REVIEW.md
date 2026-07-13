# Publication Review

## Included categories

- General bounded-formatting and blinded-evaluation methodology.
- Generic formatter instructions and an agent skill definition.
- Reusable Pandoc/Typst compilation code with portable audit records.
- Generic Markdown, JSON, and reporting templates.
- Unit tests for core audit and parsing helpers.
- A wholly synthetic technical note and its generated, publication-safe outputs.
- Public-release documentation and defensive ignore rules.

## Deliberately excluded

- The complete private `cases/` tree, including coursework briefs and other
  institution-owned assessment materials.
- All raw prompts and complete raw model responses.
- All real or submission-ready coursework solutions, generated documents, and
  derivatives from private cases.
- Marking material, feedback, correspondence, names, addresses, and other
  personal information.
- Research-condition identifiers, private run metadata, provenance manifests,
  and private content-difference logs.
- The private `.codex/` configuration and all credentials, environment files,
  keys, tokens, local executables, browser profiles, caches, and
  machine-specific paths.
- Obsolete browser-rendering artifacts and the superseded XeLaTeX packaging
  workflow.
- The source repository's case-specific README and migration notes; they were
  replaced by publication-specific documentation.
- Private Git metadata and history. This export was created without Git
  operations.

## Remaining privacy or copyright concerns

- The methodology uses generic terms such as “assessment”, “response”, and
  “blinded evaluation”. These describe the research domain but reveal no
  assessment question or answer.
- No licence has been added because ownership and licensing authority were not
  established from the source repository. A rights holder should choose a
  licence before distribution.
- The synthetic DOCX identifies its author only as `Anonymous` and records its
  build timestamp. The PDF identifies Typst as its producer and `Anonymous` as
  author. These are non-personal build metadata, but downstream publishers may
  remove timestamps if reproducible binary output is required.
- Regenerated binaries must be re-audited because document producers can add
  metadata in different tool versions.

## Final audit

Audit completed across the entire export after generating the synthetic DOCX,
PDF, and Typst outputs.

- Text search found no email address, local absolute path, high-confidence
  credential pattern, private key marker, encoding corruption, personal name,
  private repository identifier, or case-specific technical term.
- Filename review found no prompt, answer, brief, feedback, email, credential,
  environment, key, or executable file.
- All four JSON files parsed successfully.
- Direct inspection of all DOCX XML and relationship data found zero email,
  local-path, or private-identifier matches. Rendered DOCX text produced the
  same result.
- Direct inspection of PDF byte strings found zero email, local-path, or
  private-identifier matches. PDF metadata exposed only the anonymous author
  and Typst producer described above.
- The generated compile log uses only paths relative to the synthetic example
  and omits the full Pandoc syntax tree.
- Three unit tests passed. The synthetic compilation passed with one inline and
  one display-math node and produced Markdown, Typst, DOCX, and PDF outputs.
