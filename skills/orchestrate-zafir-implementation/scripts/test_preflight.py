"""Run preflight on a disposable repository without a live Herdr session."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("preflight.sh").resolve()


class PreflightTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repo = self.root / "project with spaces"
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.env = dict(HOME=str(self.root), PATH=str(self.bin), HERDR_ENV="1",
                        GIT_CONFIG_NOSYSTEM="1", LC_ALL="C")
        for name in ("git", "grep", "mkdir", "tail"):
            (self.bin / name).symlink_to(shutil.which(name))
        for name in ("herdr", "jq", "claude", "python3", "systemctl", "rg"):
            (self.bin / name).symlink_to("/bin/false")
        for skill in ("zafir-development-process", "ponytail"):
            directory = self.root / ".agents" / "skills" / skill
            directory.mkdir(parents=True)
            (directory / "SKILL.md").touch()
        subprocess.run(["git", "init", "-q", str(self.repo)], env=self.env, check=True)
        self.exclude = self.repo / ".git/info/exclude"
        self.exclude.parent.mkdir(exist_ok=True)
        self.exclude.write_text("existing")

    def check(self, expected, *args):
        r = subprocess.run(["/bin/bash", str(SCRIPT), "--project", str(self.repo), *args],
                           env=self.env, capture_output=True, text=True)
        self.assertEqual(r.returncode, expected, r.stdout + r.stderr)
        return r.stdout

    def test_check_only(self):
        self.assertIn("/.worktrees/", self.check(1, "--check"))
        self.assertEqual(self.exclude.read_text(), "existing")

    def test_missing_harness(self):
        self.assertIn("command: agy", self.check(1, "--require", "agy"))
        self.assertEqual(self.exclude.read_text(), "existing")

    def test_missing_value(self):
        self.check(2, "--require")
        self.check(2, "--project", "--check")

    def test_missing_session(self):
        self.env.pop("HERDR_ENV")
        self.assertIn("Herdr session", self.check(1))

    def test_container_markers(self):
        for name in ("Dockerfile", "compose.yaml", "docker-compose.yml", "Containerfile"):
            marker = self.repo / name
            marker.touch()
            self.assertIn("podman or docker", self.check(1, "--check"))
            marker.unlink()

    def test_host_and_repeat(self):
        if not Path("/proc/sys/kernel/random/boot_id").is_file():
            self.assertIn("Linux /proc", self.check(1))
            return
        self.check(0)
        self.check(0, "--check")
        self.check(0)
        self.assertEqual(self.exclude.read_text(), "existing\n/.worktrees/\n")
        self.assertFalse((self.repo / ".gitignore").exists())


if __name__ == "__main__":
    unittest.main()
