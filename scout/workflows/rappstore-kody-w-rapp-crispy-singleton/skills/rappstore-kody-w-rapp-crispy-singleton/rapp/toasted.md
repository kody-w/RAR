---
name: "rappstore-kody-w-rapp-crispy-singleton"
description: "Local-first meeting stack. Records a meeting, denoises it with RNNoise, transcribes it on a local whisper.cpp server and writes notes via a user-owned hook whose default sends the transcript to Anthropic. Audio, denoising and transcription never leave the machine. Actions: doctor, record, denoise, transcribe, notes, run, list, read, bench, live_status."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp-crispy-singleton", "rar_sha256": "d3133031a2e4ffc3be0ed282c2df7b73ca49e46e07b259dc704539904aaefe74", "source_kind": "federated-rapplication", "source_commit": null, "version": "1.5.1", "author": "@kody-w", "tags": ["meetings", "audio", "denoise", "transcription", "local-first", "privacy"]}
---

RAPP Crispy — a local-first meeting stack as a rapplication.

Record, enhance and transcribe locally. Prefer installed native app controls
for capture; keep the legacy headless algorithms available explicitly.
Optional notes require provider consent: the example claude hook sends the
transcript to Anthropic. Neither missing consent nor a provider blocks local
audio or transcription.

Everything lands under ~/.rappcrispy/meetings/<timestamp>/ as plain files.

Measured on an Apple M4 (reproduce with action="bench"):
    white noise  -26 to -28 dB noise floor, -3.9 dB speech
    pink noise   -15 dB
    babble       -3.2 dB  <- known limitation, see the README
    real-time factor 0.014 (70x faster than real time)

RNNoise separates voice from non-voice. Babble IS voice, so it barely moves.
This is stated plainly rather than papered over.

Stdlib only. Shells out to ffmpeg; talks to the local ASR over HTTP.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do. Default 'doctor'.",
      "enum": [
        "doctor",
        "record",
        "denoise",
        "transcribe",
        "notes",
        "run",
        "list",
        "read",
        "bench",
        "live_status"
      ],
      "type": "string"
    },
    "meeting": {
      "description": "Meeting id (folder name) for notes/read.",
      "type": "string"
    },
    "name": {
      "description": "Label for the meeting folder.",
      "type": "string"
    },
    "notes": {
      "description": "Request provider notes. Default false. Even when true, legacy hooks require CRISPY_NOTES_CONSENT=1 after reviewing the provider; the example hook sends transcripts to Anthropic. Native consent is configured separately in the graphical app.",
      "type": "boolean"
    },
    "path": {
      "description": "WAV path for denoise/transcribe.",
      "type": "string"
    },
    "screen": {
      "description": "Also capture screen video.",
      "type": "boolean"
    },
    "seconds": {
      "description": "Recording length for record/run. Required for headless use; there is no ENTER to press.",
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_crispy_agent.py` and embedded as the fenced Python below (sha256 d3133031a2e4ffc3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_crispy_agent.py` first:

```bash
python3 rapp_crispy_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_crispy_agent.py   # or on stdin
python3 rapp_crispy_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""RAPP Crispy — a local-first meeting stack as a rapplication.

Record, enhance and transcribe locally. Prefer installed native app controls
for capture; keep the legacy headless algorithms available explicitly.
Optional notes require provider consent: the example claude hook sends the
transcript to Anthropic. Neither missing consent nor a provider blocks local
audio or transcription.

Everything lands under ~/.rappcrispy/meetings/<timestamp>/ as plain files.

Measured on an Apple M4 (reproduce with action="bench"):
    white noise  -26 to -28 dB noise floor, -3.9 dB speech
    pink noise   -15 dB
    babble       -3.2 dB  <- known limitation, see the README
    real-time factor 0.014 (70x faster than real time)

RNNoise separates voice from non-voice. Babble IS voice, so it barely moves.
This is stated plainly rather than papered over.

Stdlib only. Shells out to ffmpeg; talks to the local ASR over HTTP.
"""

import json
import os
import plistlib
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from urllib.parse import quote, urlencode
import wave

from agents.basic_agent import BasicAgent

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "rapp_crispy",
    "version": "1.5.1",
    "description": (
        "Secondary integration for the RAPP Crispy native macOS app, with "
        "preserved optional legacy processing and consent-gated provider notes."
    ),
    "author": "@kody-w",
    "tags": ["meetings", "audio", "denoise", "transcription", "local-first", "privacy"],
    "dependencies": ["@rapp/basic_agent"],
    "requires_env": [],
}

HOME = os.path.expanduser("~")
CRISPY_HOME = os.environ.get("CRISPY_HOME", os.path.join(HOME, ".rappcrispy"))
MEETINGS = os.path.join(CRISPY_HOME, "meetings")
MODELS = os.path.join(CRISPY_HOME, "models")
HOOKS = os.path.join(CRISPY_HOME, "hooks")
LOGS = os.path.join(CRISPY_HOME, "logs")
ASR_PORT = int(os.environ.get("ASR_PORT", "8765"))
RNN_MODEL = os.environ.get("RNN_MODEL", "cb")
# Offline denoise engine. Measured at 0dB SNR (action="bench" reproduces it):
#   rnnoise  white +28.1 dB  pink +15.8 dB  babble +4.2 dB  RTF 0.014
#   dfn      white +42.5 dB  pink +36.6 dB  babble +4.5 dB  RTF 0.048
# DFN3 is the default when present. It is OFFLINE ONLY — deep-filter is
# file-to-file with no streaming mode, so live denoise is always RNNoise.
ENGINE = os.environ.get("ENGINE", "auto")
DEEP_FILTER = os.environ.get("DEEP_FILTER", os.path.join(CRISPY_HOME, "bin", "deep-filter"))
CHUNK_SECONDS = int(os.environ.get("CHUNK_SECONDS", "300"))

# Auto-pick prefers a REAL hardware input. Capturing through some other
# denoiser's virtual device would measure its processing instead of ours, and
# routing through a loopback device can feed audio back on itself.
# Positive match on hardware tokens first, then a generic virtual-name skip list.
# Override either with CRISPY_MIC=<index>.
_HARDWARE_HINTS = ("built-in", "macbook", "imac", "mac mini", "mac studio",
                   "usb", "external", "headset", "airpods")
_VIRTUAL_HINTS = ("blackhole", "loopback", "aggregate", "virtual", "soundflower",
                  "multi-output", "teams audio", "driver")


def _ffmpeg():
    for c in ("/opt/homebrew/bin/ffmpeg", "/usr/local/bin/ffmpeg"):
        if os.path.exists(c):
            return c
    return shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"


def _run(args, timeout=1800):
    return subprocess.run(args, capture_output=True, text=True, timeout=timeout)


def _native_app():
    """Discover a real signed-or-development bundle, never a PATH shell launcher.

    CRISPY_BACKEND=legacy preserves headless/CLI workflows. A native record/run
    request only prepares visible controls; the user must press Record in-app.
    """
    backend = os.environ.get("CRISPY_BACKEND", "auto")
    if backend == "legacy":
        return None
    if backend not in ("auto", "native"):
        raise ValueError("CRISPY_BACKEND must be auto, native, or legacy")
    explicit = os.environ.get("RAPP_CRISPY_APP")
    candidates = [explicit] if explicit else [
        "/Applications/RAPP Crispy.app", "/Applications/RAPPCrispy.app",
        os.path.join(HOME, "Applications", "RAPP Crispy.app"),
        os.path.join(HOME, "Applications", "RAPPCrispy.app"),
    ]
    for candidate in candidates:
        try:
            with open(os.path.join(candidate, "Contents", "Info.plist"), "rb") as handle:
                info = plistlib.load(handle)
            binary = os.path.join(candidate, "Contents", "MacOS", "RAPPCrispy")
            if info.get("CFBundleIdentifier") == "io.rapp.crispy" \
                    and info.get("CFBundleExecutable") == "RAPPCrispy" \
                    and os.path.isfile(binary) and os.access(binary, os.X_OK):
                return os.path.abspath(candidate), os.path.abspath(binary)
        except (OSError, ValueError, plistlib.InvalidFileException):
            continue
    if explicit or backend == "native":
        raise RuntimeError("No valid RAPP Crispy native app found. Install the complete app or explicitly select CRISPY_BACKEND=legacy.")
    return None


def _native_recording_url(kwargs):
    name = kwargs.get("name") or ""
    seconds = kwargs.get("seconds")
    screen = kwargs.get("screen", False)
    if not isinstance(name, str) or len(name) > 200 or any(ord(c) < 32 or ord(c) == 127 for c in name):
        raise ValueError("name must be at most 200 characters without control characters")
    if seconds is not None and (type(seconds) is not int or not 1 <= seconds <= 86400):
        raise ValueError("seconds must be an integer between 1 and 86400")
    if type(screen) is not bool:
        raise ValueError("screen must be a boolean")
    query = {"name": name, "screen": "true" if screen else "false"}
    if seconds is not None:
        query["seconds"] = str(seconds)
    return "rappcrispy://prepare-recording?" + urlencode(query, quote_via=quote)


def _meeting_audio(directory):
    candidates = []
    metadata = os.path.join(directory, "native-meeting.json")
    if os.path.exists(metadata):
        with open(metadata, encoding="utf-8") as handle:
            record = json.load(handle)
        candidates.extend([record.get("enhancedAudioFilename"), record.get("audioFilename")])
    candidates.extend(["mic.denoised.wav", "mic.wav", "mic.voiceprocessed.wav", "microphone.caf"])
    for name in candidates:
        if not isinstance(name, str) or not name or name != os.path.basename(name) or name in (".", ".."):
            continue
        path = os.path.join(directory, name)
        if os.path.dirname(os.path.realpath(path)) == os.path.realpath(directory) and os.path.isfile(path):
            return path
    return None


def _wav_seconds(path):
    try:
        with wave.open(path) as w:
            return round(w.getnframes() / float(w.getframerate()), 2)
    except Exception:
        return 0.0


def _devices():
    """avfoundation input devices as [(index, name)]."""
    p = _run([_ffmpeg(), "-hide_banner", "-f", "avfoundation",
              "-list_devices", "true", "-i", ""], timeout=60)
    out, seen_audio, devs = p.stderr or "", False, []
    for line in out.splitlines():
        if "audio devices" in line.lower():
            seen_audio = True
            continue
        if not seen_audio:
            continue
        m = re.search(r"\[(\d+)\]\s+(.*)$", line)
        if m:
            devs.append((int(m.group(1)), m.group(2).strip()))
    return devs


def _pick_mic():
    if os.environ.get("CRISPY_MIC"):
        return int(os.environ["CRISPY_MIC"]), "(CRISPY_MIC override)"
    devs = _devices()
    # 1. a device that names real hardware and is a microphone
    for idx, name in devs:
        low = name.lower()
        if ("microphone" in low or "mic" in low) \
                and any(h in low for h in _HARDWARE_HINTS) \
                and not any(h in low for h in _VIRTUAL_HINTS):
            return idx, name
    # 2. anything that does not look like a virtual/loopback device
    for idx, name in devs:
        if not any(h in name.lower() for h in _VIRTUAL_HINTS):
            return idx, name
    return (devs[0] if devs else (0, "unknown"))


def _asr_up():
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{ASR_PORT}/", timeout=3) as r:
            return 200 <= r.status < 500
    except urllib.error.HTTPError:
        return True          # any HTTP answer means it is serving
    except Exception:
        return False


def _post_wav(path, prompt=None):
    """Multipart POST to the local whisper.cpp server. Stdlib only."""
    boundary = "----rappcrispy%d" % int(time.time() * 1000)
    parts = []

    def field(name, value):
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; "
                     f'name="{name}"\r\n\r\n{value}\r\n'.encode())

    with open(path, "rb") as fh:
        blob = fh.read()
    parts.append(
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; "
        f'filename="{os.path.basename(path)}"\r\n'
        f"Content-Type: audio/wav\r\n\r\n".encode() + blob + b"\r\n")
    field("temperature", "0")
    field("response_format", "json")
    if prompt:
        field("prompt", prompt)
    parts.append(f"--{boundary}--\r\n".encode())
    body = b"".join(parts)

    req = urllib.request.Request(
        f"http://127.0.0.1:{ASR_PORT}/inference", data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.loads(r.read().decode("utf-8", "replace")).get("text", "")


def _dict_path():
    """Own dictionary first so the rapplication is self-contained; fall back to a
    sibling RAPP Voice install so one vocabulary serves both. Explicit
    CRISPY_DICT always wins."""
    explicit = os.environ.get("CRISPY_DICT")
    if explicit:
        return explicit
    for cand in (os.path.join(CRISPY_HOME, "dictionary.txt"),
                 os.path.join(HOME, ".rappvoice", "dictionary.txt")):
        if os.path.exists(cand):
            return cand
    return os.path.join(CRISPY_HOME, "dictionary.txt")


def _dictionary():
    """Optional personal vocabulary: one term per line, or `heard => Term`."""
    path = _dict_path()
    terms, subs = [], []
    if not os.path.exists(path):
        return terms, subs
    with open(path, encoding="utf-8", errors="replace") as handle:
        lines = handle.read().splitlines()
    for raw in lines:
        t = raw.strip()
        if not t or t.startswith("#"):
            continue
        if "=>" in t:
            heard, meant = (x.strip() for x in t.split("=>", 1))
            if heard:
                subs.append((heard, meant))
                terms.append(meant)
        else:
            terms.append(t)
    return terms, subs


def _bounded(s):
    pat = re.escape(s)
    if s[:1].isalnum():
        pat = r"\b" + pat
    if s[-1:].isalnum():
        pat = pat + r"\b"
    return pat


def _apply_dictionary(text):
    """Bias alone lands the common words; canonical spelling is enforced after
    decoding too, because an invented word that is a homophone of a real one
    cannot be fixed by biasing."""
    terms, subs = _dictionary()
    for heard, meant in sorted(subs, key=lambda x: -len(x[0])):
        text = re.sub(_bounded(heard), lambda m, r=meant: r, text, flags=re.I)
    for term in terms:
        text = re.sub(_bounded(term), lambda m, r=term: r, text, flags=re.I)
    return text


def _dict_prompt():
    terms, _ = _dictionary()
    seen, parts = set(), []
    for t in terms:
        if t not in seen:
            seen.add(t)
            parts.append(f"{t}. {t}.")     # weighted: each term twice
    return " ".join(parts) or None


class RappCrispyAgent(BasicAgent):
    """Local-first meeting capture, denoise, transcription and notes."""

    def __init__(self):
        self.name = "RappCrispy"
        self.metadata = {
            "name": self.name,
            "description": (
                "Local-first meeting stack. Records a meeting, denoises it with "
                "RNNoise, transcribes it on a local whisper.cpp server and writes "
                "notes via a user-owned hook whose default sends the transcript "
                "to Anthropic. Audio, denoising and transcription never leave "
                "the machine. Actions: doctor, record, denoise, transcribe, notes, "
                "run, list, read, bench, live_status."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["doctor", "record", "denoise", "transcribe",
                                 "notes", "run", "list", "read", "bench",
                                 "live_status"],
                        "description": "What to do. Default 'doctor'.",
                    },
                    "seconds": {
                        "type": "integer",
                        "description": "Recording length for record/run. Required "
                                       "for headless use; there is no ENTER to press.",
                    },
                    "name": {"type": "string", "description": "Label for the meeting folder."},
                    "meeting": {"type": "string", "description": "Meeting id (folder name) for notes/read."},
                    "path": {"type": "string", "description": "WAV path for denoise/transcribe."},
                    "screen": {"type": "boolean", "description": "Also capture screen video."},
                    "notes": {"type": "boolean", "description":
                              "Request provider notes. Default false. Even when "
                              "true, legacy hooks require CRISPY_NOTES_CONSENT=1 "
                              "after reviewing the provider; the example hook "
                              "sends transcripts to Anthropic. Native consent is "
                              "configured separately in the graphical app."},
                },
                "required": [],
            },
        }
        for d in (MEETINGS, MODELS, HOOKS, LOGS):
            os.makedirs(d, exist_ok=True)
        super().__init__(self.name, self.metadata)

    # ------------------------------------------------------------------ helpers
    def _log(self, line):
        try:
            with open(os.path.join(LOGS, "crispy.log"), "a") as fh:
                fh.write(time.strftime("%Y-%m-%dT%H:%M:%SZ ", time.gmtime()) + line + "\n")
        except Exception:
            pass

    def _model_path(self):
        return os.path.join(MODELS, f"{RNN_MODEL}.rnnn")

    def _engine(self):
        if ENGINE == "rnnoise":
            return "rnnoise"
        return "dfn" if os.access(DEEP_FILTER, os.X_OK) else "rnnoise"

    # ------------------------------------------------------------------- doctor
    def _doctor(self):
        ff = _ffmpeg()
        have_ff = os.path.exists(ff)
        filters = _run([ff, "-hide_banner", "-filters"], timeout=60).stdout if have_ff else ""
        idx, mic = _pick_mic()
        models = sorted(f for f in os.listdir(MODELS) if f.endswith(".rnnn")) \
            if os.path.isdir(MODELS) else []
        lines = [
            "RAPP Crispy environment",
            f"  ffmpeg              {'yes' if have_ff else 'MISSING'} ({ff})",
            f"  arnndn (RNNoise)    {'yes' if 'arnndn' in filters else 'MISSING'}",
            f"  capture device      [{idx}] {mic}",
            f"  local ASR :{ASR_PORT}     {'up' if _asr_up() else 'DOWN'}",
            f"  denoise engine      {'DeepFilterNet3 (offline) + RNNoise (live)' if self._engine() == 'dfn' else 'RNNoise only — DFN3 absent, ~14dB weaker on steady noise'}",
            f"  denoise models      {len(models)} {models or '(run install.sh)'}",
            f"  notes hook          {'yes' if os.access(os.path.join(HOOKS, 'notes.sh'), os.X_OK) else 'no'}",
            f"  dictionary          {_dict_path() if os.path.exists(_dict_path()) else 'none'}",
            f"  meetings            {MEETINGS}",
            "",
            "Denoise is local ffmpeg, ASR is localhost, and note-writing runs "
            "the hook at ~/.rappcrispy/hooks/notes.sh — whose default calls "
            "`claude -p`, sending the transcript to Anthropic. "
            "notes go through your own hook.",
        ]
        return "\n".join(lines)

    # ------------------------------------------------------------------- record
    def _record(self, seconds, name, screen):
        if not seconds or int(seconds) <= 0:
            return ("record needs `seconds` when run headlessly — there is no "
                    "keypress to stop it. Example: action=record, seconds=600.")
        seconds = int(seconds)
        idx, mic = _pick_mic()
        stamp = time.strftime("%Y-%m-%d_%H%M%S")
        slug = re.sub(r"[^A-Za-z0-9_-]+", "-", name).strip("-") if name else ""
        d = os.path.join(MEETINGS, stamp + (f"_{slug}" if slug else ""))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "device.txt"), "w") as fh:
            fh.write(mic + "\n")

        sc = None
        if screen:
            sc = subprocess.Popen(["screencapture", "-v", "-V", str(seconds),
                                   "-G", str(idx), os.path.join(d, "screen.mov")],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        p = _run([_ffmpeg(), "-hide_banner", "-loglevel", "error",
                  "-f", "avfoundation", "-i", f":{idx}",
                  "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
                  "-t", str(seconds), "-y", os.path.join(d, "mic.wav")],
                 timeout=seconds + 120)
        if sc:
            try:
                sc.wait(timeout=20)
            except Exception:
                sc.terminate()
        wav = os.path.join(d, "mic.wav")
        if not os.path.exists(wav):
            return f"recording failed: {(p.stderr or '')[:400]}"
        self._log(f"record dir={d} seconds={_wav_seconds(wav)}")
        return d

    # ------------------------------------------------------------------ denoise
    def _denoise(self, src, dst=None):
        dst = dst or (os.path.splitext(src)[0] + ".denoised.wav")
        eng = self._engine()
        t0 = time.time()
        if eng == "dfn":
            work = os.path.join(CRISPY_HOME, ".dfn")
            shutil.rmtree(work, ignore_errors=True)
            os.makedirs(work, exist_ok=True)
            p = _run([DEEP_FILTER, "-o", work, src])
            produced = sorted(f for f in os.listdir(work) if f.endswith(".wav"))
            if p.returncode != 0 or not produced:
                shutil.rmtree(work, ignore_errors=True)
                return None, f"deep-filter failed: {(p.stderr or '')[:300]}"
            # normalise so every downstream stage sees one shape
            n = _run([_ffmpeg(), "-hide_banner", "-loglevel", "error", "-i",
                      os.path.join(work, produced[0]), "-ar", "48000", "-ac", "1",
                      "-c:a", "pcm_s16le", "-y", dst])
            shutil.rmtree(work, ignore_errors=True)
            if n.returncode != 0 or not os.path.exists(dst):
                return None, f"normalise failed: {(n.stderr or '')[:300]}"
        else:
            model = self._model_path()
            if not os.path.exists(model):
                return None, f"denoise model missing: {model}"
            p = _run([_ffmpeg(), "-hide_banner", "-loglevel", "error", "-i", src,
                      "-af", f"arnndn=m={model}", "-ar", "48000", "-ac", "1",
                      "-c:a", "pcm_s16le", "-y", dst])
            if p.returncode != 0 or not os.path.exists(dst):
                return None, f"denoise failed: {(p.stderr or '')[:400]}"
        dur = _wav_seconds(src) or 1.0
        rtf = round((time.time() - t0) / dur, 4)
        self._log(f"denoise src={src} engine={eng} rtf={rtf}")
        return dst, f"denoised -> {dst} (engine={eng}, RTF={rtf})"

    # --------------------------------------------------------------- transcribe
    def _transcribe(self, wav):
        if not _asr_up():
            return None, (f"no local ASR on 127.0.0.1:{ASR_PORT}. Start it:\n"
                          f"  whisper-server -m <ggml-small.en.bin> --host 127.0.0.1 "
                          f"--port {ASR_PORT} -l en")
        work = os.path.join(CRISPY_HOME, ".chunks")
        shutil.rmtree(work, ignore_errors=True)
        os.makedirs(work, exist_ok=True)
        p = _run([_ffmpeg(), "-hide_banner", "-loglevel", "error", "-i", wav,
                  "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le",
                  "-f", "segment", "-segment_time", str(CHUNK_SECONDS),
                  os.path.join(work, "c%04d.wav")])
        chunks = sorted(f for f in os.listdir(work) if f.endswith(".wav"))
        if p.returncode != 0 or not chunks:
            shutil.rmtree(work, ignore_errors=True)
            return None, f"chunking failed: {(p.stderr or '')[:300]}"
        prompt, out = _dict_prompt(), []
        for c in chunks:
            try:
                out.append(_post_wav(os.path.join(work, c), prompt).strip())
            except Exception as exc:
                out.append(f"[chunk {c} failed: {exc}]")
        shutil.rmtree(work, ignore_errors=True)
        text = _apply_dictionary(" ".join(x for x in out if x))
        self._log(f"transcribe wav={wav} chunks={len(chunks)}")
        return text, f"transcribed {len(chunks)} chunk(s)"

    # -------------------------------------------------------------------- notes
    def _notes(self, d, run_hook=False):
        if not os.path.isdir(d):
            return f"no such meeting: {d}"
        src = _meeting_audio(d)
        if not src:
            return f"no audio in {d}"
        tpath = os.path.join(d, "transcript.txt")
        if not (os.path.exists(tpath) and os.path.getsize(tpath) > 2):
            text, msg = self._transcribe(src)
            if text is None:
                return msg
            with open(tpath, "w") as fh:
                fh.write(text)
        with open(tpath, encoding="utf-8", errors="replace") as handle:
            transcript = handle.read()
        words = len(transcript.split())
        if words < 3:
            return f"transcript has {words} words — not enough speech to summarise"
        # The CLI grew --no-notes; the twin is the surface most people actually
        # use, and it had no way to decline at all. Someone asking the agent to
        # record a confidential meeting could not stop the transcript leaving.
        if not run_hook:
            return (f"transcript.txt written ({words} words). Notes SKIPPED at "
                    f"your request — the hook was never called, so the transcript "
                    f"did not leave this machine.")
        hook = os.path.join(HOOKS, "notes.sh")
        if os.environ.get("CRISPY_NOTES_CONSENT") != "1":
            return (f"transcript.txt kept ({words} words). Notes DISABLED: review "
                    f"{hook} and its destination, then explicitly set "
                    "CRISPY_NOTES_CONSENT=1 to authorize that provider.")
        if not os.access(hook, os.X_OK):
            return (f"transcript.txt written ({words} words). No notes hook at "
                    f"{hook}, so no summary. The hook takes a transcript path as "
                    f"$1 and prints markdown — point it at any local model.")
        try:
            p = _run([hook, tpath], timeout=600)
        except subprocess.TimeoutExpired:
            return f"transcript.txt written ({words} words); notes hook timed out"
        if p.returncode != 0 or not (p.stdout or "").strip():
            return (f"transcript.txt written ({words} words); notes hook failed: "
                    f"{(p.stderr or '')[:300]}")
        npath = os.path.join(d, "notes.md")
        if os.path.isfile(npath):
            revisions = os.path.join(d, ".revisions")
            os.makedirs(revisions, exist_ok=True)
            shutil.copy2(npath, os.path.join(revisions, f"notes.{time.time_ns()}.md"))
        with open(npath, "w") as fh:
            fh.write(p.stdout)
        self._log(f"notes dir={d} words={words}")
        return f"{npath}\n\n{p.stdout}"

    # --------------------------------------------------------------------- list
    def _list(self):
        if not os.path.isdir(MEETINGS):
            return "no meetings yet"
        rows = []
        for m in sorted(os.listdir(MEETINGS), reverse=True):
            d = os.path.join(MEETINGS, m)
            if not os.path.isdir(d):
                continue
            rows.append({
                "meeting": m,
                "seconds": _wav_seconds(_meeting_audio(d) or os.path.join(d, "mic.wav")),
                "denoised": os.path.exists(os.path.join(d, "mic.denoised.wav")),
                "transcript": os.path.exists(os.path.join(d, "transcript.txt")),
                "notes": os.path.exists(os.path.join(d, "notes.md")),
                "video": os.path.exists(os.path.join(d, "screen.mov")),
            })
        if not rows:
            return "no meetings yet — try action=run with seconds=60"
        return json.dumps({"meetings_dir": MEETINGS, "count": len(rows),
                           "meetings": rows}, indent=2)

    def _read(self, meeting):
        if not meeting:
            return ("read needs `meeting` — a folder name from action=list, "
                    "e.g. 2026-07-25_132122_screen-proof")
        d = meeting if os.path.isdir(meeting) else os.path.join(MEETINGS, meeting or "")
        if not os.path.isdir(d):
            return f"no such meeting: {meeting}"
        out = [f"# {os.path.basename(d)}"]
        for f, title in (("notes.md", "Notes"), ("transcript.txt", "Transcript")):
            p = os.path.join(d, f)
            if os.path.exists(p):
                out.append(f"\n## {title}\n" + open(p, encoding="utf-8",
                                                    errors="replace").read().strip())
        return "\n".join(out) if len(out) > 1 else f"{d} has no transcript or notes yet"

    # -------------------------------------------------------------------- bench
    def _bench(self):
        """Reproduce the denoise numbers on synthesised fixtures, so the claims in
        the README are checkable on the user's own hardware."""
        ff = _ffmpeg()
        model = self._model_path()
        if not os.path.exists(model):
            return f"denoise model missing: {model}"
        work = os.path.join(CRISPY_HOME, ".bench")
        os.makedirs(work, exist_ok=True)
        speech = os.path.join(work, "speech.wav")
        _run([ff, "-hide_banner", "-loglevel", "error", "-f", "lavfi",
              "-i", "sine=frequency=220:duration=3:sample_rate=48000",
              "-af", "tremolo=f=4:d=0.7", "-ac", "1", "-c:a", "pcm_s16le",
              "-y", speech])

        def mean_db(path, ss, t):
            p = _run([ff, "-hide_banner", "-ss", str(ss), "-t", str(t), "-i", path,
                      "-af", "volumedetect", "-f", "null", "-"], timeout=120)
            m = re.search(r"mean_volume:\s*(-?[\d.]+) dB", p.stderr or "")
            return float(m.group(1)) if m else 0.0

        rows = []
        for kind in ("white", "pink"):
            noisy = os.path.join(work, f"n_{kind}.wav")
            _run([ff, "-hide_banner", "-loglevel", "error", "-f", "lavfi",
                  "-i", f"anoisesrc=r=48000:c={kind}:a=0.05:d=3",
                  "-ac", "1", "-c:a", "pcm_s16le", "-y", noisy])
            den = os.path.join(work, f"d_{kind}.wav")
            t0 = time.time()
            _run([ff, "-hide_banner", "-loglevel", "error", "-i", noisy,
                  "-af", f"arnndn=m={model}", "-ar", "48000", "-ac", "1",
                  "-c:a", "pcm_s16le", "-y", den])
            rtf = round((time.time() - t0) / max(_wav_seconds(noisy), 0.01), 4)
            rows.append({"noise": kind,
                         "in_db": mean_db(noisy, 0, 2.5),
                         "out_db": mean_db(den, 0, 2.5),
                         "reduction_db": round(mean_db(noisy, 0, 2.5) - mean_db(den, 0, 2.5), 1),
                         "rtf": rtf})
        shutil.rmtree(work, ignore_errors=True)
        return json.dumps({
            "model": RNN_MODEL,
            "noise_only_fixtures": rows,
            "note": ("Pure-noise fixtures, so reduction here is the suppressor's "
                     "ceiling. On speech+noise the published figures are white "
                     "-26..-28 dB, pink -15 dB, babble only -3.2 dB. RNNoise "
                     "separates voice from non-voice and babble is voice."),
        }, indent=2)

    # -------------------------------------------------------------- live status
    def _live_status(self):
        """A loopback device is any device presenting BOTH an output and an input,
        so audio written to it reappears as a capture source. Must match what the
        CLI matches — an earlier version only looked for BlackHole and so reported
        "not installed" on a machine that already had a usable loopback."""
        p = _run([_ffmpeg(), "-hide_banner", "-f", "lavfi", "-i", "anullsrc",
                  "-t", "0.05", "-f", "audiotoolbox", "-list_devices", "true", "-"],
                 timeout=60)
        pattern = os.environ.get(
            "LOOPBACK_PATTERN", r"blackhole|loopback|soundflower|teams audio")
        sinks = []
        for line in (p.stderr or "").splitlines():
            m = re.search(r"\[(\d+)\]\s+([^,]+)", line)
            if m and re.search(pattern, m.group(2), re.I):
                sinks.append({"index": int(m.group(1)), "name": m.group(2).strip()})
        pidfile = os.path.join(CRISPY_HOME, "live.pid")
        running = False
        if os.path.exists(pidfile):
            try:
                os.kill(int(open(pidfile).read().strip()), 0)
                running = True
            except Exception:
                running = False
        out = {
            "live_denoise_running": running,
            "loopback_sinks_available": sinks,
            "how_it_works": ("mic -> RNNoise -> a loopback output device your "
                             "meeting app selects as its microphone"),
            "engine_note": ("live denoise is always RNNoise; DeepFilterNet is "
                            "file-to-file with no streaming mode, so it is the "
                            "offline engine only"),
        }
        if sinks:
            out["ready"] = True
            out["start_with"] = "crispy live start"
            out["then_select_as_microphone"] = sinks[0]["name"]
        else:
            out["ready"] = False
            out["needs"] = ("a loopback CoreAudio device. A dedicated one "
                            "(BlackHole) needs an administrator password to "
                            "install; many machines already have one from a "
                            "conferencing app, in which case nothing is needed.")
        return json.dumps(out, indent=2)

    # ------------------------------------------------------------------ perform
    def _native_dispatch(self, action, kwargs):
        if action not in ("doctor", "live_status", "record", "run"):
            return None
        installation = _native_app()
        if not installation:
            return None
        app, binary = installation
        if action in ("doctor", "live_status"):
            response = _run([binary, "--diagnostics-json"], timeout=20)
            if response.returncode != 0:
                return f"native diagnostics failed: {(response.stderr or '')[:400]}"
            json.loads(response.stdout)  # malformed output is an error, never an empty success
            return response.stdout
        url = _native_recording_url(kwargs)
        response = _run(["/usr/bin/open", "-a", app, url], timeout=20)
        if response.returncode != 0:
            return f"could not open native recording controls: {(response.stderr or '')[:400]}"
        return ("Opened RAPP Crispy recording controls. Capture has NOT started. "
                "Review the selected microphone, explicitly choose any screen/window, "
                "then press Record in the app. Notes remain disabled unless approved "
                "and requested there. For existing headless workflows explicitly use "
                "CRISPY_BACKEND=legacy.")

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "doctor").strip().lower()
        try:
            native = self._native_dispatch(action, kwargs)
            if native is not None:
                return native
            if action == "doctor":
                return self._doctor()
            if action == "list":
                return self._list()
            if action == "read":
                return self._read(kwargs.get("meeting"))
            if action == "bench":
                return self._bench()
            if action == "live_status":
                return self._live_status()

            if action == "denoise":
                src = kwargs.get("path")
                if not src or not os.path.exists(src):
                    return ("denoise needs `path` to an existing wav — "
                            "use action=list to find a meeting, then point at "
                            "its mic.wav")
                _, msg = self._denoise(src)
                return msg or "denoise finished but reported nothing"
            if action == "transcribe":
                src = kwargs.get("path")
                if not src or not os.path.exists(src):
                    return "transcribe needs `path` to an existing wav"
                text, msg = self._transcribe(src)
                if text is None:
                    return msg
                # An empty transcript is a real outcome (silence), but returning
                # "" makes /chat answer with nothing, which reads as a hang.
                return text.strip() or f"transcribed {src} — no speech detected"
            if action == "notes":
                m = kwargs.get("meeting")
                if not m:
                    return "notes needs `meeting` (a folder name from action=list)"
                d = m if os.path.isdir(m) else os.path.join(MEETINGS, m)
                return self._notes(d, kwargs.get("notes", False))
            if action == "record":
                d = self._record(kwargs.get("seconds"), kwargs.get("name"),
                                 bool(kwargs.get("screen")))
                return d if not os.path.isdir(d) else f"recorded -> {d}"
            if action == "run":
                d = self._record(kwargs.get("seconds"), kwargs.get("name"),
                                 bool(kwargs.get("screen")))
                if not os.path.isdir(d):
                    return d
                dn, dmsg = self._denoise(os.path.join(d, "mic.wav"),
                                         os.path.join(d, "mic.denoised.wav"))
                return f"{dmsg}\n\n{self._notes(d, kwargs.get('notes', False))}"
            return (f"unknown action '{action}'. Try: doctor, record, denoise, "
                    f"transcribe, notes, run, list, read, bench, live_status")
        except subprocess.TimeoutExpired:
            return f"action '{action}' timed out"
        except Exception as exc:
            return f"action '{action}' failed: {type(exc).__name__}: {exc}"
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
