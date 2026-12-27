---
name: "rar-kody-w-prompt-extractor"
description: "Extract the prompts shown on screen in a video (YouTube URL or local file) by OCRing it frame by frame, so they don't have to be copied down by hand. Returns each distinct prompt once with its timestamp."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/prompt_extractor", "rar_sha256": "cdf2f1c523377f4c32468b22091eb805216ed13ee99a87f7cae750676348cd0d", "source_kind": "rar-agent", "source_commit": "79468fc5fe74b41383edbe4c197e7221cf11cc08", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["ocr", "video", "prompts", "extraction", "vision"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/prompt_extractor`. The original RAPP
agent is preserved byte-for-byte in `prompt_extractor_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

Prompt Extractor — pull the prompts out of a video so nobody has to transcribe them.

ARK PARITY. This file and the single-file SKILL.md distribution carry the same
code. The canonical body digests to:

    sha256 = 65dbdc01b9e712c2fd4cfc19df2036ce2ad1d91c84c83d78065f940466b1a0bf

If your copy differs, you are not running what the registry published.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "all_text": {
      "description": "Return every text block, not just prompt-like ones",
      "type": "boolean"
    },
    "fps": {
      "description": "Frames sampled per second (default 1.0; 0.5 is faster, 2 catches quick cuts)",
      "type": "number"
    },
    "min_score": {
      "description": "Prompt-likeness threshold, default 2.0. Lower to catch more.",
      "type": "number"
    },
    "save_to": {
      "description": "Optional path to write the full markdown result",
      "type": "string"
    },
    "url": {
      "description": "Video URL or local file path",
      "type": "string"
    }
  },
  "required": [
    "url"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prompt_extractor_agent.py` and embedded as the fenced Python below (sha256 cdf2f1c523377f4c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prompt_extractor_agent.py` first:

```bash
python3 prompt_extractor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 prompt_extractor_agent.py   # or on stdin
python3 prompt_extractor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/prompt_extractor.py -o ~/.brainstem/src/rapp_brainstem/agents/prompt_extractor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/prompt_extractor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Prompt Extractor — pull the prompts out of a video so nobody has to transcribe them.

ARK PARITY. This file and the single-file SKILL.md distribution carry the same
code. The canonical body digests to:

    sha256 = 65dbdc01b9e712c2fd4cfc19df2036ce2ad1d91c84c83d78065f940466b1a0bf

If your copy differs, you are not running what the registry published.
"""

from __future__ import annotations

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/prompt_extractor",
    "version": "1.0.2",
    "display_name": "Prompt Extractor",
    "description": "Extract the prompts shown on screen in a video by OCRing it frame by frame, merging scrolled and repeated views into one entry each, so prompts demoed in a screen recording do not have to be transcribed by hand.",
    "author": "Kody Wildfeuer",
    "tags": ["ocr", "video", "prompts", "extraction", "vision"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


import argparse
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
  try:
    from basic_agent import BasicAgent
  except ImportError:  # standalone / different host layout
    class BasicAgent:  # type: ignore
        def __init__(self, name=None, metadata=None):
            if name is not None:
                self.name = name
            if metadata is not None:
                self.metadata = metadata

        def perform(self, **kwargs):
            return "Not implemented."


CACHE = Path.home() / ".rapp" / "cache" / "prompt-extractor"

# ---------------------------------------------------------------------------
# OCR backend: macOS Vision, embedded so this stays one portable file.
# ---------------------------------------------------------------------------

_SWIFT = r'''
import Foundation
import Vision
import AppKit
setvbuf(stdout, nil, _IOLBF, 0)
func q(_ s: String) -> String {
    var o = "\""
    for c in s.unicodeScalars {
        switch c {
        case "\"": o += "\\\""
        case "\\": o += "\\\\"
        case "\n": o += "\\n"
        case "\r": o += "\\r"
        case "\t": o += "\\t"
        default:
            if c.value < 0x20 { o += String(format: "\\u%04x", c.value) }
            else { o.unicodeScalars.append(c) }
        }
    }
    return o + "\""
}
func ocr(_ path: String) -> String {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        return "{\"path\":\(q(path)),\"lines\":[]}"
    }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    req.recognitionLanguages = ["en-US"]
    let h = VNImageRequestHandler(cgImage: cg, options: [:])
    do { try h.perform([req]) } catch { return "{\"path\":\(q(path)),\"lines\":[]}" }
    var parts: [String] = []
    for obs in (req.results ?? []) {
        guard let t = obs.topCandidates(1).first else { continue }
        let bb = obs.boundingBox
        let y = 1.0 - Double(bb.origin.y) - Double(bb.size.height)
        parts.append("{\"text\":\(q(t.string)),\"conf\":\(round(Double(t.confidence)*1000)/1000),\"y\":\(round(y*10000)/10000),\"x\":\(round(Double(bb.origin.x)*10000)/10000)}")
    }
    return "{\"path\":\(q(path)),\"lines\":[\(parts.joined(separator: ","))]}"
}
while let line = readLine(strippingNewline: true) {
    let p = line.trimmingCharacters(in: .whitespaces)
    if !p.isEmpty { print(ocr(p)) }
}
'''


def _vision_binary(log=print) -> Path | None:
    """Compile the Vision helper once; reuse it forever after."""
    if sys.platform != "darwin" or not shutil.which("swiftc"):
        return None
    CACHE.mkdir(parents=True, exist_ok=True)
    stamp = hashlib.sha256(_SWIFT.encode()).hexdigest()[:12]
    binary = CACHE / f"vision_ocr_{stamp}"
    if binary.exists():
        return binary
    src = CACHE / f"vision_ocr_{stamp}.swift"
    src.write_text(_SWIFT)
    log("  compiling the Vision OCR helper (one time)...")
    r = subprocess.run(
        ["swiftc", "-O", str(src), "-o", str(binary)],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        log("  swiftc failed:", r.stderr.strip().splitlines()[:3])
        return None
    return binary


def _ocr_vision(binary: Path, frames: list[Path], log=print) -> dict[str, list[dict]]:
    proc = subprocess.Popen(
        [str(binary)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        text=True, bufsize=1,
    )
    out: dict[str, list[dict]] = {}
    assert proc.stdin and proc.stdout
    for i, f in enumerate(frames, 1):
        proc.stdin.write(str(f) + "\n")
        proc.stdin.flush()
        line = proc.stdout.readline()
        try:
            rec = json.loads(line)
            out[rec["path"]] = rec.get("lines", [])
        except Exception:
            out[str(f)] = []
        if i % 25 == 0 or i == len(frames):
            log(f"  OCR {i}/{len(frames)} frames")
    proc.stdin.close()
    proc.wait(timeout=30)
    return out


def _ocr_tesseract(frames: list[Path], log=print) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for i, f in enumerate(frames, 1):
        r = subprocess.run(
            ["tesseract", str(f), "stdout", "--psm", "6"],
            capture_output=True, text=True,
        )
        lines = [
            {"text": t, "conf": 0.8, "y": n / 100.0, "x": 0.0}
            for n, t in enumerate(r.stdout.splitlines()) if t.strip()
        ]
        out[str(f)] = lines
        if i % 25 == 0 or i == len(frames):
            log(f"  OCR {i}/{len(frames)} frames")
    return out


# ---------------------------------------------------------------------------
# Frame extraction + near-duplicate rejection
# ---------------------------------------------------------------------------

def _fetch(url_or_path: str, workdir: Path, log=print) -> Path:
    p = Path(url_or_path).expanduser()
    if p.exists():
        log(f"  local file: {p.name}")
        return p
    if not shutil.which("yt-dlp"):
        raise RuntimeError("yt-dlp is not on PATH — needed to download a URL")
    log("  downloading (capped at 1080p for legible text)...")
    out = workdir / "video.%(ext)s"
    r = subprocess.run(
        ["yt-dlp", "-q", "--no-warnings", "-N", "4",
         "-f", "bestvideo[height<=1080][ext=mp4]/bestvideo[height<=1080]/best[height<=1080]/best",
         "-o", str(out), url_or_path],
        capture_output=True, text=True,
    )
    hits = sorted(workdir.glob("video.*"))
    if r.returncode != 0 or not hits:
        raise RuntimeError(f"yt-dlp failed: {r.stderr.strip()[:400]}")
    log(f"  downloaded {hits[0].name} ({hits[0].stat().st_size/1048576:.1f} MB)")
    return hits[0]


def _frames(video: Path, workdir: Path, fps: float, log=print) -> list[Path]:
    d = workdir / "frames"
    d.mkdir(exist_ok=True)
    log(f"  extracting frames at {fps} fps...")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(video),
         "-vf", f"fps={fps},scale=1600:-2:flags=lanczos",
         "-q:v", "2", str(d / "f%06d.jpg")],
        check=True, capture_output=True,
    )
    fr = sorted(d.glob("f*.jpg"))
    log(f"  {len(fr)} frames")
    return fr


def _dedupe(frames: list[Path], log=print) -> list[Path]:
    """Drop frames visually identical to the one before.

    Prompts sit on screen for seconds at a time, so most sampled frames are
    redundant. An 8x8 average hash is enough to spot 'nothing changed' and
    cuts OCR work dramatically, which is the expensive stage.
    """
    try:
        from PIL import Image
        import numpy as np
    except Exception:
        return frames

    kept, prev = [], None
    for f in frames:
        try:
            im = Image.open(f).convert("L").resize((16, 16))
            a = np.asarray(im, dtype=float)
            bits = a > a.mean()
        except Exception:
            kept.append(f)
            continue
        if prev is None or (bits ^ prev).sum() > 6:  # >6 of 256 cells changed
            kept.append(f)
            prev = bits
    log(f"  {len(kept)} visually distinct frames (skipped {len(frames)-len(kept)})")
    return kept


# ---------------------------------------------------------------------------
# Turning OCR lines into candidate prompts
# ---------------------------------------------------------------------------

STRONG = [
    "i want you to", "you are", "your task", "your job", "build me", "create a",
    "write a", "make me", "generate a", "implement", "refactor", "fan out",
    "sub-agent", "subagent", "ultrathink", "ultracode", "/loop", "don't stop",
    "do not stop", "step by step", "act as", "pretend you", "please write",
    "should be", "make sure", "at the level of",
]
IMPERATIVE = re.compile(
    r"^\s*(build|create|make|write|add|fix|implement|generate|design|refactor|"
    r"convert|turn|explain|summarize|analyze|analyse|give|show|find|take|use|"
    r"produce|draft|rewrite|extract|optimize|optimise)\b",
    re.I,
)
# lines that are almost always chrome, not prompt text
CHROME = re.compile(
    r"^(\d{1,2}:\d{2}(:\d{2})?|[\u2022\-\u2013]|\W{0,3})$|"
    r"^(file|edit|view|run|terminal|help|search|share|subscribe|like|comment|"
    r"settings|home|back|next|play|pause|menu|copy|paste|save|open|close|"
    r"sign in|log in|new chat|send|stop|cancel)$",
    re.I,
)

# Browser/app furniture that rides along in a screen recording. Left in, it
# both pollutes the prompt text and blocks merging, because the chrome differs
# frame to frame while the prompt underneath is identical.
FURNITURE = re.compile(
    r"(https?://|www\.|\b[\w-]+\.(com|ai|dev|io|org|net)/)"          # urls
    r"|^\s*[+*\u2022\u00b0]?\s*(ask\s+\w+|new\s+conversation|finish\s+update"
    r"|new\s+chat|share|export|copy\s+link|sign\s+in|log\s+in|upgrade"
    r"|expert\s*v?|fast\s*v?|auto\s*v?|thinking|searching|worked\s+for"
    r"|ask\s+anything|send\s+message|regenerate|continue)\s*[:\u00b7|]?\s*$"
    r"|^\s*\d+\s*(result|match|file|line)s?\b"                        # result counters
    r"|^[\w./\\-]+\.(kt|ts|js|py|java|json|html|css|tsx|jsx|md)\b"    # file paths
    r"|^\s*(def|import|package|class|const|let|var|function|return|@)\b",  # code
    re.I,
)


def _is_furniture(line: dict) -> bool:
    t = line.get("text", "").strip()
    if not t:
        return True
    # top strip of the window is the tab bar / address bar in nearly every
    # screen recording; nothing a person typed as a prompt lives up there.
    if line.get("y", 1.0) < 0.075:
        return True
    if FURNITURE.search(t):
        return True
    # tab titles: short, title-cased, often ending in a close glyph
    if len(t.split()) <= 8 and re.search(r"[×x]\s*$", t) and t[:1].isupper():
        return True
    return False


def _blocks(lines: list[dict]) -> list[str]:
    """Group OCR lines into visual paragraphs by vertical gap."""
    good = [
        l for l in lines
        if l.get("conf", 0) >= 0.3
        and l.get("text", "").strip()
        and not CHROME.match(l["text"].strip())
        and not _is_furniture(l)
    ]
    if not good:
        return []
    good.sort(key=lambda l: (l.get("y", 0), l.get("x", 0)))

    # Adaptive paragraph break. A fixed gap threshold is wrong: line spacing
    # scales with font size, so a constant that works for a dense chat panel
    # splits every single line of a large-text slide into its own block. Break
    # only where the gap is clearly larger than this frame's own line spacing.
    gaps = [
        good[i + 1].get("y", 0) - good[i].get("y", 0)
        for i in range(len(good) - 1)
    ]
    gaps = [g for g in gaps if g > 0]
    if gaps:
        med = sorted(gaps)[len(gaps) // 2]
        brk = max(med * 2.2, 0.02)
    else:
        brk = 0.045

    out, cur, last_y = [], [], None
    for l in good:
        y = l.get("y", 0)
        if last_y is not None and (y - last_y) > brk:
            out.append(" ".join(cur))
            cur = []
        cur.append(l["text"].strip())
        last_y = y
    if cur:
        out.append(" ".join(cur))
    return [re.sub(r"\s+", " ", b).strip() for b in out if b.strip()]


def _score(text: str) -> float:
    """How much does this read like a prompt someone typed at a model?"""
    t = text.lower().strip()
    words = t.split()
    if len(words) < 6:
        return 0.0
    s = 0.0
    s += min(len(words) / 40.0, 1.6)                    # длина: prompts are wordy
    s += 2.4 * sum(1 for k in STRONG if k in t)         # explicit prompt markers
    if IMPERATIVE.match(text):
        s += 1.5
    if re.search(r"\b(should|must|don'?t|never|always|until|so that)\b", t):
        s += 0.7
    if t.count(".") >= 2 or t.count(",") >= 3:
        s += 0.4
    # penalties: mostly-symbol OCR noise, or shouty UI
    letters = sum(c.isalpha() or c.isspace() for c in text)
    if letters / max(len(text), 1) < 0.72:
        s -= 1.6
    if _readable(text) < 0.75:      # OCR noise, not language
        s -= 2.5
    if text.isupper() and len(words) < 14:
        s -= 1.0
    return s


def _norm(s: str) -> str:
    """Comparison form: lowercase alphanumerics only, so OCR punctuation
    wobble ('16x16' vs '16×16', '•' vs '.') stops splitting one prompt in two."""
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def _overlap(a: str, b: str, min_chars: int = 40) -> int:
    """Length of the longest suffix of `a` that is also a prefix of `b`."""
    limit = min(len(a), len(b))
    for n in range(limit, min_chars - 1, -1):
        if a[-n:] == b[:n]:
            return n
    return 0


def _stitch(a: str, b: str) -> str | None:
    """Reassemble two views of the same scrolling text, or None if unrelated.

    A long prompt is usually revealed by scrolling, so each frame shows a
    different *window* of it. Whole-string similarity fails on that (the windows
    start at different points), which is why naive dedupe returns the same
    prompt a dozen times. Containment and suffix/prefix overlap recover the
    full text instead.
    """
    na, nb = _norm(a), _norm(b)
    if not na or not nb:
        return None
    if na in nb:
        return b
    if nb in na:
        return a
    if _overlap(na, nb) >= 40:          # a scrolled down into b
        keep = len(_norm(a)) - _overlap(na, nb)
        return a + " " + b[_tail_index(b, _overlap(na, nb)):] if keep else b
    if _overlap(nb, na) >= 40:          # b scrolled down into a
        return _stitch(b, a)
    return None


def _tail_index(s: str, norm_chars: int) -> int:
    """Map a count of normalized chars back to an index in the raw string."""
    seen = 0
    for i, ch in enumerate(s):
        if re.match(r"[a-z0-9]", ch.lower()):
            seen += 1
        if seen > norm_chars:
            return i
    return len(s)


STOP = {
    "the", "and", "for", "with", "that", "this", "from", "have", "must", "should",
    "will", "your", "you", "are", "not", "but", "all", "any", "can", "use", "using",
    "into", "when", "each", "them", "then", "than", "also", "only", "over", "make",
}


# ~200 words that dominate ordinary English prose. OCR garble almost never
# produces them, so the hit rate is a reliable "is this language?" signal.
COMMON = set("""
the be to of and a in that have it for not on with he as you do at this but his
by from they we say her she or an will my one all would there their what so up
out if about who get which go me when make can like time no just him know take
people into year your good some could them see other than then now look only come
its over think also back after use two how our work first well way even new want
because any these give day most us is are was were been has had did does said
build create write add fix implement generate design should must never always
game player world block file code project stack simple complete playable
""".split())


def _readable(text: str) -> float:
    """How much does this look like real language rather than OCR garble?

    Frames caught mid-scroll or mid-fade OCR into noise. Left in, that garbage
    pollutes output and blocks merging. Vowel-presence alone is not enough —
    'Dreaks ue largeted DIOCK' passes that — so score on how many tokens are
    actually common English words, and penalize non-ASCII lookalike glyphs.
    """
    if not text.strip():
        return 0.0
    non_ascii = sum(1 for c in text if ord(c) > 127 and c.isalpha())
    if non_ascii / max(len(text), 1) > 0.08:      # Cyrillic/Greek lookalikes
        return 0.0
    toks = re.findall(r"[A-Za-z][A-Za-z'-]*", text)
    if len(toks) < 4:
        return 1.0 if toks else 0.0
    hits = sum(1 for t in toks if t.lower().strip("'-") in COMMON)
    # ordinary prose lands well above 0.25; garble lands near zero
    return min(hits / len(toks) / 0.25, 1.0)


def _tokens(text: str) -> set[str]:
    """Distinctive content words — the fingerprint of a given prompt."""
    return {
        w for w in re.findall(r"[a-z][a-z0-9]{3,}", text.lower())
        if w not in STOP and w not in COMMON
    }


def _same_prompt(a: str, b: str) -> bool:
    """Do two text blocks come from the same prompt?

    Scrolling means two views of one prompt may share no contiguous run at all,
    while OCR noise means they may not match character-for-character either.
    Shared distinctive vocabulary survives both. Normalize by the smaller set so
    a short window still matches the long prompt it came from, but also demand a
    meaningful absolute overlap so two unrelated prompts about the same subject
    don't collapse into one.

    Short blocks carry too few distinctive tokens to fingerprint, so they fall
    back to plain string similarity — that is the frame-to-frame OCR wobble case.
    """
    ta, tb = _tokens(a), _tokens(b)
    if len(ta) >= 4 and len(tb) >= 4:
        inter = len(ta & tb)
        if inter >= 4 and inter / min(len(ta), len(tb)) >= 0.40:
            return True
    na, nb = _norm(a), _norm(b)
    if min(len(na), len(nb)) < 400:
        return difflib.SequenceMatcher(None, na, nb).ratio() >= 0.82
    return False


def _merge(seq: list[tuple[float, str]], thresh: float = 0.72) -> list[dict]:
    """Collapse every view of the same on-screen text into one entry.

    Three things break naive dedupe: OCR wobbles frame to frame, long prompts
    are *scrolled* (so no two frames show the same window), and some frames OCR
    into noise. Contiguous stitching is tried first because it can rebuild the
    full text; vocabulary overlap is the fallback that still groups correctly
    when stitching cannot.
    """
    runs: list[dict] = []
    for ts, text in seq:
        placed = False
        for r in runs:
            merged = _stitch(r["best"], text)
            if merged is None:
                if not _same_prompt(r["best"], text):
                    continue
                # same prompt, non-contiguous view: keep the cleaner reading
                cand = [(r["best"], _readable(r["best"]) * len(r["best"])),
                        (text, _readable(text) * len(text))]
                merged = max(cand, key=lambda x: x[1])[0]
            r["best"] = merged
            r["first"] = min(r["first"], ts)
            r["last"] = max(r["last"], ts)
            r["seen"] += 1
            placed = True
            break
        if not placed:
            runs.append({"first": ts, "last": ts, "seen": 1, "best": text})

    # second pass: fold any run now subsumed by another
    changed = True
    while changed and len(runs) > 1:
        changed = False
        for i in range(len(runs)):
            for j in range(len(runs)):
                if i == j:
                    continue
                merged = _stitch(runs[i]["best"], runs[j]["best"])
                if merged is None and _same_prompt(runs[i]["best"], runs[j]["best"]):
                    cand = [(runs[i]["best"], _readable(runs[i]["best"]) * len(runs[i]["best"])),
                            (runs[j]["best"], _readable(runs[j]["best"]) * len(runs[j]["best"]))]
                    merged = max(cand, key=lambda x: x[1])[0]
                if merged is not None:
                    runs[i]["best"] = merged
                    runs[i]["first"] = min(runs[i]["first"], runs[j]["first"])
                    runs[i]["last"] = max(runs[i]["last"], runs[j]["last"])
                    runs[i]["seen"] += runs[j]["seen"]
                    runs.pop(j)
                    changed = True
                    break
            if changed:
                break
    return runs


def _hhmmss(sec: float) -> str:
    sec = int(sec)
    h, m, s = sec // 3600, (sec % 3600) // 60, sec % 60
    return f"{h:d}:{m:02d}:{s:02d}" if h else f"{m:d}:{s:02d}"


# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------

def extract(source: str, fps: float = 1.0, min_score: float = 2.0,
            all_text: bool = False, keep: bool = False, log=print) -> dict:
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg is not on PATH")

    workdir = Path(tempfile.mkdtemp(prefix="promptex-"))
    try:
        video = _fetch(source, workdir, log)
        frames = _frames(video, workdir, fps, log)
        if not frames:
            return {"source": source, "prompts": [], "error": "no frames extracted"}
        frames = _dedupe(frames, log)

        binary = _vision_binary(log)
        if binary:
            log("  OCR backend: macOS Vision")
            per_frame = _ocr_vision(binary, frames, log)
        elif shutil.which("tesseract"):
            log("  OCR backend: tesseract")
            per_frame = _ocr_tesseract(frames, log)
        else:
            raise RuntimeError("no OCR backend (need macOS swiftc, or tesseract on PATH)")

        idx = {f: int(re.search(r"f(\d+)\.jpg", f.name).group(1)) for f in frames}
        candidates: list[tuple[float, str]] = []
        everything: list[tuple[float, str]] = []
        for f in frames:
            ts = (idx[f] - 1) / fps
            for b in _blocks(per_frame.get(str(f), [])):
                everything.append((ts, b))
                if all_text or _score(b) >= min_score:
                    candidates.append((ts, b))

        runs = _merge(candidates)
        runs.sort(key=lambda r: r["first"])
        prompts = [
            {
                "at": _hhmmss(r["first"]),
                "at_seconds": round(r["first"], 1),
                "on_screen_seconds": round(max(r["last"] - r["first"], 1 / fps), 1),
                "score": round(_score(r["best"]), 2),
                "text": r["best"],
            }
            for r in runs
        ]
        return {
            "source": source,
            "video": video.name,
            "frames_sampled": len(frames),
            "distinct_text_blocks": len(_merge(everything)),
            "prompts": prompts,
        }
    finally:
        if keep:
            log(f"  workdir kept: {workdir}")
        else:
            shutil.rmtree(workdir, ignore_errors=True)


def to_markdown(res: dict) -> str:
    out = [f"# Prompts extracted from {res.get('source','')}", ""]
    out.append(
        f"_{len(res.get('prompts', []))} distinct prompts from "
        f"{res.get('frames_sampled', 0)} sampled frames._"
    )
    out.append("")
    for i, p in enumerate(res.get("prompts", []), 1):
        out.append(f"## {i}. `{p['at']}`  ({p['on_screen_seconds']}s on screen)")
        out.append("")
        out.append("```text")
        out.append(p["text"])
        out.append("```")
        out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# RAPP agent
# ---------------------------------------------------------------------------

class PromptExtractorAgent(BasicAgent):
    def __init__(self):
        self.name = "ExtractPrompts"
        self.metadata = {
            "name": self.name,
            "description": (
                "Extract the prompts shown on screen in a video (YouTube URL or local "
                "file) by OCRing it frame by frame, so they don't have to be copied "
                "down by hand. Returns each distinct prompt once with its timestamp."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "Video URL or local file path"},
                    "fps": {"type": "number", "description": "Frames sampled per second (default 1.0; 0.5 is faster, 2 catches quick cuts)"},
                    "min_score": {"type": "number", "description": "Prompt-likeness threshold, default 2.0. Lower to catch more."},
                    "all_text": {"type": "boolean", "description": "Return every text block, not just prompt-like ones"},
                    "save_to": {"type": "string", "description": "Optional path to write the full markdown result"},
                },
                "required": ["url"],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        url = (kwargs.get("url") or "").strip()
        if not url:
            return "Give me a video URL or a local file path."
        try:
            res = extract(
                url,
                fps=float(kwargs.get("fps") or 1.0),
                min_score=float(kwargs.get("min_score") or 2.0),
                all_text=bool(kwargs.get("all_text")),
                log=lambda *a: None,
            )
        except Exception as e:
            return f"Extraction failed: {e}"

        prompts = res.get("prompts", [])
        if not prompts:
            return (
                f"No prompt-like text found in {res.get('frames_sampled',0)} sampled "
                f"frames ({res.get('distinct_text_blocks',0)} text blocks seen). "
                "Try min_score=1.0, fps=2, or all_text=true."
            )

        if kwargs.get("save_to"):
            try:
                p = Path(kwargs["save_to"]).expanduser()
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(to_markdown(res))
            except Exception as e:
                return f"Extracted {len(prompts)} prompts but could not write file: {e}"

        lines = [f"{len(prompts)} prompt(s) found in {res.get('video','the video')}:", ""]
        for i, p in enumerate(prompts, 1):
            lines.append(f"[{i}] {p['at']} ({p['on_screen_seconds']}s on screen)")
            lines.append(p["text"])
            lines.append("")
        if kwargs.get("save_to"):
            lines.append(f"(full markdown written to {kwargs['save_to']})")
        return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(prog="extractprompts",
                             description="Extract on-screen prompts from a video.")
    ap.add_argument("source", help="YouTube URL or local video file")
    ap.add_argument("--fps", type=float, default=1.0, help="frames sampled per second (default 1.0)")
    ap.add_argument("--min-score", type=float, default=2.0, help="prompt-likeness threshold (default 2.0)")
    ap.add_argument("--all-text", action="store_true", help="dump every text block, not just prompts")
    ap.add_argument("--json", help="write raw JSON here")
    ap.add_argument("--md", help="write markdown here")
    ap.add_argument("--keep", action="store_true", help="keep the temp workdir")
    a = ap.parse_args()

    res = extract(a.source, fps=a.fps, min_score=a.min_score,
                  all_text=a.all_text, keep=a.keep)

    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=2))
        print(f"  json -> {a.json}")
    if a.md:
        Path(a.md).write_text(to_markdown(res))
        print(f"  md   -> {a.md}")

    print(f"\n{len(res['prompts'])} prompt(s) from {res['frames_sampled']} sampled frames\n")
    for i, p in enumerate(res["prompts"], 1):
        print(f"[{i}] {p['at']}  ({p['on_screen_seconds']}s on screen, score {p['score']})")
        print(p["text"])
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
