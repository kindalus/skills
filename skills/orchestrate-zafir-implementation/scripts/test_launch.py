"""Use real Git and Courier in temporary directories. Never control a live pane."""
import hashlib
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
import subprocess
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import launch


class Launcher(unittest.TestCase):
    def test_profiles(self):
        profiles = {
            "pi": ("openai-codex", "--approve"),
            "codex": ("openai", "--dangerously-bypass-approvals-and-sandbox"),
            "agy": ("google", "--dangerously-skip-permissions"),
            "claude": ("anthropic", "--dangerously-skip-permissions"),
            "opencode": ("local", "--agent"),
        }
        for kind, (provider, flag) in profiles.items():
            with self.subTest(kind=kind):
                args, env = launch.profile(kind, provider, "example", "high", True)
                self.assertIn(flag, args)
                normal, normal_env = launch.profile(kind, provider, "example", "high", False)
                if kind == "opencode":
                    cfg = json.loads(env["OPENCODE_CONFIG_CONTENT"])["agent"]["zafir"]
                    self.assertEqual((cfg["permission"], cfg["variant"], cfg["model"]),
                                     ("allow", "high", "local/example"))
                    self.assertNotIn("permission", str(normal_env))
                else:
                    self.assertNotIn(flag, normal)
                    self.assertIn("high", str(args))
                    self.assertIn("example", str(args))

    def test_invalid_inputs(self):
        for args in [("pi", "p", "-x", "high"), ("claude", "other", "x", "high"),
                     ("codex", "openai", "x", "max"), ("opencode", "a", "b", "x;id")]:
            with self.assertRaises(ValueError):
                launch.profile(*args, True)

    def test_preview_does_not_call_tools(self):
        with patch.object(sys, "argv", ["launch", "lead", "S606", "pi", "p", "m", "high",
                                        "--yolo"]), patch.object(launch, "run") as runner, \
                patch("builtins.print") as output:
            launch.main()
            runner.assert_not_called()
            self.assertEqual(json.loads(output.call_args.args[0])["agent"], "s606-lead")

    def test_yolo_requires_exact_interactive_flag(self):
        with patch.object(subprocess, "run") as cli:
            cli.return_value.returncode = 0
            cli.return_value.stdout = "--allow-dangerously-skip-permissions"
            with self.assertRaisesRegex(ValueError, "does not advertise"):
                launch.check_yolo("claude", ["--dangerously-skip-permissions"])
            cli.return_value.stdout = "--approve, -a"
            launch.check_yolo("pi", ["--approve"])
            cli.return_value.stdout = "--agent"
            launch.check_yolo("opencode", ["--agent", "zafir"])

    def test_recovery_never_types_into_an_existing_pane(self):
        with patch.object(launch, "herdr", side_effect=[
            {"workspace": {"workspace_id": "w"}},
            {"panes": [{"pane_id": "in-use"}]},
        ]) as api:
            with self.assertRaisesRegex(ValueError, "still occupies"):
                launch.recovery_pane(".", ".", "s606", [{"pane_id": "in-use"}])
            self.assertEqual(api.call_count, 2)

    def test_launch(self):
        with TemporaryDirectory(prefix="test launch ") as tmp:
            repo = Path(tmp).resolve() / "repo"
            job = repo.parent / "job"
            (job / "briefs").mkdir(parents=True)
            real = launch.run
            real("git", "init", "-q", "-b", "main", str(repo))
            git = ["git", "-C", str(repo)]
            real(*git, "-c", "user.name=Test", "-c", "user.email=test@example.org",
                 "commit", "--allow-empty", "-qm", "base")
            sha = real(*git, "rev-parse", "HEAD")
            courier = [sys.executable, str(launch.SCRIPTS / "courier.py"),
                       "--db", str(job / "courier.db")]
            real(*courier, "space", "create", "--id", "orch", "--kind", "orchestration",
                 "--protocol", "orchestration", "--version", "2.0.0")
            real(*courier, "member", "add", "--space", "orch", "--agent", "orchestrator",
                 "--role", "orchestrator", "--pane", "root")
            calls = []
            agents = []

            def fake(*cmd):
                if cmd[0] == "bash":
                    self.assertIn("--check", cmd)
                    return "OK"
                if cmd[0] != "herdr":
                    return real(*cmd)
                calls.append(cmd[1:])
                result = {}
                if cmd[1:3] == ("agent", "list"):
                    result = {"agents": agents}
                if cmd[1:3] == ("pane", "rename"):
                    result = {"pane": {"pane_id": cmd[3], "tab_id": "t", "workspace_id": "w"}}
                if cmd[1:3] == ("agent", "start"):
                    agents.append({"name": cmd[3], "pane_id": cmd[cmd.index("--pane")+1]})
                if cmd[1:3] in {("pane", "run"), ("agent", "prompt")}:
                    return ""
                if cmd[1:3] == ("worktree", "open"):
                    result = {"workspace": {"workspace_id": "w"}}
                if cmd[1:3] == ("pane", "list"):
                    result = {"panes": [{"pane_id": "old"}]}
                if cmd[1:3] == ("tab", "create"):
                    result = {"root_pane": {"pane_id": "retry-" + str(len(calls))}}
                if cmd[1:3] == ("worktree", "create"):
                    real(*git, "worktree", "add", "-q", "-b", cmd[cmd.index("--branch")+1],
                         cmd[cmd.index("--path")+1], cmd[cmd.index("--base")+1])
                    result = {"root_pane": {"pane_id": "new-" + str(len(calls))}}
                return json.dumps({"result": result})

            with patch.object(launch, "check_yolo"), patch.object(launch, "run", side_effect=fake), \
                    patch.dict(os.environ, HERDR_ENV="1"), patch("builtins.print"):
                for role, prefix in [("preparer", "prep"), ("lead", "impl")]:
                    brief = job / "briefs" / (prefix + "-s606.md")
                    argv = ["launch", role, "S606", "opencode", "openai", "demo", "high",
                            "--repo", str(repo), "--job", str(job), "--launch", "--yolo"]
                    if role == "lead":
                        argv.extend(["--base", sha])
                    with self.subTest(role=role):
                        options = launch.arguments().parse_args(argv[1:])
                        brief.write_text("s606 stale")
                        with self.assertRaisesRegex(ValueError, "base SHA"):
                            launch.launch(options)
                        brief.write_text("S606 " + sha)
                        launch.launch(options)
                        self.assertEqual(calls[-1][:3], ("agent", "prompt", "s606-" + role))
                        self.assertIn(hashlib.sha256(brief.read_bytes()).hexdigest(), calls[-1][-1])
                        self.assertIn("--db", calls[-1][-1])
                        with self.assertRaisesRegex(ValueError, "existing worktrees"):
                            launch.launch(options)
                        options.relaunch = True
                        if role == "preparer":
                            real(*courier, "member", "leave", "--space", "orch",
                                 "--agent", "s606-preparer")
                        sid = "s606-" + role
                        self.assertEqual(agents[-1]["name"], sid)
                        with self.assertRaisesRegex(ValueError, "Agent already exists"):
                            launch.launch(options)
                        agents.clear()
                        wt = repo / ".worktrees" / ("s606-preparation" if role == "preparer" else "s606")
                        real("git", "-C", str(wt), "-c", "user.name=Test", "-c",
                             "user.email=test@example.org", "commit", "--allow-empty", "-qm", "progress")
                        head = real("git", "-C", str(wt), "rev-parse", "HEAD")
                        (wt / "pending").write_text("preserve")
                        launch.launch(options)
                        agents.clear()
                        self.assertIn(head, calls[-1][-1])
                        self.assertIn("Resume at the first incomplete", calls[-1][-1])
                        self.assertEqual((wt / "pending").read_text(), "preserve")
                        self.assertEqual(real("git", "-C", str(wt), "rev-parse", "HEAD"), head)
                        self.assertEqual(sum(c[:2] == ("worktree", "create") for c in calls),
                                         1 if role == "preparer" else 2)
            members = json.loads(real(*courier, "space", "show", "--space", "orch"))["members"]
            for role in ("lead", "preparer"):
                self.assertEqual(members["s606-" + role]["role"], role)
                self.assertTrue(members["s606-" + role]["pane_id"].startswith("retry-"))
                self.assertEqual(members["s606-" + role]["generation"], 2)
            self.assertEqual((job / "preparers.txt").read_text(), "s606-preparer\n")


if __name__ == "__main__":
    unittest.main()
