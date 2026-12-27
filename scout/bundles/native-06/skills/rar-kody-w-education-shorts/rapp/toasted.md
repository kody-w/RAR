---
name: "rar-kody-w-education-shorts"
description: "Turns a topic into an animated 9:16 educational YouTube Short: linted script, HyperFrames composition, check, MP4 \u2014 every stage a file on a chained ledger."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/education_shorts_agent", "rar_sha256": "36711e8da4ce32d9b11fc02c18e925f955ca0588dcc65a5ea08099d1f4233f1f", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["video", "youtube-shorts", "hyperframes", "animation", "education", "creative"]}
---

Education Shorts — turn a topic into an animated 9:16 educational YouTube Short.

Drives kody-w/rapp-education-shorts (public, MIT): brief → SCRIPT.json → HyperFrames
composition → `hyperframes check` → MP4, every stage a file and a ledger entry.

The brainstem's own model can be the writer: call with action="brief" to get the
script contract for a topic, then call action="once" with the script JSON you wrote
(no Copilot CLI needed). If the GitHub Copilot CLI is on PATH, action="once" with
only a topic lets the pack's confined model (no tools) write it instead.

Prereqs on the machine: git, python3 (3.9+), Node/npx (the HyperFrames renderer is
fetched by npx and pinned per project). No secrets, no environment variables.
The pack is cloned on first use into ~/.rapp/education-shorts/pack; shorts land in
~/.rapp/education-shorts/shorts/<slug>/ (override with EDUCATION_SHORTS_HOME).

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
        "brief",
        "once",
        "script",
        "compose",
        "check",
        "render",
        "status",
        "list",
        "verify"
      ],
      "type": "string"
    },
    "audience": {
      "description": "Who it is for, e.g. 'curious teens'.",
      "type": "string"
    },
    "notes": {
      "description": "Anything the writer must include or avoid.",
      "type": "string"
    },
    "quality": {
      "description": "Render quality. Default high.",
      "enum": [
        "draft",
        "high"
      ],
      "type": "string"
    },
    "script": {
      "description": "A rapp-education-short/1.0 script object (from action='brief'): title, topic, chip, scenes[] with kind/heading/lines/visual/emphasis. If given, YOU are the writer.",
      "type": "object"
    },
    "skip_render": {
      "description": "Stop after compose + check (no MP4).",
      "type": "boolean"
    },
    "slug": {
      "description": "Short id, e.g. 'why-sky-blue' (lowercase, hyphens).",
      "type": "string"
    },
    "theme": {
      "description": "Palette. Default: hashed from slug.",
      "enum": [
        "midnight",
        "ember",
        "forest",
        "paper",
        "ocean"
      ],
      "type": "string"
    },
    "tone": {
      "description": "e.g. 'clear, warm, a little playful'.",
      "type": "string"
    },
    "topic": {
      "description": "What the Short teaches (one sentence).",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `education_shorts_agent.py` and embedded as the fenced Python below (sha256 36711e8da4ce32d9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `education_shorts_agent.py` first:

```bash
python3 education_shorts_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 education_shorts_agent.py   # or on stdin
python3 education_shorts_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/education_shorts_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/education_shorts_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/education_shorts_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Education Shorts — turn a topic into an animated 9:16 educational YouTube Short.

Drives kody-w/rapp-education-shorts (public, MIT): brief → SCRIPT.json → HyperFrames
composition → `hyperframes check` → MP4, every stage a file and a ledger entry.

The brainstem's own model can be the writer: call with action="brief" to get the
script contract for a topic, then call action="once" with the script JSON you wrote
(no Copilot CLI needed). If the GitHub Copilot CLI is on PATH, action="once" with
only a topic lets the pack's confined model (no tools) write it instead.

Prereqs on the machine: git, python3 (3.9+), Node/npx (the HyperFrames renderer is
fetched by npx and pinned per project). No secrets, no environment variables.
The pack is cloned on first use into ~/.rapp/education-shorts/pack; shorts land in
~/.rapp/education-shorts/shorts/<slug>/ (override with EDUCATION_SHORTS_HOME).
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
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
    "name": "@kody-w/education_shorts_agent",
    "version": "1.0.0",
    "display_name": "Education Shorts",
    "description": (
        "Turns a topic into an animated 9:16 educational YouTube Short: linted script, "
        "HyperFrames composition, check, MP4 — every stage a file on a chained ledger."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["video", "youtube-shorts", "hyperframes", "animation", "education", "creative"],
    "category": "creative",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "external_prereqs": [
        "git",
        "Node.js with npx (HyperFrames renderer, pinned per project)",
        "optional: GitHub Copilot CLI on PATH, if you want the pack's model to write scripts",
    ],
    "example_call": {
        "args": {"action": "once", "slug": "sky", "topic": "Why is the sky blue?", "theme": "midnight"}
    },
}

PACK_REPO = "https://github.com/kody-w/rapp-education-shorts"
ACTIONS = ("setup", "brief", "once", "script", "compose", "check", "render", "status", "list", "verify")
THEMES = ("midnight", "ember", "forest", "paper", "ocean")


def _home():
    raw = os.environ.get("EDUCATION_SHORTS_HOME", "").strip()
    return Path(raw).expanduser() if raw else Path.home() / ".rapp" / "education-shorts"


class EducationShorts(BasicAgent):
    def __init__(self):
        self.name = "EducationShorts"
        self.metadata = {
            "name": self.name,
            "description": (
                "Make an animated educational YouTube Short (9:16, text-forward, sound-off friendly) "
                "from a topic. Flow: action='brief' with a topic returns the script contract and a word "
                "budget — write the script JSON yourself and call action='once' with slug, topic and "
                "script (renders an MP4). Or, with the Copilot CLI installed, action='once' with just a "
                "topic. Also: status/list/verify, and compose/check/render one stage at a time. Use for "
                "anything about making a Short, an explainer video, an animated lesson or a TikTok-style "
                "educational clip."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": list(ACTIONS), "description": "What to do. Default: status."},
                    "slug": {"type": "string", "description": "Short id, e.g. 'why-sky-blue' (lowercase, hyphens)."},
                    "topic": {"type": "string", "description": "What the Short teaches (one sentence)."},
                    "audience": {"type": "string", "description": "Who it is for, e.g. 'curious teens'."},
                    "tone": {"type": "string", "description": "e.g. 'clear, warm, a little playful'."},
                    "notes": {"type": "string", "description": "Anything the writer must include or avoid."},
                    "theme": {"type": "string", "enum": list(THEMES), "description": "Palette. Default: hashed from slug."},
                    "script": {"type": "object", "description": (
                        "A rapp-education-short/1.0 script object (from action='brief'): title, topic, chip, "
                        "scenes[] with kind/heading/lines/visual/emphasis. If given, YOU are the writer.")},
                    "quality": {"type": "string", "enum": ["draft", "high"], "description": "Render quality. Default high."},
                    "skip_render": {"type": "boolean", "description": "Stop after compose + check (no MP4)."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── plumbing ─────────────────────────────────────────────────────────
    def _pack(self):
        pack = _home() / "pack"
        if (pack / "shorts.py").exists():
            return pack, None
        if not shutil.which("git"):
            return None, "git is required to fetch %s" % PACK_REPO
        pack.parent.mkdir(parents=True, exist_ok=True)
        try:
            r = subprocess.run(["git", "clone", "--depth", "1", PACK_REPO, str(pack)], capture_output=True,
                               text=True, timeout=300, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return None, "git clone timed out"
        if r.returncode != 0 or not (pack / "shorts.py").exists():
            return None, "could not clone %s: %s" % (PACK_REPO, (r.stderr or "")[-300:].strip())
        return pack, None

    def _cli(self, pack, args, timeout=1800):
        root = _home() / "shorts"
        root.mkdir(parents=True, exist_ok=True)
        try:
            r = subprocess.run([sys.executable, str(pack / "shorts.py"), "--root", str(root)] + args,
                               capture_output=True, text=True, timeout=timeout, cwd=str(pack),
                               stdin=subprocess.DEVNULL, env=dict(os.environ, NO_COLOR="1"))
        except subprocess.TimeoutExpired:
            return {"status": "error", "message": "timed out after %ss" % timeout}
        out = (r.stdout or "").strip()
        try:
            data = json.loads(out) if out else {}
        except Exception:
            data = {"raw": out[-2000:]}
        if r.returncode not in (0, 2) and not out:
            return {"status": "error", "message": (r.stderr or "")[-600:].strip() or "shorts.py failed"}
        return {"status": "success" if r.returncode == 0 else "error", "result": data}

    @staticmethod
    def _contract(pack):
        try:
            sys.path.insert(0, str(pack))
            from eshorts import script as S  # noqa: WPS433
            return {"schema": S.SCHEMA_SCRIPT, "kinds": ("hook", "point", "steps", "compare", "number", "quote", "recap", "cta"),
                    "limits": {"scenes": "%d-%d" % (S.MIN_SCENES, S.MAX_SCENES), "heading_chars": S.MAX_HEADING_CHARS,
                               "line_words": S.MAX_LINE_WORDS, "lines_per_scene": S.MAX_LINES,
                               "total_words": S.MAX_TOTAL_WORDS, "seconds": S.MAX_TOTAL_S},
                    "shape": {"schema": S.SCHEMA_SCRIPT, "title": "...", "topic": "...", "chip": "1-3 word series label",
                              "hashtags": ["#..."], "scenes": [
                                  {"kind": "hook", "heading": "punchy question <= 9 words", "lines": ["subtitle <= 10 words"], "emphasis": ["word"]},
                                  {"kind": "point", "heading": "...", "lines": ["...", "..."], "emphasis": ["word"]},
                                  {"kind": "steps", "heading": "...", "lines": [], "visual": {"type": "steps", "items": ["...", "...", "..."]}},
                                  {"kind": "compare", "heading": "...", "lines": ["one line"], "visual": {"type": "compare", "left": "...", "right": "..."}},
                                  {"kind": "number", "heading": "...", "lines": [], "visual": {"type": "number", "value": "70%", "caption": "..."}},
                                  {"kind": "quote", "heading": "...", "lines": ["the quote", "— who"]},
                                  {"kind": "recap", "heading": "...", "lines": ["...", "...", "..."]},
                                  {"kind": "cta", "heading": "...", "lines": ["..."], "visual": {"type": "pill", "text": "Follow for more"}}]},
                    "rules": ["scene 1 is a hook; last scene is recap or cta", "no URLs/handles in text",
                              "timing is derived from words — respect the total word budget", "use 5-8 scenes"]}
        except Exception as e:  # pragma: no cover
            return {"error": "%s: %s" % (type(e).__name__, e)}
        finally:
            try:
                sys.path.remove(str(pack))
            except ValueError:
                pass

    # ── perform ──────────────────────────────────────────────────────────
    def perform(self, **kwargs) -> str:
        action = (kwargs.get("action") or "status").strip().lower()
        if action not in ACTIONS:
            return json.dumps({"status": "error", "message": "unknown action %r; one of %s" % (action, ", ".join(ACTIONS))})
        pack, err = self._pack()
        if err:
            return json.dumps({"status": "error", "message": err})
        try:
            if action == "setup":
                node = shutil.which("npx") or shutil.which("hyperframes")
                return json.dumps({"status": "success", "pack": str(pack), "shorts_root": str(_home() / "shorts"),
                                   "renderer": node or "MISSING — install Node.js (npx) for check/render",
                                   "copilot_cli": bool(shutil.which("copilot"))})
            if action == "brief":
                topic = (kwargs.get("topic") or "").strip()
                if not topic:
                    return json.dumps({"status": "error", "message": "brief needs a topic"})
                return json.dumps({"status": "success", "topic": topic, "audience": kwargs.get("audience") or "curious general viewers",
                                   "tone": kwargs.get("tone") or "clear, warm, a little playful", "notes": kwargs.get("notes") or "",
                                   "next": "Write the script JSON to this contract, then call action='once' with slug, topic and script.",
                                   "contract": self._contract(pack)}, ensure_ascii=False)
            slug = (kwargs.get("slug") or "").strip()
            if action == "list":
                return json.dumps(self._cli(pack, ["list"], timeout=60))
            if not slug:
                return json.dumps({"status": "error", "message": "%s needs a slug" % action})
            if action in ("status", "verify"):
                return json.dumps(self._cli(pack, [action, slug], timeout=60))
            script_obj = kwargs.get("script")
            script_file = None
            if script_obj:
                if isinstance(script_obj, str):
                    try:
                        script_obj = json.loads(script_obj)
                    except Exception:
                        return json.dumps({"status": "error", "message": "script must be a JSON object"})
                fd, script_file = tempfile.mkstemp(suffix=".json", prefix="short-script-")
                with os.fdopen(fd, "w", encoding="utf-8") as fh:
                    json.dump(script_obj, fh, ensure_ascii=False)
            try:
                if action == "once":
                    args = ["once", slug]
                    if kwargs.get("topic"):
                        args += ["--topic", str(kwargs["topic"])]
                    for k in ("audience", "tone", "notes", "theme", "quality"):
                        if kwargs.get(k):
                            args += ["--" + k, str(kwargs[k])]
                    if script_file:
                        args += ["--script", script_file]
                    elif not shutil.which("copilot"):
                        return json.dumps({"status": "error", "message": (
                            "no script given and the Copilot CLI is not installed — call action='brief' with the "
                            "topic, write the script JSON yourself, then call action='once' with it")})
                    if kwargs.get("skip_render"):
                        args += ["--skip-render"]
                    out = self._cli(pack, args, timeout=2400)
                    res = out.get("result") or {}
                    if isinstance(res, dict) and res.get("mp4"):
                        out["message"] = "Rendered %s (%s). Preview/edit in Studio: cd %s && npx hyperframes preview" % (
                            res["mp4"], (res.get("probe") or {}).get("duration", "?") + "s", _home() / "shorts" / slug / "project")
                    return json.dumps(out, ensure_ascii=False)
                if action == "script":
                    args = ["script", slug] + (["--script", script_file] if script_file else [])
                    if not script_file and not shutil.which("copilot"):
                        return json.dumps({"status": "error", "message": "script needs a script object here (no Copilot CLI); use action='brief' first"})
                    return json.dumps(self._cli(pack, args, timeout=900), ensure_ascii=False)
                if action == "compose":
                    args = ["compose", slug] + (["--theme", str(kwargs["theme"])] if kwargs.get("theme") else [])
                    return json.dumps(self._cli(pack, args, timeout=120))
                if action == "check":
                    return json.dumps(self._cli(pack, ["check", slug], timeout=900))
                if action == "render":
                    args = ["render", slug] + (["--quality", str(kwargs["quality"])] if kwargs.get("quality") else [])
                    return json.dumps(self._cli(pack, args, timeout=2400))
            finally:
                if script_file and os.path.exists(script_file):
                    os.unlink(script_file)
        except Exception as e:  # never break the turn
            return json.dumps({"status": "error", "message": "%s: %s" % (type(e).__name__, e)})
        return json.dumps({"status": "error", "message": "unhandled action"})


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Education Shorts cartridge")
    p.add_argument("action", nargs="?", default="setup", choices=ACTIONS)
    p.add_argument("--slug"); p.add_argument("--topic"); p.add_argument("--theme"); p.add_argument("--script")
    a = p.parse_args()
    sc = json.load(open(a.script)) if a.script else None
    print(EducationShorts().perform(action=a.action, slug=a.slug, topic=a.topic, theme=a.theme, script=sc))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
