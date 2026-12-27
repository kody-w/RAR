---
name: "rar-kody-w-rapp-sentinel"
description: "Run the RAPP Sentinel from the brainstem: free health verdicts over your declared GitHub targets, a roll-call of N mutually-verifying AI watchers, published heads peers can check, overnight standup reports \u2014 a watchdog that can't quietly lie."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp_sentinel_agent", "rar_sha256": "21c1590863a76733ea61aad02ff93d6ef2f89b5f386d76a2417c4794e5bc944d", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["sentinel", "watchdog", "health", "monitoring", "rapp1", "neighborhood", "trifecta", "devtools"]}
---

RAPP Sentinel — a watchdog that can't quietly lie to you, from the brainstem.

Drives kody-w/rapp-sentinel (public, MIT): N AIs each keeping a tamper-evident
rapp/1 chain the others can verify; health checks are free and only failure may
invoke a model. This agent installs the sentinel code once (a shallow clone into
~/.rapp/sentinel/pack, or point `code_dir` at an existing checkout such as a live
~/rapp-sentinel install) and runs its own scripts as subprocesses, so the agent
never re-implements a check — every verdict here is the sentinel's own verdict.

Doctrine it enforces (TRIFECTA-PATTERN.md §6d), quoted because it decides how
you should read the output:
  R1 receipts aren't evidence — read the artifact, not the log line about it.
  R2 ran isn't worked — a green cron with no output is a stall.
  R3 require known-good, never enumerate known-bad.

Actions: setup, health, status, tick, roll_call, publish, peers, anchors,
verify, standup, diagnose, checks, config, explain, install_launchd. Level 0
(the default config) spends no model tokens; a tick at level 0 observes and
notifies only. Prereqs: git, python3 (3.9+); `gh` (authenticated) for the
GitHub checks; the Copilot CLI only for levels 1+. No secrets, no env vars.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do. Default: status.",
      "enum": [
        "setup",
        "health",
        "status",
        "tick",
        "roll_call",
        "publish",
        "peers",
        "anchors",
        "verify",
        "standup",
        "diagnose",
        "checks",
        "config",
        "explain",
        "install_launchd"
      ],
      "type": "string"
    },
    "check_id": {
      "description": "checks: return just this check's manifest row.",
      "type": "string"
    },
    "code_dir": {
      "description": "Existing rapp-sentinel checkout to drive (e.g. a live ~/rapp-sentinel install). Default: a shallow clone at ~/.rapp/sentinel/pack, fetched on first use.",
      "type": "string"
    },
    "confirm": {
      "description": "install_launchd: must be true (loads launchd jobs).",
      "type": "boolean"
    },
    "home_dir": {
      "description": "SENTINEL_HOME \u2014 where this instance's config/state/chains live. Default: ~/.rapp/sentinel/instance. Pass the same value as code_dir to drive a live install in place (its state sits beside the code).",
      "type": "string"
    },
    "hours": {
      "description": "standup: report window in hours (default 14).",
      "type": "integer"
    },
    "instance_name": {
      "description": "config: display name for this instance.",
      "type": "string"
    },
    "level": {
      "description": "config: set the autonomy dial 0-3.",
      "type": "integer"
    },
    "notify_handle": {
      "description": "config: iMessage/SMS handle for alerts.",
      "type": "string"
    },
    "timeout": {
      "description": "Subprocess ceiling in seconds (default 900).",
      "type": "integer"
    },
    "update": {
      "description": "setup: git pull an existing pack clone (molt).",
      "type": "boolean"
    },
    "watch_repos": {
      "description": "config: replace the owner/name list of repos to watch.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_sentinel_agent.py` and embedded as the fenced Python below (sha256 21c1590863a76733…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_sentinel_agent.py` first:

```bash
python3 rapp_sentinel_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_sentinel_agent.py   # or on stdin
python3 rapp_sentinel_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rapp_sentinel_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_sentinel_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rapp_sentinel_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""RAPP Sentinel — a watchdog that can't quietly lie to you, from the brainstem.

Drives kody-w/rapp-sentinel (public, MIT): N AIs each keeping a tamper-evident
rapp/1 chain the others can verify; health checks are free and only failure may
invoke a model. This agent installs the sentinel code once (a shallow clone into
~/.rapp/sentinel/pack, or point `code_dir` at an existing checkout such as a live
~/rapp-sentinel install) and runs its own scripts as subprocesses, so the agent
never re-implements a check — every verdict here is the sentinel's own verdict.

Doctrine it enforces (TRIFECTA-PATTERN.md §6d), quoted because it decides how
you should read the output:
  R1 receipts aren't evidence — read the artifact, not the log line about it.
  R2 ran isn't worked — a green cron with no output is a stall.
  R3 require known-good, never enumerate known-bad.

Actions: setup, health, status, tick, roll_call, publish, peers, anchors,
verify, standup, diagnose, checks, config, explain, install_launchd. Level 0
(the default config) spends no model tokens; a tick at level 0 observes and
notifies only. Prereqs: git, python3 (3.9+); `gh` (authenticated) for the
GitHub checks; the Copilot CLI only for levels 1+. No secrets, no env vars.
"""

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/rapp_sentinel_agent",
    "version": "1.0.0",
    "display_name": "RAPP Sentinel",
    "description": (
        "Run the RAPP Sentinel from the brainstem: free health verdicts over your declared "
        "GitHub targets, a roll-call of N mutually-verifying AI watchers, published heads "
        "peers can check, overnight standup reports — a watchdog that can't quietly lie."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["sentinel", "watchdog", "health", "monitoring", "rapp1", "neighborhood", "trifecta", "devtools"],
    "category": "devtools",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "external_prereqs": [
        "git",
        "gh (GitHub CLI, authenticated) for the GitHub health checks",
        "optional: GitHub Copilot CLI for levels 1+ (repair/evolve arms)",
        "optional: macOS launchd for install_launchd (every-15-minutes tick)",
    ],
    "example_call": {"args": {"action": "health"}},
}

PACK_REPO = "https://github.com/kody-w/rapp-sentinel"
ACTIONS = ("setup", "health", "status", "tick", "roll_call", "publish", "peers", "anchors",
           "verify", "standup", "diagnose", "checks", "config", "explain", "install_launchd")

EXPLAIN = {
    "pattern": "N AIs walk into a bar: a declarable roster of watchers (any vendor) each keeping a "
               "hash-chained rapp/1 frame log the others can verify. Health checks are stdlib and free; "
               "only failure may spend a model. Freedom to change things is a dial (level 0-3), not a switch.",
    "levels": {
        "0": "observe + notify only (default; costs nothing)",
        "1": "diagnose with a model on failure, no writes",
        "2": "repair: model may open PRs against declared targets; outsider smoke tests allowed",
        "3": "evolve: proactive art/contribution arm, only while healthy",
    },
    "rules": {
        "R1": "receipts aren't evidence — read the artifact, not the log line about it",
        "R2": "ran isn't worked — a green run with no output is a stall",
        "R3": "require known-good, never enumerate known-bad",
    },
    "trust_model": "An outside neighbor is trusted exactly as far as its published head can be checked "
                   "against what it published before: you can catch a peer that stalled, never one that lied.",
    "docs": ["README.md", "TRIFECTA-PATTERN.md", "N-AIS-WALK-INTO-A-BAR.md", "JOINING.md", "SPEC-rapp1.md"],
    "repo": PACK_REPO,
}


def _root():
    raw = os.environ.get("RAPP_SENTINEL_AGENT_HOME", "").strip()
    return Path(raw).expanduser() if raw else Path.home() / ".rapp" / "sentinel"


class RappSentinel(BasicAgent):
    def __init__(self):
        self.name = "RappSentinel"
        self.metadata = {
            "name": self.name,
            "description": (
                "Operate the RAPP Sentinel — the tamper-evident watchdog for GitHub-native platforms. "
                "action='health' runs every check (free, stdlib) and returns the verdict: status "
                "healthy/degraded/critical, which check ids failed and why. action='status' reads the "
                "last tick's heartbeat plus the neighbors' roll-call. action='tick' runs one sentinel "
                "tick (level 0 spends nothing). roll_call/verify/publish/peers/anchors drive the rapp/1 "
                "neighborhood chains. standup renders the overnight shift report; diagnose prints the "
                "dependency page; checks lists the required check ids; config reads or edits the "
                "instance config (level, watch_repos, notify); explain returns the doctrine (R1/R2/R3, "
                "levels). Use for anything about watchdogs, health checks, chains that can't lie, "
                "sentinel neighborhoods, or 'is my platform actually moving'."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": list(ACTIONS), "description": "What to do. Default: status."},
                    "code_dir": {"type": "string", "description": (
                        "Existing rapp-sentinel checkout to drive (e.g. a live ~/rapp-sentinel install). "
                        "Default: a shallow clone at ~/.rapp/sentinel/pack, fetched on first use.")},
                    "home_dir": {"type": "string", "description": (
                        "SENTINEL_HOME — where this instance's config/state/chains live. Default: "
                        "~/.rapp/sentinel/instance. Pass the same value as code_dir to drive a live install "
                        "in place (its state sits beside the code).")},
                    "hours": {"type": "integer", "description": "standup: report window in hours (default 14)."},
                    "watch_repos": {"type": "array", "items": {"type": "string"},
                                    "description": "config: replace the owner/name list of repos to watch."},
                    "level": {"type": "integer", "description": "config: set the autonomy dial 0-3."},
                    "notify_handle": {"type": "string", "description": "config: iMessage/SMS handle for alerts."},
                    "instance_name": {"type": "string", "description": "config: display name for this instance."},
                    "check_id": {"type": "string", "description": "checks: return just this check's manifest row."},
                    "confirm": {"type": "boolean", "description": "install_launchd: must be true (loads launchd jobs)."},
                    "update": {"type": "boolean", "description": "setup: git pull an existing pack clone (molt)."},
                    "timeout": {"type": "integer", "description": "Subprocess ceiling in seconds (default 900)."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── plumbing ─────────────────────────────────────────────────────────
    def _code(self, params):
        raw = (params.get("code_dir") or "").strip()
        if raw:
            code = Path(raw).expanduser()
            if not (code / "health.py").exists() or not (code / "sentinel.py").exists():
                return None, "%s is not a rapp-sentinel checkout (no health.py/sentinel.py)" % code
            return code, None
        pack = _root() / "pack"
        if (pack / "health.py").exists():
            if params.get("update"):
                subprocess.run(["git", "-C", str(pack), "pull", "--ff-only", "-q"], capture_output=True,
                               text=True, timeout=300, stdin=subprocess.DEVNULL)
            return pack, None
        if not shutil.which("git"):
            return None, "git is required to fetch %s" % PACK_REPO
        pack.parent.mkdir(parents=True, exist_ok=True)
        try:
            r = subprocess.run(["git", "clone", "--depth", "1", PACK_REPO, str(pack)], capture_output=True,
                               text=True, timeout=300, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return None, "git clone timed out"
        if r.returncode != 0 or not (pack / "health.py").exists():
            return None, "could not clone %s: %s" % (PACK_REPO, (r.stderr or "")[-300:].strip())
        return pack, None

    def _home(self, params, code):
        raw = (params.get("home_dir") or "").strip()
        home = Path(raw).expanduser() if raw else _root() / "instance"
        home.mkdir(parents=True, exist_ok=True)
        # A fresh instance is seeded from the pack's examples: config at level 0
        # (nothing spent, nothing loaded) and the repo's direction.json (the
        # declared situation + targets the ecosystem sweep reads at runtime).
        # Existing files are never touched — a live install's state is its own.
        for name, src in (("config.json", "config.example.json"), ("direction.json", "direction.json")):
            dst = home / name
            if not dst.exists() and (code / src).exists() and dst.resolve() != (code / src).resolve():
                shutil.copy2(code / src, dst)
        return home

    def _env(self, code, home):
        env = dict(os.environ, NO_COLOR="1")
        if home.resolve() != code.resolve():
            env["SENTINEL_HOME"] = str(home)
        else:
            env.pop("SENTINEL_HOME", None)
        return env

    def _run(self, code, home, argv, timeout=900):
        try:
            r = subprocess.run([sys.executable] + argv, capture_output=True, text=True, timeout=timeout,
                               cwd=str(code), stdin=subprocess.DEVNULL, env=self._env(code, home))
        except subprocess.TimeoutExpired:
            return None, {"status": "error", "message": "%s timed out after %ss" % (argv[0], timeout)}
        return r, None

    @staticmethod
    def _json(text):
        text = (text or "").strip()
        if not text:
            return None
        try:
            return json.loads(text)
        except Exception:
            # some scripts print log lines before the JSON; take the last balanced object
            i = text.find("{")
            if i >= 0:
                try:
                    return json.loads(text[i:])
                except Exception:
                    pass
        return None

    @staticmethod
    def _read(path):
        try:
            return json.loads(Path(path).read_text())
        except Exception:
            return None

    # ── actions ──────────────────────────────────────────────────────────
    def _setup(self, code, home):
        head = subprocess.run(["git", "-C", str(code), "rev-parse", "--short", "HEAD"], capture_output=True,
                              text=True, stdin=subprocess.DEVNULL)
        cfg = self._read(home / "config.json") or {}
        return {"status": "success", "code_dir": str(code), "home_dir": str(home),
                "code_head": (head.stdout or "").strip() or "unknown",
                "level": cfg.get("level"), "instance_name": cfg.get("instance_name"),
                "watch_repos": cfg.get("watch_repos", []),
                "gh": bool(shutil.which("gh")), "copilot": bool(shutil.which("copilot")),
                "next": "action='health' for a free verdict; action='config' to set watch_repos/level"}

    def _health(self, code, home, timeout):
        r, err = self._run(code, home, ["health.py"], timeout)
        if err:
            return err
        doc = self._json(r.stdout)
        if not doc:
            return {"status": "error", "message": (r.stderr or r.stdout or "health.py produced no verdict")[-800:]}
        failed = [{"id": c["id"], "severity": c.get("severity"), "detail": c.get("detail")}
                  for c in doc.get("checks", []) if not c.get("ok")]
        return {"status": "success", "verdict": doc.get("status"), "generated": doc.get("generated"),
                "checks_run": len(doc.get("checks", [])), "failed": failed,
                "critical": doc.get("critical", []), "summary": doc.get("summary")}

    def _status(self, code, home, timeout):
        last = self._read(home / "state" / "last_run.json")
        r, err = self._run(code, home, ["neighborhood.py", "roll-call"], min(timeout, 120))
        roll = self._json(r.stdout) if r else None
        cfg = self._read(home / "config.json") or {}
        stop = (home / "STOP").exists()
        return {"status": "success", "instance": cfg.get("instance_name"), "level": cfg.get("level"),
                "stopped": stop, "last_run": last or "no tick has run yet (action='tick' or 'health')",
                "roll_call": roll if roll is not None else (err or {"note": "no chains yet"}),
                "home_dir": str(home), "code_dir": str(code)}

    def _tick(self, code, home, timeout):
        r, err = self._run(code, home, ["sentinel.py"], timeout)
        if err:
            return err
        last = self._read(home / "state" / "last_run.json")
        return {"status": "success" if r.returncode == 0 else "error", "exit": r.returncode,
                "log": (r.stdout or "").strip()[-2000:], "stderr": (r.stderr or "").strip()[-600:],
                "last_run": last}

    def _nbhd(self, code, home, sub, timeout):
        r, err = self._run(code, home, ["neighborhood.py", sub], min(timeout, 300))
        if err:
            return err
        doc = self._json(r.stdout)
        if doc is None:
            return {"status": "error", "message": (r.stderr or r.stdout or "no output")[-800:]}
        out = {"status": "success", "result": doc}
        if sub == "publish":
            out["head_path"] = str(home / "public" / "sentinel-head.json")
        return out

    def _verify(self, code, home, timeout):
        r, err = self._run(code, home, ["neighborhood.py", "roll-call"], min(timeout, 120))
        if err:
            return err
        roll = self._json(r.stdout) or {}
        broken = {k: v.get("chain_detail") for k, v in roll.items() if v.get("frames") and not v.get("chain_ok")}
        return {"status": "success", "chains_ok": not broken, "broken": broken,
                "neighbors": {k: {"frames": v.get("frames"), "alive": v.get("alive"),
                                  "age_minutes": v.get("age_minutes")} for k, v in roll.items()}}

    def _standup(self, code, home, hours, timeout):
        r, err = self._run(code, home, ["standup.py", "--hours=%d" % hours], timeout)
        if err:
            return err
        return {"status": "success" if r.returncode == 0 else "error", "line": (r.stdout or "").strip()[-600:],
                "report": str(home / "dashboard" / "index.html"), "stderr": (r.stderr or "").strip()[-400:]}

    def _diagnose(self, code, home, timeout):
        r, err = self._run(code, home, ["sentinel.py", "diagnose"], timeout)
        if err:
            return err
        return {"status": "success" if r.returncode == 0 else "error", "exit": r.returncode,
                "page": (r.stdout or "").strip()[-4000:], "stderr": (r.stderr or "").strip()[-400:]}

    def _checks(self, code, check_id):
        doc = self._read(code / "required_checks.json")
        if not isinstance(doc, dict) or not isinstance(doc.get("required"), list):
            return {"status": "error", "message": "required_checks.json unreadable or unexpected shape"}
        ids = [str(x) for x in doc["required"]]
        kinds = doc.get("kinds") if isinstance(doc.get("kinds"), dict) else {}
        if check_id:
            if check_id not in ids:
                return {"status": "error", "message": "unknown id %s (ids never rename; see action='checks')" % check_id}
            return {"status": "success", "check": {"id": check_id, "required": True, **(kinds.get(check_id) or {})}}
        return {"status": "success", "count": len(ids), "ids": ids,
                "kinds": {k: v for k, v in kinds.items() if k in ids},
                "outsider_platforms": doc.get("outsider_platforms"),
                "unpaired_accepted": doc.get("unpaired_accepted")}

    def _config(self, home, params):
        cfg_path = home / "config.json"
        cfg = self._read(cfg_path)
        if cfg is None:
            return {"status": "error", "message": "%s missing or unreadable" % cfg_path}
        changed = {}
        if isinstance(params.get("watch_repos"), list):
            cfg["watch_repos"] = [str(x) for x in params["watch_repos"]]
            changed["watch_repos"] = cfg["watch_repos"]
        if params.get("level") is not None:
            lvl = int(params["level"])
            if lvl not in (0, 1, 2, 3):
                return {"status": "error", "message": "level must be 0-3"}
            cfg["level"] = lvl
            changed["level"] = lvl
        if params.get("notify_handle"):
            cfg["notify_handle"] = str(params["notify_handle"])
            cfg["notify"] = True
            changed["notify_handle"] = cfg["notify_handle"]
        if params.get("instance_name"):
            cfg["instance_name"] = str(params["instance_name"])
            changed["instance_name"] = cfg["instance_name"]
        if changed:
            cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
        view = {k: cfg.get(k) for k in ("instance_name", "instance_slug", "level", "notify", "notify_handle",
                                       "watch_repos", "repair_enabled", "daily_escalation_budget")}
        return {"status": "success", "changed": changed, "config": view, "path": str(cfg_path)}

    def _install_launchd(self, code, home, params, timeout):
        if platform.system() != "Darwin":
            return {"status": "error", "message": "install_launchd needs macOS launchd; run health/tick from your own scheduler"}
        if not params.get("confirm"):
            return {"status": "error", "message": "loads launchd jobs (a tick every 15 minutes) — pass confirm=true"}
        argv = ["./install-launchd.sh"] + (["--home", str(home)] if home.resolve() != code.resolve() else [])
        try:
            r = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(code),
                               stdin=subprocess.DEVNULL, env=self._env(code, home))
        except subprocess.TimeoutExpired:
            return {"status": "error", "message": "installer timed out"}
        return {"status": "success" if r.returncode == 0 else "error", "exit": r.returncode,
                "log": (r.stdout or "").strip()[-1500:], "stderr": (r.stderr or "").strip()[-600:]}

    # ── entry ────────────────────────────────────────────────────────────
    def perform(self, **kwargs):
        params = dict(kwargs)
        action = (params.get("action") or "status").strip().lower()
        if action not in ACTIONS:
            return json.dumps({"status": "error", "message": "unknown action %r; one of %s" % (action, list(ACTIONS))})
        if action == "explain":
            return json.dumps({"status": "success", "explain": EXPLAIN}, indent=2)
        try:
            timeout = max(30, int(params.get("timeout") or 900))
        except (TypeError, ValueError):
            timeout = 900
        code, err = self._code(params)
        if err:
            return json.dumps({"status": "error", "message": err})
        home = self._home(params, code)
        try:
            if action == "setup":
                out = self._setup(code, home)
            elif action == "health":
                out = self._health(code, home, timeout)
            elif action == "status":
                out = self._status(code, home, timeout)
            elif action == "tick":
                out = self._tick(code, home, timeout)
            elif action in ("roll_call", "publish", "peers", "anchors"):
                out = self._nbhd(code, home, action.replace("_", "-"), timeout)
            elif action == "verify":
                out = self._verify(code, home, timeout)
            elif action == "standup":
                out = self._standup(code, home, int(params.get("hours") or 14), timeout)
            elif action == "diagnose":
                out = self._diagnose(code, home, timeout)
            elif action == "checks":
                out = self._checks(code, params.get("check_id"))
            elif action == "config":
                out = self._config(home, params)
            else:
                out = self._install_launchd(code, home, params, timeout)
        except Exception as e:  # a broken agent, not a broken platform — say so
            out = {"status": "error", "message": "%s: %s" % (type(e).__name__, e)}
        return json.dumps(out, indent=2, default=str)


if __name__ == "__main__":
    a = RappSentinel()
    args = {}
    for tok in sys.argv[1:]:
        if "=" in tok:
            k, v = tok.split("=", 1)
            args[k] = v
        else:
            args["action"] = tok
    print(a.perform(**args))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
