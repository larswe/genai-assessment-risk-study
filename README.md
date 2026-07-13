# Public assessment-formatting research toolkit

This directory is a curated public release of a methodology and small toolchain
for turning privately held text responses into consistently formatted documents
for blinded evaluation. The central research constraint is substantive
preservation: formatting may repair presentation damage, but it must not improve
the underlying answer.

## Included

- a bounded-formatting and audit methodology;
- generic agent instructions for private evaluation environments;
- a Pandoc/Typst compiler that creates Markdown, Typst, DOCX, and PDF outputs;
- reusable audit templates;
- unit tests; and
- a wholly synthetic example with publication-safe generated outputs.

## Not included

This release contains no coursework brief, prompt, model response, complete
coursework solution, marking feedback, personal data, research-condition
metadata, local configuration, or private build provenance. The synthetic
example was written solely to demonstrate the pipeline and is not derived from
an assessment.

## Requirements

- Python 3.10 or later
- Pandoc
- Typst

Check the Python tests with:

```text
python -m unittest discover -s tests -v
```

Compile a prepared private run directory with:

```text
python scripts/compile_submission.py PATH_TO_RUN
```

The run directory must already contain:

```text
generated/submission_source.md
validation/transformation_log.json
validation/formatting_report.md
```

The compiler deliberately writes portable, relative paths to its audit files.
Input prompts and responses should remain in a separate private workspace and
must be reviewed independently before any output is published.

## Release limits

This package documents a research workflow, not a dataset. It supplies no
evidence that a formatter's judgement is correct and no permission to publish
third-party assessment material. Users remain responsible for copyright,
privacy, research-ethics, and institutional-policy review.

See `PUBLICATION_REVIEW.md` for the curation record.
