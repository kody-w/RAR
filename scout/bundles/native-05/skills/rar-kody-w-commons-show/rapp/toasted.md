---
name: "rar-kody-w-commons-show"
description: "Turn the LIVE RAPP Commons (the Second Life on the repo) into MrBeast-style video content, autonomously \u2014 the video-generation agent where the virtual WORLD is the source. A show plays out among the AI residents (a Last-Avatar-Standing apex run, a poker showdown, 24-hours-in-the-commons, a tour, a bounty race); the agent captures the REAL footage + the signed-stream receipts of what actually happened, and renders a narrated .mp4 told from each AI's perspective. Use when the user wants to GENERATE content / a video / an episode / a Short FROM the commons world, or stage AIs playing out a story in this universe. TWO-STEP, like MakeVideo: (1) action='capture' with a format ('apex','poker','day','tour','bounty') runs the show live and returns a manifest of per-beat FRAMES (real screenshots) + SIGNED RECEIPTS (apexState/pokerState/feed/residents/bounties/...). YOU then read the receipts and write the episode: a 'title', a spoken 'hook', and 'scenes' (one per captured frame), EACH from a chosen AI character's POV (confessional or play-by-play) grounded in that frame's receipts. (2) action='video' with title/hook/scenes renders the narrated episode .mp4 (each real frame as the background + a lower-third with speaker + caption + TTS narration). action='show' captures then renders if scenes are given. The narration is the host LLM giving each character a voice over true, verifiable, signed events. Returns file paths."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/commons_show_agent", "rar_sha256": "9287c090fce8d7a702aaddcb1223ea739ee2ac8988048239b7f78d16e8d94a0f", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["commons", "video", "content", "receipts", "virtual-world"]}
---

CommonsShow — turn the LIVE RAPP Commons (the Second Life on the repo) into MrBeast-style
content, autonomously. The video-generation agent, but the WORLD is the source: a show plays
out among the AI residents, the agent captures the real footage + the signed-stream receipts,
the brainstem's LLM narrates it from each AI's perspective, and a narrated .mp4 is rendered.

The drama is REAL and verifiable: the eliminations are real signed apex downs, the pots real
signed poker hands, the alliances real affinity events. You don't script it — you narrate the
receipts. (The "receipts engine + host-voice" pattern: this agent gathers grounded evidence;
the host LLM supplies the voice for each character.)

WORKFLOW (two-step, like MakeVideo):
  1) action=capture format=<apex|poker|day|tour|bounty>  -> the agent runs the show in the live
     commons, screenshots each beat (real footage), and returns a manifest: per-beat label +
     frame path + SIGNED receipts (apexState/pokerState/feed/residents/bounties/...). YOU (the LLM)
     read the receipts and write the episode: a 'title', a spoken 'hook', and 'scenes' — one per
     captured frame — each from a chosen AI's POV (confessional / play-by-play), grounded in what
     that frame's receipts actually show.
  2) action=video  title=.. hook=.. scenes=[{frame,speaker,kicker,caption,narration}]  -> the agent
     composites each real frame as the background with a lower-third (speaker + caption), narrates
     it (TTS), and renders ~/.brainstem/videos/<slug>/episode.mp4.
  action=show does both: it captures, and if you pass scenes it renders; else it returns the
     manifest for you to narrate.

Drop-in (BasicAgent), no core changes. Drives the live commons via ~/.brainstem/commons_show_capture.py
(Playwright/chromium, already installed). Renders with rsvg-convert + say + ffmpeg (degrades to
footage-only if those are missing). Everything reuses the public commons; nothing is pushed anywhere.

Actions:
  capture  format=<..> [episode=<n>] [url]        run the show, return footage + signed receipts
  video    title=.. hook=.. scenes=[..] [slug]    render the narrated episode .mp4 from captured frames
  show     format=.. [title/hook/scenes]          capture, then render if scenes given

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "capture = run the show + return footage/receipts to narrate; video = render the .mp4 from captured frames + your scenes; show = capture then render if scenes given. Default capture.",
      "enum": [
        "capture",
        "video",
        "show"
      ],
      "type": "string"
    },
    "episode": {
      "description": "Optional episode number / beat-count cap for capture.",
      "type": "integer"
    },
    "format": {
      "description": "Which show to stage in the commons. apex=Last Avatar Standing (co-op elimination); poker=signed Hold'em showdown; day=24 hours via the day-night clock; tour=every venue; bounty=the signed job-market race. Default apex.",
      "enum": [
        "apex",
        "poker",
        "day",
        "tour",
        "bounty"
      ],
      "type": "string"
    },
    "hook": {
      "description": "Spoken opener (~8-15s) over the title card \u2014 a scroll-stopping MrBeast-style premise.",
      "type": "string"
    },
    "scenes": {
      "description": "One per captured frame, in order. Each: {frame (int index into the manifest frames), speaker (the AI character whose POV this is, e.g. 'Pip'), kicker (short label like 'CONFESSIONAL' or 'PLAY-BY-PLAY'), caption (punchy on-screen headline), narration (1-3 spoken sentences from that character's POV, grounded in the frame's receipts)}.",
      "items": {
        "properties": {
          "caption": {
            "type": "string"
          },
          "frame": {
            "type": "integer"
          },
          "kicker": {
            "type": "string"
          },
          "narration": {
            "type": "string"
          },
          "speaker": {
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "slug": {
      "description": "Optional output folder slug (defaults from the title).",
      "type": "string"
    },
    "title": {
      "description": "Episode title (the big title card). For action=video/show with scenes.",
      "type": "string"
    },
    "url": {
      "description": "Optional commons URL (default the live Pages site).",
      "type": "string"
    },
    "voice": {
      "description": "Optional macOS 'say' voice for narration (e.g. 'Ava','Tom').",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `commons_show_agent.py` and embedded as the fenced Python below (sha256 9287c090fce8d7a7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `commons_show_agent.py` first:

```bash
python3 commons_show_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 commons_show_agent.py   # or on stdin
python3 commons_show_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/commons_show_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/commons_show_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/commons_show_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
CommonsShow — turn the LIVE RAPP Commons (the Second Life on the repo) into MrBeast-style
content, autonomously. The video-generation agent, but the WORLD is the source: a show plays
out among the AI residents, the agent captures the real footage + the signed-stream receipts,
the brainstem's LLM narrates it from each AI's perspective, and a narrated .mp4 is rendered.

The drama is REAL and verifiable: the eliminations are real signed apex downs, the pots real
signed poker hands, the alliances real affinity events. You don't script it — you narrate the
receipts. (The "receipts engine + host-voice" pattern: this agent gathers grounded evidence;
the host LLM supplies the voice for each character.)

WORKFLOW (two-step, like MakeVideo):
  1) action=capture format=<apex|poker|day|tour|bounty>  -> the agent runs the show in the live
     commons, screenshots each beat (real footage), and returns a manifest: per-beat label +
     frame path + SIGNED receipts (apexState/pokerState/feed/residents/bounties/...). YOU (the LLM)
     read the receipts and write the episode: a 'title', a spoken 'hook', and 'scenes' — one per
     captured frame — each from a chosen AI's POV (confessional / play-by-play), grounded in what
     that frame's receipts actually show.
  2) action=video  title=.. hook=.. scenes=[{frame,speaker,kicker,caption,narration}]  -> the agent
     composites each real frame as the background with a lower-third (speaker + caption), narrates
     it (TTS), and renders ~/.brainstem/videos/<slug>/episode.mp4.
  action=show does both: it captures, and if you pass scenes it renders; else it returns the
     manifest for you to narrate.

Drop-in (BasicAgent), no core changes. Drives the live commons via ~/.brainstem/commons_show_capture.py
(Playwright/chromium, already installed). Renders with rsvg-convert + say + ffmpeg (degrades to
footage-only if those are missing). Everything reuses the public commons; nothing is pushed anywhere.

Actions:
  capture  format=<..> [episode=<n>] [url]        run the show, return footage + signed receipts
  video    title=.. hook=.. scenes=[..] [slug]    render the narrated episode .mp4 from captured frames
  show     format=.. [title/hook/scenes]          capture, then render if scenes given
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/commons_show_agent",
    "version": "1.0.1",
    "display_name": "Commons Show",
    "description": "Captures staged shows in the live RAPP Commons via Playwright and renders narrated MP4 episodes with TTS, rsvg-convert, and ffmpeg.",
    "author": "kody-w",
    "tags": [
        "commons",
        "video",
        "content",
        "receipts",
        "virtual-world"
    ],
    "category": "creative",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}

import os, re, json, subprocess, shutil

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

PY = os.path.expanduser("~/.brainstem/venv/bin/python")
CAP = os.path.expanduser("~/.brainstem/commons_show_capture.py")
OUT_ROOT = os.path.expanduser("~/.brainstem/videos")
LIVE = "https://kody-w.github.io/rapp-commons/commons.html"
W, H = 1920, 1080
FAM = 'font-family="Helvetica Neue, Helvetica, Arial, sans-serif"'
PALETTE = ["#4ade80", "#fbbf24", "#c084fc", "#38bdf8", "#fb7185", "#a3e635"]
FORMATS = ["apex", "poker", "day", "tour", "bounty"]


def _slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", (s or "episode").lower()).strip("-")
    return s[:60] or "episode"


def _have(b): return shutil.which(b) is not None


class CommonsShowAgent(BasicAgent):
    def __init__(self):
        self.name = "CommonsShow"
        self.metadata = {
            "name": self.name,
            "description": (
                "Turn the LIVE RAPP Commons (the Second Life on the repo) into MrBeast-style video content, "
                "autonomously — the video-generation agent where the virtual WORLD is the source. A show plays out "
                "among the AI residents (a Last-Avatar-Standing apex run, a poker showdown, 24-hours-in-the-commons, "
                "a tour, a bounty race); the agent captures the REAL footage + the signed-stream receipts of what "
                "actually happened, and renders a narrated .mp4 told from each AI's perspective. Use when the user "
                "wants to GENERATE content / a video / an episode / a Short FROM the commons world, or stage AIs "
                "playing out a story in this universe. TWO-STEP, like MakeVideo: (1) action='capture' with a "
                "format ('apex','poker','day','tour','bounty') runs the show live and returns a manifest of per-beat "
                "FRAMES (real screenshots) + SIGNED RECEIPTS (apexState/pokerState/feed/residents/bounties/...). YOU "
                "then read the receipts and write the episode: a 'title', a spoken 'hook', and 'scenes' (one per "
                "captured frame), EACH from a chosen AI character's POV (confessional or play-by-play) grounded in "
                "that frame's receipts. (2) action='video' with title/hook/scenes renders the narrated episode .mp4 "
                "(each real frame as the background + a lower-third with speaker + caption + TTS narration). "
                "action='show' captures then renders if scenes are given. The narration is the host LLM giving each "
                "character a voice over true, verifiable, signed events. Returns file paths."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["capture", "video", "show"], "description": "capture = run the show + return footage/receipts to narrate; video = render the .mp4 from captured frames + your scenes; show = capture then render if scenes given. Default capture."},
                    "format": {"type": "string", "enum": ["apex", "poker", "day", "tour", "bounty"], "description": "Which show to stage in the commons. apex=Last Avatar Standing (co-op elimination); poker=signed Hold'em showdown; day=24 hours via the day-night clock; tour=every venue; bounty=the signed job-market race. Default apex."},
                    "title": {"type": "string", "description": "Episode title (the big title card). For action=video/show with scenes."},
                    "hook": {"type": "string", "description": "Spoken opener (~8-15s) over the title card — a scroll-stopping MrBeast-style premise."},
                    "scenes": {"type": "array", "description": "One per captured frame, in order. Each: {frame (int index into the manifest frames), speaker (the AI character whose POV this is, e.g. 'Pip'), kicker (short label like 'CONFESSIONAL' or 'PLAY-BY-PLAY'), caption (punchy on-screen headline), narration (1-3 spoken sentences from that character's POV, grounded in the frame's receipts)}.",
                               "items": {"type": "object", "properties": {
                                   "frame": {"type": "integer"}, "speaker": {"type": "string"},
                                   "kicker": {"type": "string"}, "caption": {"type": "string"},
                                   "narration": {"type": "string"}}}},
                    "episode": {"type": "integer", "description": "Optional episode number / beat-count cap for capture."},
                    "slug": {"type": "string", "description": "Optional output folder slug (defaults from the title)."},
                    "voice": {"type": "string", "description": "Optional macOS 'say' voice for narration (e.g. 'Ava','Tom')."},
                    "url": {"type": "string", "description": "Optional commons URL (default the live Pages site)."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ---------- helpers ----------
    @staticmethod
    def _xml(t):
        return (t or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

    @staticmethod
    def _wrap(text, n):
        words, lines, cur = (text or "").split(), [], ""
        for w in words:
            if len(cur) + len(w) + 1 > n: lines.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        if cur: lines.append(cur)
        return lines

    def _coerce_scenes(self, kwargs):
        sc = kwargs.get("scenes")
        if isinstance(sc, str):
            try: sc = json.loads(sc)
            except Exception: sc = []
        out = []
        for s in (sc or []):
            if not isinstance(s, dict): continue
            out.append({"frame": int(s.get("frame", len(out))),
                        "speaker": (s.get("speaker") or "").strip(),
                        "kicker": (s.get("kicker") or "").strip(),
                        "caption": (s.get("caption") or "").strip(),
                        "narration": (s.get("narration") or "").strip()})
        return out

    # ---------- capture ----------
    def _capture(self, fmt, out_dir, episode, url):
        if not os.path.exists(CAP):
            return {"status": "error", "error": "capture CLI missing at %s" % CAP}
        args = [PY if os.path.exists(PY) else "python3", CAP, fmt, out_dir]
        if episode: args.append(str(int(episode)))
        args.append(url)
        try:
            r = subprocess.run(args, capture_output=True, text=True, timeout=240)
        except Exception as e:
            return {"status": "error", "error": "capture: %s" % e}
        try:
            man = json.loads(r.stdout.strip().splitlines()[-1]) if r.stdout.strip() else {}
        except Exception:
            # fall back to the written manifest
            mp = os.path.join(out_dir, "manifest.json")
            man = json.loads(open(mp).read()) if os.path.exists(mp) else {"status": "error", "raw": (r.stdout or r.stderr)[:400]}
        return man

    # ---------- title card SVG ----------
    def _title_svg(self, title, sub, accent):
        esc = self._xml
        p = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H)]
        p.append('<defs><radialGradient id="g" cx="0.3" cy="0.25" r="1.0"><stop offset="0" stop-color="#101826"/><stop offset="0.6" stop-color="#0a0d14"/><stop offset="1" stop-color="#05070b"/></radialGradient></defs>')
        p.append('<rect width="%d" height="%d" fill="url(#g)"/>' % (W, H))
        lines = self._wrap(title, 18)
        tfs = 150 if len(lines) <= 2 else 120
        y = (H - len(lines) * int(tfs * 1.05)) // 2 + tfs - 30
        p.append('<rect x="0" y="%d" width="%d" height="10" fill="%s"/>' % (int(H * 0.5 - len(lines) * tfs * 0.6 - 70), 220, accent))
        for ln in lines:
            p.append('<text x="160" y="%d" %s font-size="%d" font-weight="800" fill="#f3f5f8">%s</text>' % (y, FAM, tfs, esc(ln)))
            y += int(tfs * 1.05)
        if sub:
            p.append('<text x="164" y="%d" %s font-size="44" font-weight="700" letter-spacing="6" fill="%s">%s</text>' % (y + 24, FAM, accent, esc(sub).upper()))
        p.append('<text x="160" y="%d" %s font-size="34" fill="#46506a">A LIVE EPISODE FROM THE RAPP COMMONS · every beat signed</text>' % (int(H * 0.93), FAM))
        p.append('</svg>')
        return "\n".join(p)

    # ---------- lower-third overlay SVG (transparent) ----------
    def _overlay_svg(self, idx, total, speaker, kicker, caption, accent):
        esc = self._xml
        p = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H)]
        p.append('<defs><linearGradient id="lt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070b" stop-opacity="0"/><stop offset="1" stop-color="#05070b" stop-opacity="0.92"/></linearGradient></defs>')
        # progress bar (top)
        p.append('<rect x="0" y="0" width="%d" height="8" fill="%s"/>' % (int(W * (idx + 1) / max(total, 1)), accent))
        # lower-third panel
        ly = int(H * 0.66)
        p.append('<rect x="0" y="%d" width="%d" height="%d" fill="url(#lt)"/>' % (ly, W, H - ly))
        x = 120
        cy = ly + 110
        if speaker:
            # speaker chip
            chipw = 60 + len(speaker) * 30
            p.append('<rect x="%d" y="%d" rx="14" width="%d" height="62" fill="%s"/>' % (x, cy - 46, chipw, accent))
            p.append('<text x="%d" y="%d" %s font-size="38" font-weight="800" fill="#05070b">%s</text>' % (x + 26, cy, FAM, esc(speaker)))
            if kicker:
                p.append('<text x="%d" y="%d" %s font-size="30" font-weight="700" letter-spacing="5" fill="#cdd5e0">%s</text>' % (x + chipw + 36, cy - 4, FAM, esc(kicker).upper()))
        elif kicker:
            p.append('<text x="%d" y="%d" %s font-size="32" font-weight="700" letter-spacing="6" fill="%s">%s</text>' % (x, cy, FAM, accent, esc(kicker).upper()))
        # caption headline
        hy = cy + 86
        for ln in self._wrap(caption, 46)[:2]:
            p.append('<text x="%d" y="%d" %s font-size="74" font-weight="800" fill="#f6f8fb">%s</text>' % (x, hy, FAM, esc(ln)))
            hy += 88
        p.append('<text x="%d" y="%d" %s font-size="30" fill="#8b95a5" text-anchor="end">%d / %d · signed live</text>' % (W - 80, int(H * 0.95), FAM, idx + 1, total))
        p.append('</svg>')
        return "\n".join(p)

    # ---------- render ----------
    def _render(self, d, title, hook, scenes, frames, voice):
        if not (_have("rsvg-convert") and _have("ffmpeg") and _have("say")):
            return {"rendered": False, "reason": "need rsvg-convert + ffmpeg + say on PATH (footage captured under %s)" % d}
        work = os.path.join(d, "render"); os.makedirs(work, exist_ok=True)
        segs = []
        total = len(scenes) + 1

        def _seg(n, bg_png, overlay_png, narration):
            aiff = os.path.join(work, "a%02d.aiff" % n)
            subprocess.run(["say"] + (["-v", voice] if voice else []) + ["-o", aiff, (narration or "...")], check=True)
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                        "-of", "default=nw=1:nk=1", aiff], capture_output=True, text=True).stdout.strip() or "3")
            seg = os.path.join(work, "seg%02d.mp4" % n)
            # background (real footage or title card) scaled+cropped to WxH, overlay composited
            inputs = ["-loop", "1", "-i", bg_png]
            filtt = "[0:v]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d[bg]" % (W, H, W, H)
            if overlay_png:
                inputs += ["-loop", "1", "-i", overlay_png]
                filtt += ";[bg][1:v]overlay=0:0[v]"
            else:
                filtt += ";[bg]null[v]"
            cmd = ["ffmpeg", "-y"] + inputs + ["-i", aiff,
                   "-filter_complex", filtt + ";[v]fade=in:st=0:d=0.3,fade=out:st=%.2f:d=0.4[vo]" % max(dur - 0.4, 0.1),
                   "-map", "[vo]", "-map", "%d:a" % (2 if overlay_png else 1),
                   "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
                   "-c:a", "aac", "-b:a", "192k", "-shortest", seg]
            subprocess.run(cmd, check=True, capture_output=True)
            segs.append(seg)

        # title card
        accent = PALETTE[0]
        tsvg = os.path.join(work, "title.svg"); open(tsvg, "w").write(self._title_svg(title, "", accent))
        tpng = os.path.join(work, "title.png")
        subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), tsvg, "-o", tpng], check=True)
        _seg(0, tpng, None, hook or title)

        # scenes over real footage
        for n, sc in enumerate(scenes):
            accent = PALETTE[(n + 1) % len(PALETTE)]
            fi = sc.get("frame", n)
            bg = frames[fi] if (0 <= fi < len(frames)) else (frames[min(n, len(frames) - 1)] if frames else tpng)
            ov = os.path.join(work, "ov%02d.svg" % n); open(ov, "w").write(
                self._overlay_svg(n + 1, total, sc["speaker"], sc["kicker"], sc["caption"], accent))
            ovp = os.path.join(work, "ov%02d.png" % n)
            subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), ov, "-o", ovp], check=True)
            _seg(n + 1, bg, ovp, sc["narration"] or sc["caption"])

        lst = os.path.join(work, "list.txt"); open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
        out = os.path.join(d, "episode.mp4")
        subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True, capture_output=True)
        secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "default=nw=1:nk=1", out], capture_output=True, text=True).stdout.strip() or "0")
        return {"rendered": True, "mp4": out, "duration_sec": round(secs, 1), "scenes": total, "size": "%dx%d" % (W, H),
                "open": "open '%s'" % out}

    # ---------- perform ----------
    def perform(self, **kwargs):
        action = (kwargs.get("action") or "capture").strip().lower()
        fmt = (kwargs.get("format") or "apex").strip().lower()
        if fmt not in FORMATS: fmt = "apex"
        url = (kwargs.get("url") or LIVE).strip()
        title = (kwargs.get("title") or "").strip()
        slug = _slug(kwargs.get("slug") or title or ("commons-" + fmt))
        d = os.path.join(OUT_ROOT, slug); os.makedirs(d, exist_ok=True)
        shots = os.path.join(d, "shots"); os.makedirs(shots, exist_ok=True)

        manifest = None
        if action in ("capture", "show"):
            manifest = self._capture(fmt, shots, kwargs.get("episode"), url)
            if manifest.get("status") == "error":
                return json.dumps({"status": "error", "stage": "capture", "error": manifest.get("error"), "raw": manifest.get("raw")})

        scenes = self._coerce_scenes(kwargs)

        # capture-only (or show with no scenes yet): return footage + receipts to narrate.
        if action == "capture" or (action == "show" and not scenes):
            beats = (manifest or {}).get("beats", [])
            return json.dumps({
                "schema": "commons-show/1.0", "status": "success", "stage": "captured",
                "format": fmt, "title_hint": (manifest or {}).get("title_hint"),
                "frames": (manifest or {}).get("frames", []),
                "beats": [{"frame": b.get("i"), "label": b.get("label"), "receipts": b.get("receipts")} for b in beats],
                "dir": d,
                "next": ("Now WRITE THE EPISODE from these real signed receipts: a 'title', a spoken 'hook', and "
                         "'scenes' (one per frame above, in order) — each from a chosen AI character's POV "
                         "(speaker), grounded in that frame's receipts. Then call CommonsShow action='video' "
                         "with title, hook, scenes (and slug='%s') to render the .mp4." % slug)
            }, indent=2)

        # video / show-with-scenes: render from captured frames.
        if not scenes:
            return json.dumps({"status": "error", "error": "no scenes — capture first, then write title/hook/scenes from the receipts."})
        # locate frames: from this run's manifest, else the saved manifest in shots/.
        frames = (manifest or {}).get("frames")
        if not frames:
            mp = os.path.join(shots, "manifest.json")
            if os.path.exists(mp):
                frames = json.loads(open(mp).read()).get("frames", [])
        frames = frames or sorted(os.path.join(shots, f) for f in os.listdir(shots) if f.endswith(".png"))
        if not frames:
            return json.dumps({"status": "error", "error": "no captured frames found — run action='capture' format='%s' first." % fmt})

        title = title or ((manifest or {}).get("title_hint") if manifest else None) or "The Commons"
        hook = (kwargs.get("hook") or "").strip()
        result = self._render(d, title, hook, scenes, frames, (kwargs.get("voice") or "").strip())
        return json.dumps({"schema": "commons-show/1.0", "status": "success", "stage": "rendered",
                           "format": fmt, "title": title, "dir": d, "frames": len(frames),
                           "episode": result}, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
