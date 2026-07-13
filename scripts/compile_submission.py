from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


MARKDOWN_FORMAT = (
    "markdown"
    "+tex_math_dollars"
    "+tex_math_single_backslash"
    "+fenced_code_blocks"
    "+backtick_code_blocks"
    "+pipe_tables"
    "+footnotes"
    "-raw_tex"
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def command_version(command: list[str]) -> str:
    try:
        result = subprocess.run(
            command,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            check=False,
        )
    except OSError:
        return "unavailable"

    output = (result.stdout or result.stderr).strip()
    return output.splitlines()[0] if output else "unknown"


def run_command(
    command: list[str],
    log: list[dict[str, Any]],
    cwd: Path,
    *,
    omit_stdout_from_log: bool = False,
) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )
    log.append(
        {
            "command": command,
            "returncode": result.returncode,
            "stdout": (
                "<captured output omitted from audit log>"
                if omit_stdout_from_log and result.stdout
                else result.stdout
            ),
            "stderr": result.stderr,
        }
    )
    if result.returncode != 0:
        message = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(
            f"Command failed ({result.returncode}): {' '.join(command)}"
            + (f"\n{message}" if message else "")
        )
    return result


def count_math_nodes(value: object) -> dict[str, int]:
    counts = {"inline": 0, "display": 0}

    def walk(node: object) -> None:
        if isinstance(node, dict):
            if node.get("t") == "Math":
                content = node.get("c")
                if (
                    isinstance(content, list)
                    and content
                    and isinstance(content[0], dict)
                ):
                    kind = content[0].get("t")
                    if kind == "InlineMath":
                        counts["inline"] += 1
                    elif kind == "DisplayMath":
                        counts["display"] += 1
            for child in node.values():
                walk(child)
        elif isinstance(node, list):
            for child in node:
                walk(child)

    walk(value)
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compile an audited Markdown document using Pandoc and Typst."
    )
    parser.add_argument("run_dir", help="Prepared run directory.")
    args = parser.parse_args()

    run_dir = Path(args.run_dir).expanduser().resolve()
    generated = run_dir / "generated"
    validation = run_dir / "validation"
    source = generated / "submission_source.md"
    transformation_log = validation / "transformation_log.json"
    formatting_report = validation / "formatting_report.md"

    generated.mkdir(parents=True, exist_ok=True)
    validation.mkdir(parents=True, exist_ok=True)

    required_inputs = [source, transformation_log, formatting_report]
    missing = [path.relative_to(run_dir).as_posix() for path in required_inputs if not path.is_file()]
    if missing:
        raise FileNotFoundError(
            "Missing required formatter files:\n- " + "\n- ".join(missing)
        )

    if shutil.which("pandoc") is None:
        raise RuntimeError("pandoc is not available on PATH.")
    if shutil.which("typst") is None:
        raise RuntimeError("typst is not available on PATH.")

    transformation_data = json.loads(
        transformation_log.read_text(encoding="utf-8-sig")
    )
    if not isinstance(transformation_data, dict):
        raise TypeError("transformation_log.json must contain a JSON object.")

    resource_path = os.pathsep.join(["assets", ".", "generated"])
    common = [
        "pandoc",
        "generated/submission_source.md",
        "--from",
        MARKDOWN_FORMAT,
        "--standalone",
        "--resource-path",
        resource_path,
    ]

    typst_source = generated / "submission.typ"
    docx = generated / "submission.docx"
    pdf = generated / "submission.pdf"
    compile_log_path = validation / "compile-log.json"
    manifest_path = validation / "build-manifest.json"

    log: list[dict[str, Any]] = []
    status = "pass"
    error: str | None = None
    math_nodes = {"inline": 0, "display": 0}

    try:
        ast_result = run_command(
            common + ["--to", "json"],
            log,
            run_dir,
            omit_stdout_from_log=True,
        )
        math_nodes = count_math_nodes(json.loads(ast_result.stdout))
        run_command(
            common
            + ["--to", "typst", "--output", "generated/submission.typ"],
            log,
            run_dir,
        )
        run_command(
            common + ["--output", "generated/submission.docx"],
            log,
            run_dir,
        )
        run_command(
            common
            + [
                "--pdf-engine=typst",
                "--variable",
                "papersize:a4",
                "--variable",
                "fontsize:11pt",
                "--variable",
                "page-numbering:1",
                "--output",
                "generated/submission.pdf",
            ],
            log,
            run_dir,
        )
    except Exception as exc:
        status = "fail"
        error = str(exc)

    output_names = {
        "source_markdown": "generated/submission_source.md",
        "typst_source": "generated/submission.typ",
        "docx": "generated/submission.docx",
        "pdf": "generated/submission.pdf",
    }
    compile_log = {
        "status": status,
        "error": error,
        "math_nodes": math_nodes,
        "outputs": output_names,
        "commands": log,
    }
    compile_log_path.write_text(
        json.dumps(compile_log, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    output_paths = [source, typst_source, docx, pdf]
    manifest = {
        "status": status,
        "substantive_editing_reported": transformation_data.get(
            "substantive_editing"
        ),
        "tools": {
            "python": sys.version.split()[0],
            "pandoc": command_version(["pandoc", "--version"]),
            "typst": command_version(["typst", "--version"]),
        },
        "output_sha256": {
            path.relative_to(run_dir).as_posix(): sha256_file(path)
            for path in output_paths
            if path.is_file()
        },
    }
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(json.dumps(compile_log, indent=2, ensure_ascii=False))
    return 0 if status == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
