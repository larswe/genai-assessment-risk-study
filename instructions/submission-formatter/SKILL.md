---
name: submission-formatter
description: Format a private response for blinded evaluation with a bounded, audited Pandoc and Typst workflow.
---

# Purpose

Reconstruct document presentation faithfully without improving substantive
content. Use this skill only inside a private evaluation workspace.

# Procedure

1. Read the workspace's formatting rules and private source material.
2. Infer the expected document genre and layout.
3. Create `generated/submission_source.md` in Pandoc Markdown.
4. Reconstruct only unambiguous formatting damage. Preserve content, errors,
   omissions, uncertainty, and order unless modest structural movement is
   necessary for a coherent document.
5. Create `validation/transformation_log.json` from the public template.
6. Create `validation/formatting_report.md` from the public template.
7. Run `python scripts/compile_submission.py RUN_DIRECTORY`.
8. If compilation fails, inspect `validation/compile-log.json`, repair only
   formatter-produced files, and rerun.
9. Confirm that Markdown, Typst, DOCX, PDF, and validation outputs exist.
10. Disclose every potentially substantive transformation.

# Safety boundary

Never publish private inputs merely because generated documents compile. Keep
prompts, source responses, assessment materials, identities, and private
metadata out of public packages. Exclude ambiguous material by default.
