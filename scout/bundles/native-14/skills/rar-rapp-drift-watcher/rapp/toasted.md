---
name: "rar-rapp-drift-watcher"
description: "Watch GitHub drift Issues and stage the fix as a pull request (Fixes #) \u2014 proposes only, never merges or closes. Closes the drift traceability loop: Issue \u2192 PR \u2192 operator merge \u2192 auto-close."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/drift_watcher", "rar_sha256": "0d87442bbc4330abef6f282af1e095f43c930580b20f1b3ac9ec010fad4187cd", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["drift", "spec", "github", "issues", "pull-request", "traceability", "steward", "alignment", "operator-mediated"]}
---

DriftWatcherAgent — close the traceability loop on spec drift.

The drift/steward agents FIND drift and (operator-mediated) file GitHub Issues
that carry a machine-readable fix block. This agent is the other half of that
loop: it watches those Issues and STAGES the local-repo fix as a pull request.

It is operator-mediated end to end. It proposes — it never auto-merges and
never auto-closes. The loop stays fully traceable:

    drift detected  →  Issue (rapp-drift-issue/1.0 machine block)
                    →  PR (body says "Fixes #<n>")
                    →  operator reviews + merges
                    →  GitHub auto-closes the Issue via "Fixes #"

So every closed Issue points at exactly the PR that resolved it, and every PR
points back at the Issue that requested it. Nothing closes without a human.

  list                 open drift Issues + their parsed machine blocks
  propose issue=<n>    DRY-RUN the surgical PR (default); confirm=True to stage it
  help

Uses the `gh` CLI via a small subprocess helper. Offline / no-gh → a clean
degraded note. Generic + cover-safe: it never echoes tokens or secrets, and it
refuses path traversal / malformed repo slugs. MIT © Kody Wildfeuer.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "list",
        "propose",
        "help"
      ],
      "type": "string"
    },
    "confirm": {
      "description": "propose: False=DRY-RUN plan (default); True=actually stage the PR",
      "type": "boolean"
    },
    "issue": {
      "description": "propose: the drift Issue number to stage a PR for",
      "type": "integer"
    },
    "label": {
      "description": "list: Issue label to watch (default rapp-drift)",
      "type": "string"
    },
    "repo": {
      "description": "propose: target owner/repo to fix (default from the machine block source)",
      "type": "string"
    },
    "tracker": {
      "description": "list: owner/repo holding the drift Issues (default $DRIFT_TRACKER)",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `drift_watcher_agent.py` and embedded as the fenced Python below (sha256 0d87442bbc4330ab…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `drift_watcher_agent.py` first:

```bash
python3 drift_watcher_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 drift_watcher_agent.py   # or on stdin
python3 drift_watcher_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/drift_watcher_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/drift_watcher_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/drift_watcher/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""DriftWatcherAgent — close the traceability loop on spec drift.

The drift/steward agents FIND drift and (operator-mediated) file GitHub Issues
that carry a machine-readable fix block. This agent is the other half of that
loop: it watches those Issues and STAGES the local-repo fix as a pull request.

It is operator-mediated end to end. It proposes — it never auto-merges and
never auto-closes. The loop stays fully traceable:

    drift detected  →  Issue (rapp-drift-issue/1.0 machine block)
                    →  PR (body says "Fixes #<n>")
                    →  operator reviews + merges
                    →  GitHub auto-closes the Issue via "Fixes #"

So every closed Issue points at exactly the PR that resolved it, and every PR
points back at the Issue that requested it. Nothing closes without a human.

  list                 open drift Issues + their parsed machine blocks
  propose issue=<n>    DRY-RUN the surgical PR (default); confirm=True to stage it
  help

Uses the `gh` CLI via a small subprocess helper. Offline / no-gh → a clean
degraded note. Generic + cover-safe: it never echoes tokens or secrets, and it
refuses path traversal / malformed repo slugs. MIT © Kody Wildfeuer.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone

try:
    from agents.basic_agent import BasicAgent  # type: ignore
except ImportError:
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        class BasicAgent:
            def __init__(self, name="Agent", metadata=None):
                self.name = name
                self.metadata = metadata or {}

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/drift_watcher",
    "version": "1.0.1",
    "display_name": "DriftWatcherAgent",
    "description": ("Watches drift-labeled GitHub Issues via the gh CLI and stages each proposed fix as a pull request; proposes only, never merges or closes."),
    "author": "Kody Wildfeuer",
    "tags": ["drift", "spec", "github", "issues", "pull-request", "traceability",
             "steward", "alignment", "operator-mediated"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

# Where drift Issues live + the label the drift/steward agents stamp on them.
DRIFT_TRACKER = os.environ.get("DRIFT_TRACKER", "kody-w/RAPP")
DRIFT_LABEL = os.environ.get("DRIFT_LABEL", "rapp-drift")

# A repo slug must be exactly owner/name — no nesting, no spaces, no traversal.
_REPO_RE = re.compile(r"^[\w.-]+/[\w.-]+$")
# The fenced machine block the drift Issue carries (schema rapp-drift-issue/1.0).
_FENCE_RE = re.compile(r"```json\s*(\{.*?\})\s*```", re.DOTALL)
# Commit identity (cover-safe: a neutral bot identity, never a real secret).
_GIT_NAME = os.environ.get("DRIFT_BOT_NAME", "drift-watcher")
_GIT_EMAIL = os.environ.get("DRIFT_BOT_EMAIL", "drift-watcher@users.noreply.github.com")


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _run(cmd, cwd=None, timeout=120):
    """Run a subprocess; return (rc, stdout, std err). Never raises on a missing
    binary or a timeout — degrades to a non-zero rc so callers stay offline-safe."""
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or ""), (p.stderr or "")
    except FileNotFoundError:
        return 127, "", f"binary not found: {cmd[0] if cmd else '?'}"
    except subprocess.TimeoutExpired:
        return 124, "", "timed out"
    except Exception as e:  # pragma: no cover - defensive
        return 1, "", str(e)


def _scrub(text):
    """Cover: strip anything token-shaped before it ever leaves the agent."""
    if not text:
        return text
    text = re.sub(r"gh[pousr]_[A-Za-z0-9]{20,}", "[redacted-token]", text)
    text = re.sub(r"github_pat_[A-Za-z0-9_]{20,}", "[redacted-token]", text)
    text = re.sub(r"(?i)(authorization|token|bearer|secret|password)\s*[:=]\s*\S+",
                  r"\1: [redacted]", text)
    return text


def _parse_machine(body):
    """Pull the rapp-drift-issue/1.0 machine block out of an Issue body."""
    for m in _FENCE_RE.finditer(body or ""):
        try:
            obj = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(obj, dict) and str(obj.get("schema", "")).startswith("rapp-drift-issue"):
            return obj
    return None


def _source_to_target(source):
    """Map a machine block 'source' like 'RAPP/specs/skill.md' to
    (repo='kody-w/RAPP', file='specs/skill.md'). The first path segment is the
    repo short-name under the species owner; the rest is the in-repo path."""
    if not source or "/" not in source:
        return None, None
    owner = os.environ.get("DRIFT_OWNER", "kody-w")
    repo_short, _, path = source.partition("/")
    return f"{owner}/{repo_short}", path


def _path_ok(path):
    """Refuse path traversal / absolute paths in the in-repo file path."""
    if not path or path.startswith(("/", "\\")):
        return False
    return ".." not in re.split(r"[\\/]+", path)


class DriftWatcherAgent(BasicAgent):
    def __init__(self):
        self.name = "DriftWatcherAgent"
        self.metadata = {
            "name": self.name,
            "description": ("Watch GitHub drift Issues and stage the fix as a "
                            "pull request (Fixes #) — proposes only, never "
                            "merges or closes. Closes the drift traceability "
                            "loop: Issue → PR → operator merge → auto-close."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["list", "propose", "help"]},
                    "tracker": {"type": "string",
                                "description": "list: owner/repo holding the drift Issues (default $DRIFT_TRACKER)"},
                    "label": {"type": "string",
                              "description": "list: Issue label to watch (default rapp-drift)"},
                    "issue": {"type": "integer",
                              "description": "propose: the drift Issue number to stage a PR for"},
                    "repo": {"type": "string",
                             "description": "propose: target owner/repo to fix (default from the machine block source)"},
                    "confirm": {"type": "boolean",
                                "description": "propose: False=DRY-RUN plan (default); True=actually stage the PR"},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    def system_context(self):
        return ("DriftWatcherAgent closes the drift loop: it watches GitHub "
                "Issues the drift/steward agents filed and stages the local "
                "fix as a pull request that says 'Fixes #<n>'. It is "
                "operator-mediated — it proposes PRs and never merges or "
                "closes. Use it to turn a drift Issue into a reviewable PR.")

    def _env(self, action, status, **f):
        return json.dumps({"schema": "rapp-drift-watcher/1.0", "action": action,
                           "status": status, **f}, indent=2, ensure_ascii=False)

    # ── list: open drift Issues + their parsed machine blocks ──
    def _list(self, kwargs):
        tracker = (kwargs.get("tracker") or DRIFT_TRACKER).strip()
        label = (kwargs.get("label") or DRIFT_LABEL).strip()
        if not _REPO_RE.match(tracker):
            return self._env("list", "error", error=f"invalid tracker slug: {tracker!r} (want owner/repo)")
        rc, out, err = _run(["gh", "issue", "list", "--repo", tracker,
                             "--label", label, "--state", "open",
                             "--json", "number,title,body"])
        if rc != 0:
            return self._env("list", "offline",
                             note="could not reach GitHub Issues via the gh CLI "
                                  "(offline or gh not installed/authed). Try again online.",
                             tracker=tracker, label=label, detail=_scrub(err)[:200])
        try:
            raw = json.loads(out or "[]")
        except ValueError:
            return self._env("list", "error", error="gh returned non-JSON output.")
        issues = []
        for it in raw:
            machine = _parse_machine(it.get("body", ""))
            issues.append({
                "number": it.get("number"),
                "title": it.get("title"),
                "fingerprint": (machine or {}).get("fingerprint"),
                "has_machine_block": machine is not None,
                "machine": machine,
            })
        actionable = [i for i in issues if i["has_machine_block"]]
        return self._env("list", "success",
                         scanned_at=_now(), tracker=tracker, label=label,
                         open_issues=len(issues),
                         actionable=len(actionable),
                         issues=issues,
                         note=("Each actionable Issue carries a rapp-drift-issue/1.0 "
                               "machine block. Run action=propose issue=<number> to "
                               "DRY-RUN the PR that would fix it."))

    # ── propose: dry-run plan (default) or stage the PR (confirm=True) ──
    def _propose(self, kwargs):
        number = kwargs.get("issue")
        if number is None:
            return self._env("propose", "error", error="pass issue=<number>")
        tracker = (kwargs.get("tracker") or DRIFT_TRACKER).strip()
        if not _REPO_RE.match(tracker):
            return self._env("propose", "error", error=f"invalid tracker slug: {tracker!r}")
        confirm = bool(kwargs.get("confirm"))

        # fetch the one Issue's body to read its machine block
        rc, out, err = _run(["gh", "issue", "view", str(number), "--repo", tracker,
                             "--json", "number,title,body"])
        if rc != 0:
            return self._env("propose", "offline",
                             note="could not read the drift Issue via the gh CLI "
                                  "(offline or gh not installed/authed). Try again online.",
                             tracker=tracker, issue=number, detail=_scrub(err)[:200])
        try:
            issue = json.loads(out or "{}")
        except ValueError:
            return self._env("propose", "error", error="gh returned non-JSON for the Issue.")
        machine = _parse_machine(issue.get("body", ""))
        if not machine:
            return self._env("propose", "error",
                             issue=number,
                             error="Issue has no rapp-drift-issue/1.0 machine block — nothing to stage.")

        fingerprint = machine.get("fingerprint") or f"issue-{number}"
        stale = machine.get("stale")
        replace_with = machine.get("replace_with")
        source = machine.get("source")

        # resolve the target repo + file
        repo = (kwargs.get("repo") or "").strip()
        if repo:
            target_repo, _, _ = repo, None, None
            _, file_path = _source_to_target(source)
        else:
            target_repo, file_path = _source_to_target(source)

        # ── guards ──
        if not target_repo or not _REPO_RE.match(target_repo):
            return self._env("propose", "error",
                             error=f"could not resolve a valid target repo (got {target_repo!r}). "
                                   "Pass repo=owner/repo.",
                             machine_source=source)
        if not file_path or not _path_ok(file_path):
            return self._env("propose", "error",
                             error=f"refusing unsafe / unresolved file path: {file_path!r}",
                             machine_source=source)
        if not stale or not replace_with:
            return self._env("propose", "error",
                             error="machine block missing 'stale' and/or 'replace_with' — "
                                   "no surgical change to make.",
                             machine=machine)

        branch = f"drift/{fingerprint}"
        plan = {
            "target_repo": target_repo,
            "target_file": file_path,
            "surgical_change": {
                "find": stale,
                "replace_with": replace_with,
                "kind": "literal string replacement",
            },
            "would_create": {
                "branch": branch,
                "pr_body_references": f"Fixes #{number}",
                "issue_comment": "the PR url (for traceability)",
            },
            "traceability": (f"Issue #{number} → PR (body 'Fixes #{number}') → operator "
                             "merges → GitHub auto-closes the Issue. Closed Issue ↔ "
                             "resolving PR is a permanent two-way link."),
        }

        # DRY-RUN (default): describe the plan, touch nothing.
        if not confirm:
            return self._env("propose", "dry_run",
                             issue=number, fingerprint=fingerprint,
                             plan=plan,
                             mode="plan",
                             note=("DRY-RUN — nothing was changed. This is the PR that "
                                   "WOULD be staged. Re-run with confirm=True to actually "
                                   "create the branch, apply the surgical replacement, push, "
                                   "and open the PR. The operator still merges (never me)."),
                             operator_mediated=True)

        # confirm=True: actually stage the PR.
        return self._stage(number, tracker, target_repo, file_path, stale,
                           replace_with, branch, fingerprint, plan)

    def _stage(self, number, tracker, target_repo, file_path, stale,
               replace_with, branch, fingerprint, plan):
        tmp = tempfile.mkdtemp(prefix="drift-watcher-")
        clone_dir = os.path.join(tmp, "repo")
        try:
            rc, out, err = _run(["gh", "repo", "clone", target_repo, clone_dir,
                                "--", "--depth", "1"])
            if rc != 0:
                return self._env("propose", "offline",
                                 issue=number,
                                 note="could not clone the target repo (offline or no access).",
                                 target_repo=target_repo, detail=_scrub(err)[:200])

            abs = os.path.normpath(os.path.join(clone_dir, file_path))
            # re-assert containment after normalization (defense in depth)
            if not abs.startswith(os.path.normpath(clone_dir) + os.sep):
                return self._env("propose", "error",
                                 error="resolved path escapes the repo — refusing.",
                                 file=file_path)
            if not os.path.isfile(abs):
                return self._env("propose", "stale_not_found",
                                 issue=number, target_repo=target_repo, file=file_path,
                                 note="the named file is not in the target repo — nothing changed.")
            with open(abs, "r", encoding="utf-8") as fh:
                content = fh.read()
            # word-boundary-safe replacement: a version token like "rapp-egg/1"
            # must NOT also hit "rapp-egg/10" or "rapp-egg/1.1". If the stale
            # token ends in a digit, forbid a following digit/dot.
            pattern = re.escape(stale) + (r"(?![0-9.])" if stale[-1:].isdigit() else "")
            new_content, n_repl = re.subn(pattern, lambda _m: replace_with, content)
            if n_repl == 0:
                return self._env("propose", "stale_not_found",
                                 issue=number, target_repo=target_repo, file=file_path,
                                 stale=stale,
                                 note="the stale token was not found in the file — "
                                      "nothing changed (the drift may already be fixed).")
            with open(abs, "w", encoding="utf-8") as fh:
                fh.write(new_content)

            git = ["git", "-C", clone_dir, "-c", f"user.name={_GIT_NAME}",
                   "-c", f"user.email={_GIT_EMAIL}"]
            steps = [
                git + ["checkout", "-b", branch],
                git + ["add", file_path],
                git + ["commit", "-m",
                       f"Fix drift {fingerprint}: align {file_path} to canon\n\nFixes #{number}"],
                git + ["push", "-u", "origin", branch],
            ]
            for step in steps:
                rc, out, err = _run(step)
                if rc != 0:
                    return self._env("propose", "error",
                                     issue=number,
                                     error=f"git step failed: {' '.join(step[3:])[:60]}",
                                     detail=_scrub(err)[:200])

            pr_body = (f"Fixes #{number}\n\n"
                       f"Surgical drift fix `{fingerprint}`: in `{file_path}`, replace the "
                       f"stale token with the canonical one.\n\n"
                       f"- find: `{stale}`\n- replace_with: `{replace_with}`\n\n"
                       "Operator-mediated: staged by DriftWatcherAgent, which never merges "
                       "or closes. Merging this PR auto-closes the Issue via `Fixes #` — "
                       "that is the permanent two-way traceability link.")
            rc, out, err = _run(["gh", "pr", "create", "--repo", target_repo,
                                "--head", branch, "--base", "main",
                                "--title", f"Fix drift {fingerprint}: align {file_path}",
                                "--body", pr_body])
            if rc != 0:
                return self._env("propose", "error",
                                 issue=number,
                                 error="branch pushed but `gh pr create` failed.",
                                 branch=branch, detail=_scrub(err)[:200])
            pr_url = (out or "").strip().splitlines()[-1] if out else ""

            # comment the PR url back on the Issue (traceability) — never close it
            _run(["gh", "issue", "comment", str(number), "--repo", tracker,
                 "--body", f"Drift fix staged as a PR (operator merges to close): {pr_url}"])

            return self._env("propose", "staged",
                             issue=number, fingerprint=fingerprint,
                             target_repo=target_repo, file=file_path,
                             branch=branch, pr_url=pr_url,
                             plan=plan,
                             traceability=(f"PR references 'Fixes #{number}'. The operator "
                                           "reviews + merges; GitHub auto-closes the Issue. "
                                           "I did NOT merge and did NOT close."),
                             operator_mediated=True,
                             note="PR opened. Awaiting operator review + merge.")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "list").lower()

        if action == "help" or action not in ("list", "propose"):
            return (
                "DriftWatcherAgent — close the drift traceability loop.\n"
                "  action=list                     open drift Issues + parsed machine blocks\n"
                "  action=propose issue=<n>        DRY-RUN the surgical PR that would fix it\n"
                "  action=propose issue=<n> confirm=true   actually stage the PR (branch + push + PR + comment)\n"
                "  tracker=owner/repo  label=rapp-drift     (optional) where to watch / which label\n"
                "  repo=owner/repo                 (optional) override the target repo to fix\n"
                "operator-mediated; proposes PRs, never merges. The PR says 'Fixes #<n>' so "
                "the operator's merge auto-closes the Issue — issue ↔ PR stays a permanent "
                "two-way link.")

        if action == "list":
            return self._list(kwargs)
        return self._propose(kwargs)


if __name__ == "__main__":
    print(DriftWatcherAgent().perform(action="help"))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
