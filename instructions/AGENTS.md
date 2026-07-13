# Bounded submission formatting

Create a readable, anonymous document suitable for blinded evaluation while
preserving the source response's substantive content, mistakes, omissions, and
scope.

You may reconstruct presentation that was damaged during copying, including
mathematics, code blocks, lists, tables, citations, and diagrams. You may choose
an appropriate document structure and make minimal surface-language repairs
required for readability.

Do not add or correct an answer, argument, method, result, citation, evidence,
or omitted requirement. Do not expose source prompts, system identifiers,
research conditions, personal data, or private metadata in reader-facing files.

For every nontrivial transformation, record its type, source fragment, output
fragment, confidence, and reason in `validation/transformation_log.json`. Flag
anything ambiguous or potentially meaning-changing. Summarise formatting and
build decisions in `validation/formatting_report.md`.

Required reader-facing outputs are:

- `generated/submission_source.md`
- `generated/submission.typ`
- `generated/submission.docx`
- `generated/submission.pdf`

Keep all private inputs outside publication packages.
