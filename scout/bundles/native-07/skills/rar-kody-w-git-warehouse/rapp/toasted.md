---
name: "rar-kody-w-git-warehouse"
description: "Turn any repository's data into a queryable, time-tracked warehouse using the public git-scraping + Datasette methodology (commit data to git on every change so the git history becomes a time-series database; shape it with a small .py on each commit; query it with Datasette). Use when the user wants to: build/refresh a data warehouse from files in a repo, 'git-scrape' a dataset so changes are tracked over time, prepare data for Datasette, or get a queryable view of a growing dataset. ACTIONS: 'shape' runs a shaper .py over the repo's data to (re)build warehouse files and returns row/table stats; 'scrape' does shape then git add+commit the warehouse so the commit history is the time-series (the heart of the pattern); 'serve' returns the exact `datasette` command + metadata to query the warehouse locally; 'history' summarizes how the warehouse changed across recent commits (the time axis). Everything is injectable: 'repo' (the git repo path), 'shaper' (path to the build/shape .py to run, relative to repo or absolute), 'warehouse' (the output dir, default 'warehouse'), and 'message' (the commit message). It returns the grounded stats AND a persona_directive so you can explain the result in a pragmatic, ship-small-tools data voice."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/git_warehouse_agent", "rar_sha256": "eb7b05da0183c37da67b7c1a480731cce05da42753401aa4df86581373c307c3", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["data", "datasette", "git-scraping", "warehouse", "devtools"]}
---

GitWarehouse — a "data-journalist twin" that turns any repo's data into a queryable, time-tracked
warehouse using the public git-scraping + Datasette methodology (the pattern popularized by Simon
Willison): commit data to git on every change so the GIT HISTORY itself becomes a time-series
database, shape it with a small .py on each commit, and serve/query it with Datasette.

It does the real work deterministically (run the shaper, scrape into git, compute the Datasette
command + stats) and returns a persona_directive so the host brainstem LLM can explain the result
in a pragmatic, build-small-tools data voice. (Receipts engine + host-voice pattern — the agent
gathers the grounded facts; the host supplies the voice.)

Everything is injectable: point it at any repo, any shaper script, any data glob. Nothing is
hardcoded; no PII. Drop-in (BasicAgent), no core changes. Needs git on PATH; Datasette is optional
(it returns the exact command to run rather than requiring it installed).

Actions:
  shape    run the shaper .py over the repo's data -> (re)build the warehouse files; return stats
  scrape   shape, then git add+commit the warehouse (the git-scraper step: history = time-series)
  serve    return the Datasette command + metadata to query the warehouse locally
  history  summarize how the warehouse has changed over git commits (the time axis)

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "shape = run the shaper to (re)build the warehouse; scrape = shape then git-commit it (history becomes the time-series); serve = return the datasette command; history = summarize warehouse changes over commits. Default scrape.",
      "enum": [
        "shape",
        "scrape",
        "serve",
        "history"
      ],
      "type": "string"
    },
    "message": {
      "description": "For scrape: the git commit message. Defaults to a timestamped git-scraper-style message.",
      "type": "string"
    },
    "push": {
      "description": "For scrape: also `git push` after committing (publishes the warehouse). Default false.",
      "type": "boolean"
    },
    "repo": {
      "description": "Absolute path to the git repository whose data to warehouse. Required for all actions.",
      "type": "string"
    },
    "shaper": {
      "description": "Path to the shaper .py to run (the script that reads the repo's raw data and emits the warehouse files). Relative to repo or absolute. Defaults to 'warehouse/build.py'.",
      "type": "string"
    },
    "warehouse": {
      "description": "Warehouse output directory within the repo (where the shaper writes events.jsonl / frames.jsonl / metadata.json / stats.json). Default 'warehouse'.",
      "type": "string"
    }
  },
  "required": [
    "repo"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `git_warehouse_agent.py` and embedded as the fenced Python below (sha256 eb7b05da0183c37d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `git_warehouse_agent.py` first:

```bash
python3 git_warehouse_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 git_warehouse_agent.py   # or on stdin
python3 git_warehouse_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/git_warehouse_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/git_warehouse_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/git_warehouse_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
GitWarehouse — a "data-journalist twin" that turns any repo's data into a queryable, time-tracked
warehouse using the public git-scraping + Datasette methodology (the pattern popularized by Simon
Willison): commit data to git on every change so the GIT HISTORY itself becomes a time-series
database, shape it with a small .py on each commit, and serve/query it with Datasette.

It does the real work deterministically (run the shaper, scrape into git, compute the Datasette
command + stats) and returns a persona_directive so the host brainstem LLM can explain the result
in a pragmatic, build-small-tools data voice. (Receipts engine + host-voice pattern — the agent
gathers the grounded facts; the host supplies the voice.)

Everything is injectable: point it at any repo, any shaper script, any data glob. Nothing is
hardcoded; no PII. Drop-in (BasicAgent), no core changes. Needs git on PATH; Datasette is optional
(it returns the exact command to run rather than requiring it installed).

Actions:
  shape    run the shaper .py over the repo's data -> (re)build the warehouse files; return stats
  scrape   shape, then git add+commit the warehouse (the git-scraper step: history = time-series)
  serve    return the Datasette command + metadata to query the warehouse locally
  history  summarize how the warehouse has changed over git commits (the time axis)
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/git_warehouse_agent",
    "version": "1.0.1",
    "display_name": "Git Warehouse",
    "description": "Builds a queryable git-tracked warehouse from any repo's data by running a shaper script, committing on change, and emitting the Datasette command.",
    "author": "kody-w",
    "tags": [
        "data",
        "datasette",
        "git-scraping",
        "warehouse",
        "devtools"
    ],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}

import os, json, subprocess, shutil


try:
    from agents.basic_agent import BasicAgent  # RAR layout
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        try:
            from openrappter.agents.basic_agent import BasicAgent
        except Exception:
            class BasicAgent:
                def __init__(self, name=None, metadata=None):
                    if name is not None: self.name = name
                    if metadata is not None: self.metadata = metadata
                def perform(self, **k): return "Not implemented."


def _have(b): return shutil.which(b) is not None


def _git(repo, *args, timeout=60):
    try:
        r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout or "").strip(), (r.stderr or "").strip()
    except Exception as e:
        return 1, "", str(e)


class GitWarehouseAgent(BasicAgent):
    def __init__(self):
        self.name = "GitWarehouse"
        self.metadata = {
            "name": self.name,
            "description": (
                "Turn any repository's data into a queryable, time-tracked warehouse using the public "
                "git-scraping + Datasette methodology (commit data to git on every change so the git history "
                "becomes a time-series database; shape it with a small .py on each commit; query it with Datasette). "
                "Use when the user wants to: build/refresh a data warehouse from files in a repo, 'git-scrape' a "
                "dataset so changes are tracked over time, prepare data for Datasette, or get a queryable view of a "
                "growing dataset. ACTIONS: 'shape' runs a shaper .py over the repo's data to (re)build warehouse "
                "files and returns row/table stats; 'scrape' does shape then git add+commit the warehouse so the "
                "commit history is the time-series (the heart of the pattern); 'serve' returns the exact `datasette` "
                "command + metadata to query the warehouse locally; 'history' summarizes how the warehouse changed "
                "across recent commits (the time axis). Everything is injectable: 'repo' (the git repo path), "
                "'shaper' (path to the build/shape .py to run, relative to repo or absolute), 'warehouse' (the output "
                "dir, default 'warehouse'), and 'message' (the commit message). It returns the grounded stats AND a "
                "persona_directive so you can explain the result in a pragmatic, ship-small-tools data voice."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["shape", "scrape", "serve", "history"],
                               "description": "shape = run the shaper to (re)build the warehouse; scrape = shape then git-commit it (history becomes the time-series); serve = return the datasette command; history = summarize warehouse changes over commits. Default scrape."},
                    "repo": {"type": "string", "description": "Absolute path to the git repository whose data to warehouse. Required for all actions."},
                    "shaper": {"type": "string", "description": "Path to the shaper .py to run (the script that reads the repo's raw data and emits the warehouse files). Relative to repo or absolute. Defaults to 'warehouse/build.py'."},
                    "warehouse": {"type": "string", "description": "Warehouse output directory within the repo (where the shaper writes events.jsonl / frames.jsonl / metadata.json / stats.json). Default 'warehouse'."},
                    "message": {"type": "string", "description": "For scrape: the git commit message. Defaults to a timestamped git-scraper-style message."},
                    "push": {"type": "boolean", "description": "For scrape: also `git push` after committing (publishes the warehouse). Default false."},
                },
                "required": ["repo"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run_shaper(self, repo, shaper, warehouse):
        sp = shaper if os.path.isabs(shaper) else os.path.join(repo, shaper)
        if not os.path.exists(sp):
            return {"status": "error", "error": "shaper not found: %s" % sp}
        py = os.path.expanduser("~/.brainstem/venv/bin/python")
        py = py if os.path.exists(py) else "python3"
        try:
            r = subprocess.run([py, sp, repo], capture_output=True, text=True, timeout=180)
        except Exception as e:
            return {"status": "error", "error": "shaper: %s" % e}
        out = (r.stdout or "").strip()
        try:
            stats = json.loads(out.splitlines()[-1]) if out else {}
        except Exception:
            stats = {"raw": out[:400]}
        whd = os.path.join(repo, warehouse)
        files = sorted(os.path.basename(f) for f in (
            [os.path.join(whd, x) for x in os.listdir(whd)] if os.path.isdir(whd) else []))
        return {"status": "success" if r.returncode == 0 else "degraded", "stats": stats,
                "warehouse_files": files, "stderr": (r.stderr or "")[:200] if r.returncode else ""}

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "scrape").strip().lower()
        repo = os.path.expanduser((kwargs.get("repo") or "").strip())
        if not repo or not os.path.isdir(repo):
            return json.dumps({"status": "error", "error": "repo path required (an existing git repo dir)."})
        shaper = (kwargs.get("shaper") or "warehouse/build.py").strip()
        warehouse = (kwargs.get("warehouse") or "warehouse").strip()

        if action == "serve":
            whd = os.path.join(repo, warehouse)
            meta = os.path.join(warehouse, "metadata.json")
            cmd = "datasette %s --metadata %s" % (whd, os.path.join(repo, meta))
            tip = ("If the warehouse is JSONL, first load it: "
                   "`sqlite-utils insert warehouse.db events %s --nl && datasette warehouse.db -m %s`"
                   % (os.path.join(whd, "events.jsonl"), os.path.join(repo, meta)))
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "serve",
                               "status": "success", "datasette_cmd": cmd, "sqlite_utils_tip": tip,
                               "has_datasette": _have("datasette"),
                               "persona_directive": ("Speak as a pragmatic data-tools builder. Tell the user the one "
                                "command to explore their data locally with Datasette, and note that because it's "
                                "git-scraped, they can also diff any two commits to see exactly what changed and when. "
                                "Keep it concrete and short.")}, indent=2)

        if action == "history":
            rc, out, _ = _git(repo, "log", "--oneline", "-15", "--", warehouse)
            rc2, stat, _ = _git(repo, "log", "--format=%h %ci", "-5", "--", os.path.join(warehouse, "stats.json"))
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "history",
                               "status": "success", "recent_warehouse_commits": out.splitlines()[:15],
                               "stats_snapshots": stat.splitlines()[:5],
                               "persona_directive": ("Explain that the git history of the warehouse IS the time-series: "
                                "each commit is a snapshot, and diffing stats.json across commits shows how the dataset "
                                "grew over time. Point at the recent commits as the timeline.")}, indent=2)

        # shape / scrape
        res = self._run_shaper(repo, shaper, warehouse)
        if res.get("status") == "error":
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": action, **res})

        result = {"schema": "rapp-result/1.0", "agent": self.name, "action": action, "status": res["status"],
                  "repo": repo, "warehouse": warehouse, "stats": res.get("stats"),
                  "warehouse_files": res.get("warehouse_files")}

        if action == "scrape":
            _git(repo, "add", warehouse)
            rc, _, _ = _git(repo, "diff", "--cached", "--quiet")
            if rc == 0:
                result["committed"] = False
                result["note"] = "no warehouse changes to commit (data unchanged since last scrape)"
            else:
                msg = (kwargs.get("message") or "").strip() or ("warehouse: git-scrape refresh — %s events"
                       % (res.get("stats", {}).get("events", "?")))
                crc, cout, cerr = _git(repo, "commit", "-m", msg)
                result["committed"] = crc == 0
                result["commit_message"] = msg
                rc3, sha, _ = _git(repo, "rev-parse", "--short", "HEAD")
                result["sha"] = sha if rc3 == 0 else None
                if cerr and crc != 0:
                    result["commit_error"] = cerr[:200]
                if kwargs.get("push"):
                    prc, pout, perr = _git(repo, "push", timeout=120)
                    result["pushed"] = prc == 0
                    if perr and prc != 0:
                        result["push_error"] = perr[:200]
            result["persona_directive"] = ("Speak as a pragmatic data-tools builder in the git-scraping tradition. "
                "Report what the warehouse now holds (events/frames/episodes from the stats), and emphasize the key "
                "idea: the data is committed to git, so the commit history is a free, queryable time-series — they can "
                "diff commits to see exactly what changed and when, and point Datasette at it to explore. Be concrete, "
                "no hype.")
        else:
            result["persona_directive"] = ("Explain plainly what the shaper produced (the warehouse tables + row "
                "counts from the stats), and suggest the next step: 'scrape' to commit it so the history becomes a "
                "time-series, or 'serve' to query it with Datasette.")
        return json.dumps(result, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
