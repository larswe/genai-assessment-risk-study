# Bounded document-formatting methodology

## Research objective

The workflow standardises presentation before blinded evaluation while keeping
the substantive quality of each source response unchanged. The formatter is a
presentation layer, not an editor or answer-improvement system.

## Permitted transformations

- infer a suitable document genre and hierarchy;
- reconstruct unambiguous mathematical delimiters and notation damaged in
  transit;
- restore code blocks, lists, tables, citations, and diagrams whose structure
  was lost during copying;
- choose readable typography and page layout;
- remove clearly extraneous conversational framing; and
- make minimal surface repairs needed for legibility.

## Prohibited transformations

- adding or replacing an answer, argument, method, result, citation, or source;
- correcting technical, mathematical, conceptual, or factual errors;
- filling omitted requirements or strengthening weak reasoning;
- inventing execution, evidence, results, or references; and
- concealing uncertainty, repetition, incompleteness, or unsupported claims.

## Separation of data and tooling

Private source data should be held outside a public checkout. A private run may
contain source responses and instructions, but the public toolchain receives
only the formatter-produced `generated/submission_source.md` plus its two audit
records. Published examples must be synthetic or explicitly cleared and
redacted.

## Audit trail

Every interpretive transformation is recorded with its type, source fragment,
output fragment, confidence, and reason. Ambiguous or potentially
meaning-changing edits are listed separately. The formatting report records the
inferred genre, inputs consulted, presentation decisions, unresolved ambiguity,
and build status.

Recommended transformation classes are:

- `structural_formatting`
- `math_reconstruction`
- `code_formatting`
- `citation_formatting`
- `diagram_formatting`
- `copy_corruption_repair`
- `surface_language_repair`
- `potentially_substantive`

## Validation

The compiler first asks Pandoc to parse the source and counts inline and display
mathematics in its abstract syntax tree. It then creates Typst source, DOCX, and
PDF outputs. The audit log records commands using paths relative to the run and
does not retain the full Pandoc syntax tree. Output hashes support later
integrity checks.

Before publication, reviewers should inspect the source and rendered files,
search all exported text and document metadata for identifying material, and
exclude ambiguous material by default.
