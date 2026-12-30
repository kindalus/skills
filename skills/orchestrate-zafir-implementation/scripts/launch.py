#!/usr/bin/env python3
"""Plan, launch or relaunch one Zafir preparer or Slice Lead in Herdr."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shlex
import subprocess
import sys

SCRIPTS = Path(__file__).resolve().parent
LEVELS = {
    "claude": "low medium high xhigh max",
    "codex": "none minimal low medium high xhigh",
    "agy": "none low medium high xhigh max",
    "pi": "off minimal low medium high xhigh max",
    "opencode": None,  # Model-specific variant.
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def profile(kind, provider, model, effort, yolo):
    for value in (provider, model, effort):
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_./:+-]*", value),
                f"Invalid provider, model or effort: {value!r}")
    require("/" not in provider and "/" not in effort, "Invalid provider or effort")
    if LEVELS[kind]:
        require(effort in LEVELS[kind].split(), f"{kind} effort: {LEVELS[kind]}")
    env = {}
    if kind in ("claude", "agy"):
        native = "anthropic" if kind == "claude" else "google"
        require(provider in ("default", native), f"{kind}: use {native} or default")
        args = ["--model", model, "--effort", effort]
        if yolo:
            args.append("--dangerously-skip-permissions")
    elif kind == "codex":
        args = ["--model", model, "-c", "model_reasoning_effort=" + json.dumps(effort)]
        if provider != "default":
            args += ["-c", "model_provider=" + json.dumps(provider)]
        if yolo:
            args.append("--dangerously-bypass-approvals-and-sandbox")
    elif kind == "pi":
        args = ["--provider", provider, "--model", model, "--thinking", effort]
        if yolo:
            args.append("--approve")
    else:
        agent = {"mode": "primary", "model": provider + "/" + model, "variant": effort}
        if yolo:
            agent["permission"] = "allow"
        env["OPENCODE_CONFIG_CONTENT"] = json.dumps(
            {"agent": {"zafir": agent}}, separators=(",", ":"))
        args = ["--agent", "zafir"]
    return args, env


def run(*args):
    result = subprocess.run(args, text=True, stdout=subprocess.PIPE, timeout=180)
    if result.returncode:
        raise ValueError(f"{args[0]} failed ({result.returncode}): {result.stdout.strip()}")
    return result.stdout.strip()


def herdr(*args):
    output = run("herdr", *args)
    # Herdr can acknowledge terminal input with exit status alone.
    if not output and args[:2] in {("pane", "run"), ("agent", "prompt"), ("agent", "start")}:
        return {}
    response = json.loads(output)
    require(response.get("result") is not None, f"Herdr error: {response}")
    return response["result"]


def root_pane(created):
    # Use only IDs from the new workspace. Never fall back to the focused pane.
    root = created.get("root_pane") or created.get("pane")
    if root and root.get("pane_id"):
        return root["pane_id"]
    workspace = created.get("workspace") or created.get("worktree") or created
    wid = workspace.get("workspace_id")
    require(wid, "No new workspace ID. Inspect the checkout.")
    panes = herdr("pane", "list", "--workspace", wid)["panes"]
    require(len(panes) == 1, "Expected exactly one new pane")
    return panes[0]["pane_id"]


def check_yolo(kind, args):
    # Check interactive CLI options, not a separate batch subcommand.
    flags = [arg for arg in args if arg.startswith("--")]
    result = subprocess.run([kind, "--help"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, timeout=20)
    require(result.returncode == 0, f"Could not check {kind} --help")
    for flag in flags:
        require(re.search(r"(?<![\w-])" + re.escape(flag) + r"(?![\w-])", result.stdout),
                f"{kind} does not advertise {flag}. Check this host before launch.")


def check_checkout(repo, path, branch, sha):
    require(path.is_dir() and not path.is_symlink(), "Expected an existing worktree")
    git = ["git", "-C", str(path)]
    require(Path(run(*git, "rev-parse", "--show-toplevel")).resolve() == path,
            "Wrong worktree root")
    common = ["rev-parse", "--path-format=absolute", "--git-common-dir"]
    require(Path(run(*git, *common)).resolve() ==
            Path(run("git", "-C", str(repo), *common)).resolve(), "Wrong repository")
    require(run(*git, "branch", "--show-current") == branch, "Wrong branch")
    head = run(*git, "rev-parse", "HEAD")
    run(*git, "merge-base", "--is-ancestor", sha, head)
    require(not run(*git, "ls-files", "-u"), "Resolve pending conflicts before relaunch")
    return head


def recovery_pane(repo, path, label, agents):
    # Never send shell input to a reused pane. It may contain an editor or a CLI.
    opened = herdr("worktree", "open", "--cwd", str(repo), "--path", str(path),
                   "--label", label, "--no-focus")
    workspace = opened.get("workspace") or opened.get("worktree") or opened
    wid = workspace.get("workspace_id") or (opened.get("root_pane") or {}).get("workspace_id")
    require(wid, "Cannot identify worktree workspace")
    panes = herdr("pane", "list", "--workspace", wid)["panes"]
    ids = {p["pane_id"] for p in panes}
    require(not any(x.get("pane_id") in ids for x in agents),
            "An agent still occupies the worktree workspace")
    tab = herdr("tab", "create", "--workspace", wid, "--cwd", str(path),
                "--label", label, "--no-focus")
    return tab["root_pane"]["pane_id"]


def launch(a):
    if not a.launch:
        return execute(a)
    require(a.job, "Supply --job or set J to the existing orchestration directory")
    require(re.fullmatch(r"s[0-9]+", a.slice.lower()), "Invalid slice ID")
    lock = Path(a.job) / f".launch-{a.slice.lower()}-{a.role}.lock"
    with lock.open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        execute(a)


def execute(a):
    sid = a.slice.lower()
    require(re.fullmatch(r"s[0-9]+", sid), "Expected a slice ID such as s606")
    args, env = profile(a.agent, a.provider, a.model, a.effort, a.yolo)
    prep = a.role == "preparer"
    name = f"{sid}-{a.role}"
    branch = ("prep/" if prep else "slice/") + sid
    label = sid + (" · preparation" if prep else "")
    repo = a.repo.resolve()
    path = repo / ".worktrees" / (sid + ("-preparation" if prep else ""))
    base = a.base or ("main" if prep else None)
    brief_name = ("prep-" if prep else "impl-") + sid + ".md"
    if not a.launch:
        print(json.dumps(dict(action="relaunch" if a.relaunch else "launch", agent=name, worktree=str(path), branch=branch,
                              base=base or "<Phase 1 SHA>", brief="briefs/" + brief_name,
                              kind=a.agent, argv=args, environment=env, yolo=a.yolo), indent=2))
        return
    require(os.environ.get("HERDR_ENV") == "1", "Run inside Herdr")
    require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", a.space), "Invalid space ID")
    job = Path(a.job).resolve()
    brief = job / "briefs" / brief_name
    db = job / "courier.db"
    if not db.exists():
        db = job / "correio.db"
    require(db.is_file() and brief.is_file(), f"Missing Courier database or {brief}")
    data = brief.read_bytes()
    require(data.strip(), "Empty brief")
    require(re.search(r"(?<![a-z0-9])" + sid + r"(?![a-z0-9])", data.decode().lower()),
            "The brief must identify the requested slice")
    digest = hashlib.sha256(data).hexdigest()
    courier = [sys.executable, str(SCRIPTS / "courier.py"), "--db", str(db)]
    run("bash", str(SCRIPTS / "preflight.sh"), "--project", str(repo), "--check",
        "--require", a.agent)
    git = ["git", "-C", str(repo)]
    require(Path(run(*git, "rev-parse", "--show-toplevel")).resolve() == repo,
            "Use the repository root")
    require(not path.parent.is_symlink(), "Unexpected worktree directory link")
    if not a.relaunch:
        require(not path.exists(), "Check existing worktrees")
        require(not run(*git, "branch", "--list", branch), f"Check existing branch {branch}")
    if not prep or (a.relaunch and a.base):
        require(base and re.fullmatch("[a-fA-F0-9]{40}(?:[a-fA-F0-9]{24})?", base),
                "Supply --base with the full approved base commit ID")
    else:
        require(base == "main", "Prepare from main")
    sha = run(*git, "rev-parse", "--verify", base + "^{commit}")
    require(sha.encode() in data.lower(), "The brief must identify the full base SHA")
    head = check_checkout(repo, path, branch, sha) if a.relaunch else sha
    state = json.loads(run(*courier, "space", "show", "--space", a.space))
    if state.get("repo_path"):
        require(Path(state["repo_path"]).resolve() == repo, "Wrong Courier repository")
    require(state["state"]["state"] == "open" and state["protocol"] == "orchestration",
            "Expected an open orchestration space")
    members = state["members"]
    require("orchestrator" in members and not members["orchestrator"]["left_at"],
            "Check the orchestrator in Courier")
    member = members.get(name)
    active = member and not member["left_at"]
    if member:
        require((a.relaunch or not active) and member["role"] == a.role,
                "Check existing Courier membership")
        require(not member.get("blocked") and not member.get("attributes", {}).get("grant"),
                "Resolve the Courier hold or grant first")
    agents = herdr("agent", "list")["agents"]
    for agent in agents:
        require(name not in (agent.get("name"), agent.get("agent_name")),
                f"Agent already exists: {name}")
        if active and member.get("pane_id"):
            require(agent.get("pane_id") != member["pane_id"], "Courier pane still occupied")
    if a.yolo:
        check_yolo(a.agent, args)
    if a.relaunch:
        pane = recovery_pane(repo, path, label, agents)
    else:
        print(f"Creating {path} at {sha}. Inspect this checkout before any retry.", flush=True)
        created = herdr("worktree", "create", "--cwd", str(repo), "--branch", branch,
                        "--base", sha, "--path", str(path), "--label", label, "--no-focus")
        pane = root_pane(created)
    require(check_checkout(repo, path, branch, sha) == head, "HEAD changed during launch")
    info = herdr("pane", "rename", pane, f"{sid} · {a.role}")["pane"]
    require(info["pane_id"] == pane, "Herdr returned a different pane")
    herdr("tab", "rename", info["tab_id"], label)
    workspace = info["workspace_id"]
    # The new pane has its own shell. Verify its directory before starting any CLI.
    token = secrets.token_hex(10)
    setup = " && ".join(["cd " + shlex.quote(str(path))] +
                        [f"export {k}={shlex.quote(v)}" for k, v in env.items()] +
                        ["printf 'ready-%s\\n' " + token])
    herdr("pane", "run", pane, setup)
    herdr("pane", "wait-output", pane, "--match", "ready-" + token, "--timeout", "10000")
    require(brief.read_bytes() == data, "Brief changed before startup")
    herdr("agent", "start", name, "--pane", pane, "--kind", a.agent,
          "--timeout", "90000", "--", *args)
    listing = herdr("agent", "list")["agents"]
    matches = [x for x in listing if x.get("name") == name]
    require(len(matches) == 1 and matches[0]["pane_id"] == pane,
            "Check Herdr agent identity and pane before registration")
    require(matches[0].get("agent_status") != "blocked", "Agent blocked during startup")
    if not active:
        run(*courier, "member", "add", "--space", a.space, "--agent", name,
            "--role", a.role, "--pane", pane, "--workspace", workspace)
    if member:
        run(*courier, "member", "update", "--space", a.space, "--agent", name,
            "--pane", pane, "--workspace", workspace, "--ready", "false",
            "--generation", str(member["generation"] + 1))
    if prep:
        with (job / "preparers.txt").open("a+") as stream:
            fcntl.flock(stream, fcntl.LOCK_EX)
            stream.seek(0)
            if name not in stream.read().splitlines():
                stream.write(name + "\n")
    require(brief.read_bytes() == data, "Brief changed during launch. Review before sending.")
    duty = ("Follow preparation/preparer.md. Stop before implementation." if prep else
            "Use implement-with-subagents. Respect the admission limits in the brief.")
    prompt = (f"You are {name}. Work only in {path}. Verify HEAD {head} and base {sha}. "
              f"Read {brief} after verifying SHA-256 {digest}. Stop on mismatch. "
              f"Orchestration skill: {SCRIPTS.parent}. {duty} "
              f"Courier: {shlex.join(courier)}. Space {a.space}, thread {sid}. "
              "Report HEAD and plan to orchestrator. Do not publish to main.")
    if a.relaunch:
        prompt += (" Recover existing work first. Inspect git status, STATE.md if present and "
                   "pending Courier messages. Preserve local changes and previous decisions. "
                   "Resume at the first incomplete action. Stop if ownership is unclear.")
    current = json.loads(run(*courier, "space", "show", "--space", a.space))["members"][name]
    require(current["pane_id"] == pane and current["workspace_id"] == workspace
            and current["role"] == a.role and not current["left_at"], "Courier registration mismatch")
    herdr("agent", "prompt", name, prompt)
    print(json.dumps(dict(agent=name, pane=pane, base=sha, head=head, brief_sha256=digest,
                          status="prompt submitted")))


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role", choices=["preparer", "lead"])
    parser.add_argument("slice")
    parser.add_argument("agent", choices=LEVELS)
    for field in ("provider", "model", "effort"):
        parser.add_argument(field)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--job", default=os.getenv("J"))
    parser.add_argument("--space", default="orch")
    parser.add_argument("--base")
    parser.add_argument("--yolo", action="store_true", help="Use unattended tool permissions")
    parser.add_argument("--relaunch", action="store_true", help="Reuse a stopped agent worktree")
    parser.add_argument("--launch", action="store_true", help="Execute instead of previewing")
    return parser


def main():
    parser = arguments()
    try:
        launch(parser.parse_args())
    except (ValueError, OSError, KeyError, TypeError, subprocess.TimeoutExpired) as exc:
        parser.exit(1, f"Launch stopped: {exc}\n")


if __name__ == "__main__":
    main()
