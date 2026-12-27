---
name: "rar-kody-w-kody2day"
description: "Keep up with Kody: today's digest of what he shipped across his public GitHub, any past day, a multi-day catch-up, or a search by repo \u2014 Kody's own commits separated from the fleet of bots."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/kody2day_agent", "rar_sha256": "3c0814050b74a0b9f7fb44220ed66600430ab8779601f469be8c20ac86521a99", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["digest", "daily", "changelog", "github", "kody", "catch-up", "news"]}
---

Kody2day — "u need a daily Kody2day so i can keep up." (Howard)

Reads the public daily digest at https://kody-w.github.io/kody2day/ — one page
per day of what Kody shipped across his PUBLIC GitHub estate, Kody's own commits
separated from the fleet of bots — and hands it to your brainstem so you can ask
"what did Kody ship today?", "what happened in rapp-sentinel this week?", or
"catch me up on the last 3 days". Nothing here needs a token: it is a static
site built by kody-w/kody2day's daily cron. If you have that repo checked out,
action='build' regenerates a day locally and action='note' drops an editor's
note that the next build renders at the top of the page.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Default: today.",
      "enum": [
        "today",
        "day",
        "catchup",
        "repo",
        "days",
        "links",
        "impact",
        "build",
        "note"
      ],
      "type": "string"
    },
    "code_dir": {
      "description": "build/note: a local checkout of kody-w/kody2day (default ~/Documents/GitHub/kody2day).",
      "type": "string"
    },
    "date": {
      "description": "day/build/note: YYYY-MM-DD (UTC).",
      "type": "string"
    },
    "days": {
      "description": "catchup/repo: how many recent days (default 3, max 30).",
      "type": "integer"
    },
    "hours": {
      "description": "build: window length in hours (default 24).",
      "type": "integer"
    },
    "per_repo": {
      "description": "How many of Kody's commit subjects to return per repo (default 5).",
      "type": "integer"
    },
    "repo": {
      "description": "repo: repository name, e.g. 'rapp-sentinel'.",
      "type": "string"
    },
    "text": {
      "description": "note: the editor's note to save (markdown).",
      "type": "string"
    },
    "window": {
      "description": "impact: which window to expand (default last_7d).",
      "enum": [
        "last_7d",
        "last_30d",
        "all_time"
      ],
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `kody2day_agent.py` and embedded as the fenced Python below (sha256 3c0814050b74a0b9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `kody2day_agent.py` first:

```bash
python3 kody2day_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 kody2day_agent.py   # or on stdin
python3 kody2day_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/kody2day_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/kody2day_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/kody2day_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Kody2day — "u need a daily Kody2day so i can keep up." (Howard)

Reads the public daily digest at https://kody-w.github.io/kody2day/ — one page
per day of what Kody shipped across his PUBLIC GitHub estate, Kody's own commits
separated from the fleet of bots — and hands it to your brainstem so you can ask
"what did Kody ship today?", "what happened in rapp-sentinel this week?", or
"catch me up on the last 3 days". Nothing here needs a token: it is a static
site built by kody-w/kody2day's daily cron. If you have that repo checked out,
action='build' regenerates a day locally and action='note' drops an editor's
note that the next build renders at the top of the page.
"""

import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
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
    "name": "@kody-w/kody2day_agent",
    "version": "1.0.0",
    "display_name": "Kody2day",
    "description": (
        "Keep up with Kody: today's digest of what he shipped across his public GitHub, any past day, "
        "a multi-day catch-up, or a search by repo — Kody's own commits separated from the fleet of bots."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["digest", "daily", "changelog", "github", "kody", "catch-up", "news"],
    "category": "productivity",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "external_prereqs": ["network access to kody-w.github.io (static site, no token)",
                         "impact only: the owner's private ledger at ~/.rapp/kody2day-private (local, never published)"],
    "example_call": {"args": {"action": "today"}},
}

SITE = os.environ.get("KODY2DAY_SITE", "https://kody-w.github.io/kody2day").rstrip("/")
ACTIONS = ("today", "day", "catchup", "repo", "days", "links", "impact", "build", "note")
PRIVATE_HOME = Path(os.environ.get("KODY2DAY_HOME", "") or (Path.home() / ".rapp" / "kody2day-private")).expanduser()
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _get(path, timeout=30):
    url = "%s/%s" % (SITE, path.lstrip("/"))
    req = urllib.request.Request(url, headers={"User-Agent": "kody2day-agent/1.0", "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8")), None
    except urllib.error.HTTPError as e:
        return None, "%s -> HTTP %s" % (url, e.code)
    except Exception as e:
        return None, "%s -> %s: %s" % (url, type(e).__name__, e)


def _brief(d, per_repo=5, include_fleet=True):
    """A digest trimmed to what a reader (or a model) needs to narrate a day."""
    repos = []
    for t in d.get("repos", []):
        row = {"repo": t["repo"], "url": t["url"], "kody_commits": t["human_count"], "fleet_commits": t["fleet_count"],
               "shipped": [c["subject"] for c in t.get("human", [])[:per_repo]]}
        if t.get("new"):
            row["new_repo"] = True
        if t.get("description"):
            row["about"] = t["description"]
        if include_fleet and t["fleet_count"] and not t["human_count"]:
            row["fleet_sample"] = [c["subject"] for c in t.get("fleet", [])[:2]]
        repos.append(row)
    return {"date": d.get("date"), "totals": d.get("totals"), "note": d.get("note") or "",
            "page": d.get("page"), "repos": repos}


class Kody2day(BasicAgent):
    def __init__(self):
        self.name = "Kody2day"
        self.metadata = {
            "name": self.name,
            "description": (
                "What did Kody ship? action='today' returns the latest daily digest of Kody's public GitHub "
                "(repos touched, his own commits with subject lines, the fleet's automated commit counts, new "
                "repos, an editor's note when there is one). action='day' with date=YYYY-MM-DD for a past day; "
                "action='catchup' with days=N for the last N days in one answer; action='repo' with repo=<name> "
                "for everything that landed in one repo over the last N days; action='days' lists every "
                "published day; action='links' gives the site, latest.json and RSS. Use for 'what's Kody up "
                "to', 'catch me up', 'what changed in <repo>', 'kody2day', or anything about following Kody's work. "
                "Summarize the 'shipped' lines in your own words for the reader; link the page."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": list(ACTIONS), "description": "Default: today."},
                    "window": {"type": "string", "enum": ["last_7d", "last_30d", "all_time"], "description": "impact: which window to expand (default last_7d)."},
                    "date": {"type": "string", "description": "day/build/note: YYYY-MM-DD (UTC)."},
                    "days": {"type": "integer", "description": "catchup/repo: how many recent days (default 3, max 30)."},
                    "repo": {"type": "string", "description": "repo: repository name, e.g. 'rapp-sentinel'."},
                    "per_repo": {"type": "integer", "description": "How many of Kody's commit subjects to return per repo (default 5)."},
                    "text": {"type": "string", "description": "note: the editor's note to save (markdown)."},
                    "code_dir": {"type": "string", "description": "build/note: a local checkout of kody-w/kody2day (default ~/Documents/GitHub/kody2day)."},
                    "hours": {"type": "integer", "description": "build: window length in hours (default 24)."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── read the public site ─────────────────────────────────────────────
    def _today(self, per_repo):
        d, err = _get("latest.json")
        if err:
            return {"status": "error", "message": err}
        return {"status": "success", "digest": _brief(d, per_repo)}

    def _day(self, date, per_repo):
        if not date or not DATE_RE.match(date):
            return {"status": "error", "message": "date must be YYYY-MM-DD"}
        d, err = _get("daily/%s.json" % date)
        if err:
            return {"status": "error", "message": "no digest for %s (%s) — action='days' lists what exists" % (date, err)}
        return {"status": "success", "digest": _brief(d, per_repo)}

    def _archive(self):
        arc, err = _get("archive.json")
        if err:
            return None, err
        return [a for a in arc if isinstance(a, dict) and DATE_RE.match(str(a.get("date", "")))], None

    def _catchup(self, days, per_repo):
        arc, err = self._archive()
        if err:
            return {"status": "error", "message": err}
        out = []
        for a in arc[:days]:
            d, e = _get("daily/%s.json" % a["date"])
            if d:
                out.append(_brief(d, per_repo))
        return {"status": "success", "days": len(out), "digests": out,
                "totals": {"kody_commits": sum((x["totals"] or {}).get("human_commits", 0) for x in out),
                           "fleet_commits": sum((x["totals"] or {}).get("fleet_commits", 0) for x in out),
                           "repos": sorted({r["repo"] for x in out for r in x["repos"]})}}

    def _repo(self, repo, days, per_repo):
        if not repo:
            return {"status": "error", "message": "repo is required, e.g. repo='rapp-sentinel'"}
        arc, err = self._archive()
        if err:
            return {"status": "error", "message": err}
        want = repo.lower().split("/")[-1]
        hits = []
        for a in arc[:days]:
            d, e = _get("daily/%s.json" % a["date"])
            for t in (d or {}).get("repos", []):
                if t["repo"].lower() == want:
                    hits.append({"date": d["date"], "kody_commits": t["human_count"], "fleet_commits": t["fleet_count"],
                                 "shipped": [{"sha": c["sha"], "subject": c["subject"], "url": c["url"]}
                                             for c in t.get("human", [])[:per_repo]],
                                 "page": d.get("page")})
        return {"status": "success", "repo": repo, "days_searched": min(days, len(arc)), "hits": hits}

    def _days(self):
        arc, err = self._archive()
        if err:
            return {"status": "error", "message": err}
        return {"status": "success", "count": len(arc), "days": arc}

    @staticmethod
    def _links():
        return {"status": "success", "site": SITE + "/", "latest_json": SITE + "/latest.json",
                "rss": SITE + "/feed.xml", "source": "https://github.com/kody-w/kody2day",
                "share_line": "Kody2day — a daily digest of what Kody shipped, so you can keep up: %s/" % SITE}

    @staticmethod
    def _impact(window, per_repo):
        p = PRIVATE_HOME / "docs" / "impact.json"
        if not p.exists():
            return {"status": "error", "message": "no private ledger at %s — run KODY2DAY_PRIVATE=1 python3 kody2day.py build "
                                                  "(or the com.rapp.kody2day-private launchd job) on the owner's machine" % p}
        try:
            imp = json.loads(p.read_text())
        except Exception as e:
            return {"status": "error", "message": "ledger unreadable: %s" % e}
        w = imp.get(window) or {}
        return {"status": "success", "private": True, "local_only": str(p), "as_of": imp.get("as_of"),
                "generated": imp.get("generated"), "days_on_record": imp.get("days_on_record"),
                "streak_days": imp.get("streak_days"),
                "windows": {k: {kk: vv for kk, vv in (imp.get(k) or {}).items() if kk != "per_repo"}
                            for k in ("last_7d", "last_30d", "all_time")},
                "window": window, "per_repo": (w.get("per_repo") or [])[:max(per_repo, 10)],
                "series": (imp.get("series") or [])[-14:], "page": "file://%s" % (PRIVATE_HOME / "docs" / "impact.html")}

    # ── maintainer side (needs a local checkout) ─────────────────────────
    @staticmethod
    def _checkout(params):
        raw = (params.get("code_dir") or "").strip()
        code = Path(raw).expanduser() if raw else Path.home() / "Documents" / "GitHub" / "kody2day"
        if not (code / "kody2day.py").exists():
            return None, "%s is not a kody2day checkout (git clone https://github.com/kody-w/kody2day)" % code
        return code, None

    def _build(self, params):
        code, err = self._checkout(params)
        if err:
            return {"status": "error", "message": err}
        argv = [sys.executable, "kody2day.py", "build"]
        if params.get("date"):
            if not DATE_RE.match(str(params["date"])):
                return {"status": "error", "message": "date must be YYYY-MM-DD"}
            argv += ["--date", str(params["date"])]
        if params.get("hours"):
            argv += ["--hours", str(int(params["hours"]))]
        try:
            r = subprocess.run(argv, capture_output=True, text=True, timeout=600, cwd=str(code), stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return {"status": "error", "message": "build timed out"}
        if r.returncode != 0:
            return {"status": "error", "message": (r.stderr or r.stdout)[-800:]}
        try:
            summary = json.loads(r.stdout)
        except Exception:
            summary = {"raw": r.stdout[-800:]}
        return {"status": "success", "built": summary, "docs": str(code / "docs"),
                "next": "commit + push docs/ (or let the daily cron publish); the site updates via Pages"}

    def _note(self, params):
        code, err = self._checkout(params)
        if err:
            return {"status": "error", "message": err}
        date = str(params.get("date") or "")
        text = (params.get("text") or "").strip()
        if not DATE_RE.match(date) or not text:
            return {"status": "error", "message": "note needs date=YYYY-MM-DD and text"}
        p = code / "docs" / "notes" / ("%s.md" % date)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text + "\n")
        return {"status": "success", "path": str(p), "next": "action='build' with the same date renders it at the top of the page"}

    # ── entry ────────────────────────────────────────────────────────────
    def perform(self, **kwargs):
        params = dict(kwargs)
        action = (params.get("action") or "today").strip().lower()
        try:
            per_repo = max(1, min(25, int(params.get("per_repo") or 5)))
        except (TypeError, ValueError):
            per_repo = 5
        try:
            days = max(1, min(30, int(params.get("days") or 3)))
        except (TypeError, ValueError):
            days = 3
        try:
            if action == "today":
                out = self._today(per_repo)
            elif action == "day":
                out = self._day(str(params.get("date") or ""), per_repo)
            elif action == "catchup":
                out = self._catchup(days, per_repo)
            elif action == "repo":
                out = self._repo(str(params.get("repo") or ""), max(days, 7) if not params.get("days") else days, per_repo)
            elif action == "days":
                out = self._days()
            elif action == "links":
                out = self._links()
            elif action == "impact":
                out = self._impact(str(params.get("window") or "last_7d"), per_repo)
            elif action == "build":
                out = self._build(params)
            elif action == "note":
                out = self._note(params)
            else:
                out = {"status": "error", "message": "unknown action %r; one of %s" % (action, list(ACTIONS))}
        except Exception as e:
            out = {"status": "error", "message": "%s: %s" % (type(e).__name__, e)}
        return json.dumps(out, indent=2, default=str)


if __name__ == "__main__":
    a = Kody2day()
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
