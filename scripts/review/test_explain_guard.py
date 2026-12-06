#!/usr/bin/env python3
"""Unit tests for scripts/review/explain_guard.py."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import explain_guard


class ExplainGuardTests(unittest.TestCase):
    def test_is_explain_only_pr_detects_pr_or_linked_issue_label(self):
        pr_direct = {"labels": [{"name": "faber:explain-only"}], "body": "", "headRefName": "peer/doc"}
        self.assertTrue(explain_guard.is_explain_only_pr(pr_direct, "faberlang/demos", lambda r, n: None))

        pr_linked = {"labels": [], "body": "Closes #42", "headRefName": "agent/issue-42"}
        fetched = []

        def fetch(repo, num):
            fetched.append((repo, num))
            return {"labels": [{"name": "faber:explain-only"}]} if num == 42 else {"labels": []}

        self.assertTrue(explain_guard.is_explain_only_pr(pr_linked, "faberlang/demos", fetch))
        self.assertEqual(fetched, [("faberlang/demos", 42)])

        pr_other = {"labels": [{"name": "enhancement"}], "body": "Closes #7", "headRefName": "agent/issue-7"}
        self.assertFalse(explain_guard.is_explain_only_pr(pr_other, "faberlang/demos", lambda r, n: {"labels": []}))

    def test_symbol_normalization_handles_truncated_float_text_debug_strings(self):
        norm = lambda s: explain_guard._SYMBOL_RE.sub("Symbol(_)", s)
        self.assertEqual(norm("Ident(Symbol(12))"), norm("Ident(Symbol(999))"))
        self.assertEqual(
            norm("FloatText { value: 1.5511210043330986e25, text: Symbol(20..."),
            norm("FloatText { value: 1.5511210043330986e25, text: Symbol(28..."),
        )
        self.assertEqual(
            norm("FloatText { value: 1.5511210043330986e25, text: Symbol(99) }"),
            norm("FloatText { value: 1.5511210043330986e25, text: Symbol(10..."),
        )

    def test_verify_explain_pr_catches_non_fab_inline_comment_and_token_change(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=root, check=True)
            fab = root / "demo.fab"
            fab.write_text("+++ toml\nlocale = \"en\"\n+++ faber\nconst int N = 4\n", encoding="utf-8")
            subprocess.run(["git", "add", "demo.fab"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "base"], cwd=root, check=True)
            base_ref = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()

            real_run = subprocess.run

            def fake_run(cmd, **kwargs):
                if len(cmd) >= 3 and cmd[1] == "debug" and cmd[2] == "lex":
                    src = Path(cmd[3]).read_bytes()
                    body_off = src.index(b"+++ faber\n") + len(b"+++ faber\n")
                    rest = src[body_off:]
                    if b"\n+++ " in rest:
                        body = rest[:rest.index(b"\n+++ ") + 1]
                    else:
                        body = rest
                    tokens = []
                    pos = 0
                    for line in body.splitlines(keepends=True):
                        stripped = line.lstrip()
                        if stripped.startswith(b"#"):
                            tokens.append({"kind": "LineComment(Symbol(0))", "span": [pos, pos + len(line.rstrip(b"\n"))]})
                        else:
                            if b"#" in line:
                                h = line.index(b"#")
                                tokens.append({"kind": "InlineLineComment(Symbol(1))", "span": [pos + h, pos + len(line.rstrip(b"\n"))]})
                                line_code = line[:h]
                            else:
                                line_code = line
                            idx = 0
                            for word in line_code.split():
                                wpos = line_code.index(word, idx)
                                tokens.append({"kind": "Ident(Symbol(2))", "span": [pos + wpos, pos + wpos + len(word)]})
                                idx = wpos + len(word)
                        pos += len(line)
                    tokens.append({"kind": "Eof", "span": [len(body), len(body)]})
                    out = json.dumps({"frontmatter": {"locale": "en"}, "body_byte_offset": body_off, "tokens": tokens, "errors": []})
                    return subprocess.CompletedProcess(cmd, 0, out, "")
                if len(cmd) >= 2 and cmd[1] == "check":
                    return subprocess.CompletedProcess(cmd, 0, "ok", "")
                return real_run(cmd, **kwargs)

            # 1. Pure line-start comment rewrite passes cleanly.
            fab.write_text("+++ toml\nlocale = \"en\"\n+++ faber\n# Size constant.\nconst int N = 4\n", encoding="utf-8")
            with mock.patch.object(explain_guard.subprocess, "run", side_effect=fake_run):
                findings, checked = explain_guard.verify_explain_pr("/usr/local/bin/faber", base_ref, ["demo.fab"], root)
            self.assertEqual(findings, [])
            self.assertEqual(checked, ["demo.fab"])

            # 2. Non-.fab file modification is rejected.
            (root / "README.md").write_text("hi\n", encoding="utf-8")
            with mock.patch.object(explain_guard.subprocess, "run", side_effect=fake_run):
                findings, _ = explain_guard.verify_explain_pr("/usr/local/bin/faber", base_ref, ["README.md"], root)
            self.assertEqual(len(findings), 1)
            self.assertIn("Non-.fab", findings[0]["title"])

            # 3. Inline `#` comment after code is rejected with line number.
            fab.write_text("+++ toml\nlocale = \"en\"\n+++ faber\nconst int N = 4 # bad\n", encoding="utf-8")
            with mock.patch.object(explain_guard.subprocess, "run", side_effect=fake_run):
                findings, _ = explain_guard.verify_explain_pr("/usr/local/bin/faber", base_ref, ["demo.fab"], root)
            self.assertTrue(any("E0085" in f["title"] and f["line"] == 4 for f in findings))

            # 4. Token mutation is rejected with exact token mismatch.
            fab.write_text("+++ toml\nlocale = \"en\"\n+++ faber\nconst int N = 5\n", encoding="utf-8")
            with mock.patch.object(explain_guard.subprocess, "run", side_effect=fake_run):
                findings, _ = explain_guard.verify_explain_pr("/usr/local/bin/faber", base_ref, ["demo.fab"], root)
            self.assertTrue(any("Executable code changed" in f["title"] and "`4`" in f["detail"] and "`5`" in f["detail"] for f in findings))

            # 5. Base lexer error is rejected before token comparison.
            fab.write_text("+++ toml\nlocale = \"en\"\n+++ faber\nconst int N = 4\n", encoding="utf-8")
            def bad_base_lex(cmd, **kwargs):
                if len(cmd) >= 3 and cmd[1] == "debug" and cmd[2] == "lex" and cmd[3].endswith("base.fab"):
                    out = json.dumps({"frontmatter": {"locale": "en"}, "body_byte_offset": 0, "tokens": [], "errors": ["bad token"]})
                    return subprocess.CompletedProcess(cmd, 0, out, "")
                return fake_run(cmd, **kwargs)
            with mock.patch.object(explain_guard.subprocess, "run", side_effect=bad_base_lex):
                findings, _ = explain_guard.verify_explain_pr("/usr/local/bin/faber", base_ref, ["demo.fab"], root)
            self.assertTrue(any("Base revision has lexer errors" in f["title"] for f in findings))

            # 6. Trailing non-code section mutation is rejected even when body tokens match.
            fab.write_text("+++ toml\nlocale = \"en\"\n+++ faber\nconst int N = 4\n+++ text stdout\n4\n", encoding="utf-8")
            with mock.patch.object(explain_guard.subprocess, "run", side_effect=fake_run):
                findings, _ = explain_guard.verify_explain_pr("/usr/local/bin/faber", base_ref, ["demo.fab"], root)
            self.assertTrue(any("Non-code section modified" in f["title"] for f in findings))

            # 7. Head-only `faber debug lex` failure (e.g. comment placed above `+++ toml`, E0465)
            # produces a blocking finding rather than escaping as an infrastructure error.
            fab.write_text("# comment above header\n+++ toml\nlocale = \"en\"\n+++ faber\nconst int N = 4\n", encoding="utf-8")
            def bad_head_header(cmd, **kwargs):
                if len(cmd) >= 3 and cmd[1] == "debug" and cmd[2] == "lex" and not cmd[3].endswith("base.fab"):
                    return subprocess.CompletedProcess(cmd, 1, "", "demo.fab: line 2: the +++ toml header must be on line 1")
                return fake_run(cmd, **kwargs)
            with mock.patch.object(explain_guard.subprocess, "run", side_effect=bad_head_header):
                findings, _ = explain_guard.verify_explain_pr("/usr/local/bin/faber", base_ref, ["demo.fab"], root)
            self.assertTrue(any("Document header or lexer error" in f["title"] and f["line"] == 1 for f in findings))


if __name__ == "__main__":
    unittest.main()
