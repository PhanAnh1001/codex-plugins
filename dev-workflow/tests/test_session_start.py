# Bản port tự động từ claude-plugins: dev-workflow/tests/test_session_start.py. Phần chung sửa ở nguồn đó; chỉ sửa ở đây phần riêng cho Codex.
"""Exercise the real hook process with synthetic repositories and payloads."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from _support import SCRIPTS_DIR, write_file


class SessionStartTests(unittest.TestCase):
    def invoke(self, payload: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(SCRIPTS_DIR / "session-start.sh")], input=payload,
            capture_output=True, text=True, timeout=10, check=False,
        )

    def test_unconfigured_repo_does_not_inject(self) -> None:
        with tempfile.TemporaryDirectory() as root:
            result = self.invoke(json.dumps({"cwd": root}))
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")

    def test_both_supported_configs_inject_startup_skill(self) -> None:
        for directory in (".codex", ".claude"):
            with self.subTest(directory=directory), tempfile.TemporaryDirectory() as root:
                write_file(Path(root), f"{directory}/dev-workflow.toml", "")
                nested = Path(root) / "subdir"
                nested.mkdir()
                result = self.invoke(json.dumps({"cwd": str(nested)}))
                self.assertEqual(result.returncode, 0)
                skill = (SCRIPTS_DIR.parent / "skills/dev-triage/SKILL.md").read_text()
                self.assertIn(skill, result.stdout)
                self.assertIn(str(SCRIPTS_DIR.parent), result.stdout)
                self.assertLess(len(result.stdout), 14000)

    def test_malformed_inputs_fail_open(self) -> None:
        for payload in ("", "{", "[]", '{"cwd": 3}', "x" * 65537):
            with self.subTest(payload=payload[:20]):
                result = self.invoke(payload)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")

    def test_invalid_config_warns_without_injecting_skill(self) -> None:
        with tempfile.TemporaryDirectory() as root:
            write_file(Path(root), ".codex/dev-workflow.toml", "[bad")
            result = self.invoke(json.dumps({"cwd": root}))
            self.assertEqual(result.returncode, 0)
            self.assertIn("config unavailable", result.stdout)
            self.assertNotIn("name: dev-triage", result.stdout)

    def test_codex_config_wins_at_same_directory(self) -> None:
        with tempfile.TemporaryDirectory() as root:
            write_file(Path(root), ".codex/dev-workflow.toml", '[project]\nname="codex"\n')
            write_file(Path(root), ".claude/dev-workflow.toml", "[bad")
            result = subprocess.run(
                [str(SCRIPTS_DIR / "dw"), "config", "--get", "project.name"],
                cwd=root, capture_output=True, text=True, timeout=10, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), "codex")
