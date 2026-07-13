from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "compile_submission.py"
SPEC = importlib.util.spec_from_file_location("compile_submission", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
compile_submission = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(compile_submission)


class CompileSubmissionTests(unittest.TestCase):
    def test_count_math_nodes_walks_nested_document(self) -> None:
        document = {
            "blocks": [
                {"t": "Math", "c": [{"t": "InlineMath"}, "x"]},
                {
                    "children": [
                        {"t": "Math", "c": [{"t": "DisplayMath"}, "y"]},
                        {"t": "Math", "c": [{"t": "InlineMath"}, "z"]},
                    ]
                },
            ]
        }
        self.assertEqual(
            compile_submission.count_math_nodes(document),
            {"inline": 2, "display": 1},
        )

    def test_sha256_file_is_stable(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.txt"
            path.write_text("synthetic\n", encoding="utf-8")
            self.assertEqual(
                compile_submission.sha256_file(path),
                "e877049a03f1f60e85dd0c9abda7bdd6c2505b742290045b8d54f80030597fd6",
            )

    def test_ast_stdout_can_be_omitted_from_log(self) -> None:
        log: list[dict[str, object]] = []
        result = compile_submission.run_command(
            [sys.executable, "-c", "print('synthetic private-like content')"],
            log,
            Path.cwd(),
            omit_stdout_from_log=True,
        )
        self.assertIn("synthetic private-like content", result.stdout)
        self.assertEqual(
            log[0]["stdout"], "<captured output omitted from audit log>"
        )


if __name__ == "__main__":
    unittest.main()
