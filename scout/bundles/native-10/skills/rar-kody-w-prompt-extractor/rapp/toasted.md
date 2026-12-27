---
name: "rar-kody-w-prompt-extractor"
description: "Extract the prompts shown on screen in a video (YouTube URL or local file) by OCRing it frame by frame, so they don't have to be copied down by hand. Returns each distinct prompt once with its timestamp."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/prompt_extractor", "rar_sha256": "cdf2f1c523377f4c32468b22091eb805216ed13ee99a87f7cae750676348cd0d", "source_kind": "rar-agent", "source_commit": "79468fc5fe74b41383edbe4c197e7221cf11cc08", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["ocr", "video", "prompts", "extraction", "vision"]}
---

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
