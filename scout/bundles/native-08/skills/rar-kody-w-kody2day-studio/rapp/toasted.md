---
name: "rar-kody-w-kody2day-studio"
description: "Make the daily Kody2day episode: the day's digest \u2192 Claude writes the RAPP lesson, Copilot refutes it, the education-shorts pack renders a narrated 16:9 explainer plus byte-sized Shorts \u2192 queue with YouTube metadata."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/kody2day_studio_agent", "rar_sha256": "d20355f26593583aedbfb7d091a6d6a36b9e1798294baec17cfdc05cfa90b1bb", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["video", "youtube", "shorts", "education", "kody2day", "hyperframes", "creative", "autonomous"]}
---

Kody2day Studio — make the daily Kody2day episode (long-form + byte-sized Shorts) from the brainstem.

Drives kody-w/kody2day's studio (studio/kody2day_studio.py): the day's public digest →
Claude Code writes the lesson scripts (rapp-education-shorts contracts, pack lints gate them)
→ GitHub Copilot REFUTES (facts must trace to the digest; up to two revision rounds) →
rapp-education-shorts renders a 16:9 narrated explainer + N 9:16 Shorts → every MP4 is
probed → the episode lands in ~/.rapp/kody2day-studio/queue/<date>/ with YOUTUBE.json,
and one rapp/1 frame goes on the live sentinel's `kody2day` chain.

An episode takes 20-40 minutes, so action='run' starts it DETACHED and returns at once;
poll with action='status' / 'log' / 'episode'. The code is cloned on first use into
~/.rapp/kody2day-studio/code (or point code_dir at a checkout). Prereqs on the machine:
git, python3, the claude CLI (signed in), the copilot CLI (signed in), Node/npx for the
HyperFrames renderer, ffprobe; VibeVoice optional (tts='none' renders silent).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Default: status.",
      "enum": [
        "run",
        "status",
        "episode",
        "log",
        "queue",
        "episodes",
        "curriculum",
        "setup"
      ],
      "type": "string"
    },
    "code_dir": {
      "description": "A kody2day checkout to use (default ~/.rapp/kody2day-studio/code, cloned on first use).",
      "type": "string"
    },
    "date": {
      "description": "Digest day YYYY-MM-DD (UTC). Default: yesterday for run; latest otherwise.",
      "type": "string"
    },
    "lines": {
      "description": "log: how many tail lines (default 40).",
      "type": "integer"
    },
    "quality": {
      "description": "run: render quality (default high).",
      "enum": [
        "draft",
        "high"
      ],
      "type": "string"
    },
    "shorts": {
      "description": "run: how many byte-sized Shorts (default 3).",
      "type": "integer"
    },
    "skip_render": {
      "description": "run: stop after the scripts pass refute (no MP4).",
      "type": "boolean"
    },
    "tts": {
      "description": "run: narration engine (default vibevoice).",
      "enum": [
        "vibevoice",
        "none"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `kody2day_studio_agent.py` and embedded as the fenced Python below (sha256 d20355f26593583a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `kody2day_studio_agent.py` first:

```bash
python3 kody2day_studio_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 kody2day_studio_agent.py   # or on stdin
python3 kody2day_studio_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/kody2day_studio_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/kody2day_studio_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/kody2day_studio_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Kody2day Studio — make the daily Kody2day episode (long-form + byte-sized Shorts) from the brainstem.

Drives kody-w/kody2day's studio (studio/kody2day_studio.py): the day's public digest →
Claude Code writes the lesson scripts (rapp-education-shorts contracts, pack lints gate them)
→ GitHub Copilot REFUTES (facts must trace to the digest; up to two revision rounds) →
rapp-education-shorts renders a 16:9 narrated explainer + N 9:16 Shorts → every MP4 is
probed → the episode lands in ~/.rapp/kody2day-studio/queue/<date>/ with YOUTUBE.json,
and one rapp/1 frame goes on the live sentinel's `kody2day` chain.

An episode takes 20-40 minutes, so action='run' starts it DETACHED and returns at once;
poll with action='status' / 'log' / 'episode'. The code is cloned on first use into
~/.rapp/kody2day-studio/code (or point code_dir at a checkout). Prereqs on the machine:
git, python3, the claude CLI (signed in), the copilot CLI (signed in), Node/npx for the
HyperFrames renderer, ffprobe; VibeVoice optional (tts='none' renders silent).
"""

import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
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
    "name": "@kody-w/kody2day_studio_agent",
    "version": "1.0.0",
    "display_name": "Kody2day Studio",
    "description": (
        "Make the daily Kody2day episode: the day's digest → Claude writes the RAPP lesson, Copilot refutes it, "
        "the education-shorts pack renders a narrated 16:9 explainer plus byte-sized Shorts → queue with YouTube metadata."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["video", "youtube", "shorts", "education", "kody2day", "hyperframes", "creative", "autonomous"],
    "category": "creative",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "external_prereqs": [
        "git", "claude CLI (signed in) — the writer", "GitHub Copilot CLI (signed in) — the refute reviewer",
        "Node.js with npx (HyperFrames renderer)", "ffprobe",
        "optional: VibeVoice venv for narration (else tts='none')",
    ],
    "example_call": {"args": {"action": "run", "date": "2026-08-18"}},
}

CODE_REPO = "https://github.com/kody-w/kody2day"
STUDIO = Path(os.environ.get("KODY2DAY_STUDIO", "") or (Path.home() / ".rapp" / "kody2day-studio")).expanduser()
ACTIONS = ("run", "status", "episode", "log", "queue", "episodes", "curriculum", "setup")
# A brainstem or launchd process rarely has these on PATH; the studio needs claude + copilot + npx.
EXTRA_BIN = [str(Path.home() / ".local" / "bin"), "/opt/homebrew/bin", "/usr/local/bin",
             str(Path.home() / "Library" / "Application Support" / "Code" / "User" / "globalStorage" / "github.copilot-chat" / "copilotCli"),
             str(Path.home() / ".copilot" / "bin"), str(Path.home() / ".npm-global" / "bin")]


def _path():
    return os.pathsep.join([d for d in EXTRA_BIN if Path(d).is_dir()] + [os.environ.get("PATH", "")])


def _which(tool):
    return shutil.which(tool, path=_path())
DATE_FMT = "%Y-%m-%d"


class Kody2dayStudio(BasicAgent):
    def __init__(self):
        self.name = "Kody2dayStudio"
        self.metadata = {
            "name": self.name,
            "description": (
                "Produce or inspect Kody2day episodes — the daily educational YouTube show about RAPP built from what "
                "Kody shipped. action='run' (date=YYYY-MM-DD, default yesterday) starts an episode in the background: "
                "digest → Claude writes → Copilot refutes → render long-form + Shorts → queue; returns immediately with "
                "the log path. action='status' says whether a run is in progress and shows the last ledger entry; "
                "action='episode' (date) returns that episode's result (concept, refute verdict, MP4 durations, queue "
                "path, YouTube title/description); action='log' tails a run's log; action='queue' lists rendered "
                "episodes ready to upload; action='episodes' lists the ledger; action='curriculum' shows the concept "
                "syllabus. Use for 'make today's Kody2day', 'is the episode done', 'what's in the upload queue', "
                "'render the shorts for <date>'."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": list(ACTIONS), "description": "Default: status."},
                    "date": {"type": "string", "description": "Digest day YYYY-MM-DD (UTC). Default: yesterday for run; latest otherwise."},
                    "shorts": {"type": "integer", "description": "run: how many byte-sized Shorts (default 3)."},
                    "tts": {"type": "string", "enum": ["vibevoice", "none"], "description": "run: narration engine (default vibevoice)."},
                    "quality": {"type": "string", "enum": ["draft", "high"], "description": "run: render quality (default high)."},
                    "skip_render": {"type": "boolean", "description": "run: stop after the scripts pass refute (no MP4)."},
                    "code_dir": {"type": "string", "description": "A kody2day checkout to use (default ~/.rapp/kody2day-studio/code, cloned on first use)."},
                    "lines": {"type": "integer", "description": "log: how many tail lines (default 40)."},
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
            return (code, None) if (code / "studio" / "kody2day_studio.py").exists() else (None, "%s has no studio/kody2day_studio.py" % code)
        code = STUDIO / "code"
        if (code / "studio" / "kody2day_studio.py").exists():
            subprocess.run(["git", "-C", str(code), "pull", "-q", "--ff-only"], capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
            return code, None
        if not shutil.which("git"):
            return None, "git is required to fetch %s" % CODE_REPO
        code.parent.mkdir(parents=True, exist_ok=True)
        r = subprocess.run(["git", "clone", "--depth", "1", CODE_REPO, str(code)], capture_output=True, text=True, timeout=300,
                           stdin=subprocess.DEVNULL)
        if r.returncode != 0 or not (code / "studio" / "kody2day_studio.py").exists():
            return None, "could not clone %s: %s" % (CODE_REPO, (r.stderr or "")[-300:])
        return code, None

    @staticmethod
    def _valid_date(s):
        try:
            datetime.strptime(s, DATE_FMT)
            return True
        except Exception:
            return False

    @staticmethod
    def _read(p):
        try:
            return json.loads(Path(p).read_text())
        except Exception:
            return None

    @staticmethod
    def _running():
        """Detached runs leave a pidfile per date; a live pid means in progress."""
        live = {}
        for pf in (STUDIO / "runs").glob("*.pid"):
            try:
                pid = int(pf.read_text().strip())
                os.kill(pid, 0)
                # a detached child of a long-lived server can linger as a zombie; that is finished, not running
                st = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True, timeout=5).stdout.strip()
                if not st or st.startswith("Z"):
                    continue
                live[pf.stem] = pid
            except Exception:
                continue
        return live

    def _ledger(self):
        led = STUDIO / "ledger.jsonl"
        if not led.exists():
            return []
        rows = []
        for line in led.read_text().splitlines():
            try:
                rows.append(json.loads(line))
            except Exception:
                pass
        return rows

    # ── actions ──────────────────────────────────────────────────────────
    def _run(self, params):
        code, err = self._code(params)
        if err:
            return {"status": "error", "message": err}
        date = str(params.get("date") or (datetime.now(timezone.utc) - timedelta(days=1)).strftime(DATE_FMT))
        if not self._valid_date(date):
            return {"status": "error", "message": "date must be YYYY-MM-DD"}
        live = self._running()
        if date in live:
            return {"status": "success", "already_running": True, "date": date, "pid": live[date],
                    "log": str(STUDIO / "runs" / ("%s.log" % date)), "next": "action='status' or action='log'"}
        for tool in ("claude", "copilot"):
            if not _which(tool):
                return {"status": "error", "message": "%s CLI not on PATH — the studio needs both claude (writer) and copilot (refuter)" % tool}
        runs = STUDIO / "runs"
        runs.mkdir(parents=True, exist_ok=True)
        argv = [sys.executable, str(code / "studio" / "kody2day_studio.py"), "run", "--date", date,
                "--shorts", str(int(params.get("shorts") or 3)), "--tts", str(params.get("tts") or "vibevoice"),
                "--quality", str(params.get("quality") or "high")]
        if params.get("skip_render"):
            argv.append("--skip-render")
        log = runs / ("%s.log" % date)
        env = dict(os.environ, NO_COLOR="1", PATH=_path())
        env.pop("CLAUDECODE", None)
        with open(log, "ab") as fh:
            fh.write(("\n=== %s run started %s ===\n" % (date, datetime.now(timezone.utc).isoformat(timespec="seconds"))).encode())
            p = subprocess.Popen(argv, stdout=fh, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, cwd=str(code),
                                 env=env, start_new_session=True)
        (runs / ("%s.pid" % date)).write_text(str(p.pid))
        return {"status": "success", "started": True, "date": date, "pid": p.pid, "log": str(log),
                "episode_dir": str(STUDIO / "episodes" / date),
                "expect": "20-40 minutes (write ~3 min, refute ~2 min per round, long-form narration + render, then Shorts)",
                "next": "action='status' to poll; action='episode' with date once done; files land in action='queue'"}

    def _status(self):
        rows = self._ledger()
        live = self._running()
        eps = sorted((STUDIO / "episodes").glob("*/"), reverse=True) if (STUDIO / "episodes").exists() else []
        latest_dir = str(eps[0]) if eps else None
        return {"status": "success", "running": live, "episodes_on_ledger": len(rows), "last": rows[-1] if rows else None,
                "latest_episode_dir": latest_dir, "studio": str(STUDIO),
                "queue": sorted(p.name for p in (STUDIO / "queue").glob("*/")) if (STUDIO / "queue").exists() else []}

    def _episode(self, date):
        eps = sorted((STUDIO / "episodes").glob("*/"), reverse=True) if (STUDIO / "episodes").exists() else []
        if not date:
            if not eps:
                return {"status": "error", "message": "no episodes yet — action='run'"}
            date = eps[0].name
        ep = STUDIO / "episodes" / date
        if not ep.exists():
            return {"status": "error", "message": "no episode dir for %s" % date}
        e = self._read(ep / "episode.json")
        draft = self._read(ep / "draft.json") or {}
        refute = self._read(ep / "refute.json") or {}
        yt = self._read(STUDIO / "queue" / date / "YOUTUBE.json") or draft.get("youtube") or {}
        return {"status": "success", "date": date, "running": date in self._running(),
                "episode": e or "in progress / not finished (see action='log')",
                "concept": (e or {}).get("concept") or draft.get("concept"),
                "long_title": (draft.get("long") or {}).get("title"),
                "shorts": [s.get("title") for s in draft.get("shorts", [])],
                "refute": {"verdict": refute.get("verdict"), "issues": (refute.get("issues") or [])[:6]},
                "youtube": {k: yt.get(k) for k in ("title", "description", "tags", "chapters", "files") if k in yt},
                "dir": str(ep)}

    def _log(self, date, lines):
        if not date:
            live = self._running()
            date = sorted(live)[-1] if live else None
            if not date:
                logs = sorted((STUDIO / "runs").glob("*.log")) if (STUDIO / "runs").exists() else []
                date = logs[-1].stem if logs else None
        if not date:
            return {"status": "error", "message": "no runs yet"}
        cand = [STUDIO / "runs" / ("%s.log" % date), STUDIO / "episodes" / date / "studio.log"]
        for p in cand:
            if p.exists():
                tail = p.read_text().splitlines()[-max(5, lines):]
                return {"status": "success", "date": date, "running": date in self._running(), "log": str(p), "tail": tail}
        return {"status": "error", "message": "no log for %s" % date}

    def _queue(self):
        q = STUDIO / "queue"
        out = []
        for d in sorted(q.glob("*/"), reverse=True) if q.exists() else []:
            yt = self._read(d / "YOUTUBE.json") or {}
            files = sorted(str(f) for f in d.glob("*.mp4"))
            out.append({"date": d.name, "title": yt.get("title"), "files": files, "shorts_titles": yt.get("shorts_titles"),
                        "youtube_json": str(d / "YOUTUBE.json")})
        return {"status": "success", "count": len(out), "queue": out,
                "note": "uploading to YouTube is the human step — each folder has the MP4s and YOUTUBE.json (title, description, tags, chapters)"}

    def _curriculum(self, params):
        code, err = self._code(params)
        if err:
            return {"status": "error", "message": err}
        try:
            sys.path.insert(0, str(code / "studio"))
            import importlib
            m = importlib.import_module("kody2day_studio")
            taught = {r.get("concept") for r in self._ledger() if r.get("ok")}
            return {"status": "success", "curriculum": [{"id": k, "concept": v, "taught": k in taught} for k, v in m.CURRICULUM]}
        except Exception as e:
            return {"status": "error", "message": "could not read curriculum: %s" % e}

    def _setup(self, params):
        code, err = self._code(params)
        if err:
            return {"status": "error", "message": err}
        head = subprocess.run(["git", "-C", str(code), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        tools = {t: bool(_which(t)) for t in ("claude", "copilot", "npx", "hyperframes", "ffprobe", "git")}
        return {"status": "success", "code_dir": str(code), "code_head": (head.stdout or "").strip(), "studio": str(STUDIO), "tools": tools,
                "vibevoice": (Path.home() / ".rapp-mirror" / "venv").exists() or (Path.home() / "VibeVoice").exists(),
                "next": "action='run' (date=YYYY-MM-DD) — then action='status'"}

    # ── entry ────────────────────────────────────────────────────────────
    def perform(self, **kwargs):
        params = dict(kwargs)
        action = (params.get("action") or "status").strip().lower()
        date = str(params.get("date") or "").strip()
        if date and not self._valid_date(date):
            return json.dumps({"status": "error", "message": "date must be YYYY-MM-DD"})
        try:
            if action == "run":
                out = self._run(params)
            elif action == "status":
                out = self._status()
            elif action == "episode":
                out = self._episode(date)
            elif action == "log":
                out = self._log(date, int(params.get("lines") or 40))
            elif action == "queue":
                out = self._queue()
            elif action == "episodes":
                out = {"status": "success", "episodes": self._ledger()[-30:]}
            elif action == "curriculum":
                out = self._curriculum(params)
            elif action == "setup":
                out = self._setup(params)
            else:
                out = {"status": "error", "message": "unknown action %r; one of %s" % (action, list(ACTIONS))}
        except Exception as e:
            out = {"status": "error", "message": "%s: %s" % (type(e).__name__, e)}
        return json.dumps(out, indent=2, default=str)


if __name__ == "__main__":
    a = Kody2dayStudio()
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
