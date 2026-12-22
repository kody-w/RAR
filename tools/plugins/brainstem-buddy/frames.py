#!/usr/bin/env python3
"""frames.py: the buddy lives in rapp/1. Its life is one append-only frame stream, built and checked with the
reference rapp.py that RAR already carries (cards/vendor/rapp-1/rapp.py, byte-for-byte kody-w/rapp-1).

  identity   a rappid minted once for this buddy (keyless, rapp/1 §6.2), kept in buddy-rappid.txt
  stream     the buddy's memory stream: <rappid>:<instance> (default instance: this device, "mac")
  kinds      only rapp/1's registered memory kinds; nothing new is invented:
               memory.save        {what: "card", card}: the buddy's card as it is now (its traits, as shown)
               memory.save        {what: "record", host, path, sha256, record}: another host's record of a buddy,
                                  carried verbatim (e.g. Claude Code's buddies.json)
               memory.chat-turn   {role: "assistant", content, speaker, voice}: a line the buddy said, and whose voice
                                  wrote it
               memory.chat-turn   {role: "user", content, speaker, from, observed}: a line it heard from its twin
             (role uses the /chat wire's own values, rapp/1 §8)
  file       buddy-frames.jsonl next to buddy.json. It is the person's own data and never leaves the machine
             unless they carry it (an egg, the vault).
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_RAPP = os.path.join(os.path.expanduser(os.environ.get("RAR_ROOT") or "~/src/RAR"), "cards", "vendor", "rapp-1")
if _RAPP not in sys.path:
    sys.path.insert(0, _RAPP)
import rapp as R  # noqa: E402

OWNER = os.environ.get("BUDDY_OWNER", "kody-w")
INSTANCE = os.environ.get("BUDDY_INSTANCE", "mac")
KINDS = ("memory.save", "memory.chat-turn")       # registered rapp/1 kinds (anchor/orient.json)
# what the buddy writes, in rapp/1's own words
AS = {"buddy.card": ("memory.save", lambda p: dict({"what": "card"}, **p)),
      "buddy.record": ("memory.save", lambda p: dict({"what": "record"}, **p)),
      "buddy.said": ("memory.chat-turn", lambda p: {"role": "assistant", "content": p["line"], "speaker": p["speaker"],
                                                    "voice": p["voice"]}),
      "buddy.heard": ("memory.chat-turn", lambda p: {"role": "user", "content": p["line"], "speaker": p["speaker"],
                                                     "from": p["from"], "observed": p["observed"]})}


def _home():
    sys.path.insert(0, HERE)
    import buddy
    return buddy.home()


def stream_path():
    return os.path.join(_home(), "buddy-frames.jsonl")


def rappid(slug="buddy"):
    """Minted once, then read forever (rapp/1 §6.2: never derived from a name or content)."""
    p = os.path.join(_home(), "buddy-rappid.txt")
    try:
        with open(p) as f:
            r = f.read().strip()
        if R.rappid_valid(r):
            return r
    except OSError:
        pass
    r = R.mint_rappid(OWNER, slug)
    os.makedirs(_home(), exist_ok=True)
    with open(p, "w") as f:
        f.write(r + "\n")
    return r


def stream_id():
    try:
        sys.path.insert(0, HERE)
        import buddy
        import re
        name = ((buddy.load().get("buddy") or {}).get("name") or "buddy").lower()
        slug = re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", name)).strip("-") or "buddy"
    except Exception:
        slug = "buddy"
    return rappid(slug) + ":" + INSTANCE


def utc_now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.") + \
        "%03dZ" % (datetime.datetime.now(datetime.timezone.utc).microsecond // 1000)


def frames():
    try:
        with open(stream_path(), "rb") as f:
            return [R._strict_json(line) for line in f.read().splitlines() if line.strip()]
    except OSError:
        return []


def _clean(v):
    """rapp/1 §4: payload names must be NFC lclabel-safe strings; JSON floats round-trip. Strings stay verbatim."""
    if isinstance(v, dict):
        return {str(k): _clean(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_clean(x) for x in v]
    return v


def append(kind, payload):
    """Build the next frame with rapp.py, verify it against the head, then append it. Refuses, never repairs."""
    if kind not in AS:
        raise ValueError("unknown buddy event %r" % kind)
    kind, shape = AS[kind]
    payload = shape(payload)
    chain = frames()
    head = chain[-1] if chain else None
    sid = head["stream_id"] if head else stream_id()
    utc = utc_now()
    if head and utc < head["utc"]:
        utc = head["utc"]                                       # §7.4: UTC never regresses
    frame = R.build_frame(kind, sid, len(chain), utc, _clean(payload), head["payload_hash"] if head else None)
    ok, step, why = R.verify_frame(frame, head=head, stream_id_of_record=sid)
    if not ok:
        raise ValueError("rapp/1 refused the frame at step %s: %s" % (step, why))
    with open(stream_path(), "a") as f:
        f.write(json.dumps(frame, ensure_ascii=False, separators=(",", ":")) + "\n")
    if kind == "memory.chat-turn":
        try:
            chat_file()
        except Exception:
            pass
    return frame


def verify():
    """Walk the whole stream with the rapp/1 §7.5 consumer checklist."""
    chain = frames()
    head = None
    for i, fr in enumerate(chain):
        ok, step, why = R.verify_frame(fr, head=head, stream_id_of_record=chain[0]["stream_id"])
        if not ok:
            return False, "frame %d: step %s: %s" % (i, step, why)
        if fr["kind"] not in KINDS:
            return False, "frame %d: kind %s is not a registered memory kind" % (i, fr["kind"])
        head = fr
    return True, "%d frames ok on %s" % (len(chain), chain[0]["stream_id"] if chain else "(empty)")


def card_payload(b):
    keep = ("name", "species", "rarity", "eye", "shiny", "stats", "hatched", "season", "xp", "origin")
    return {"card": {k: b[k] for k in keep if k in b}}


# ---------------------------------------------------------------- suck: another host's buddy, carried as frames

CLAUDE_RECORD = os.path.expanduser("~/.claude/cc-plugin-buddy/buddies.json")


def suck_claude(path=CLAUDE_RECORD):
    """Carry Claude Code's buddy record into the stream exactly as stored: static data, the person's own.
    Nothing is decoded or derived from it (its traits come from the card the person sees, never from the seed)."""
    with open(path, "rb") as f:
        raw = f.read()
    record = R._strict_json(raw)
    import hashlib
    return append("buddy.record", {
        "host": "claude-code",
        "path": "~/.claude/cc-plugin-buddy/buddies.json",
        "sha256": hashlib.sha256(raw).hexdigest(),
        "record": record,
    })


def sync(b=None, path=CLAUDE_RECORD):
    """Keep the twins in step and the buddy healthy. Idempotent: run it every session.
    - Claude Code's record: carried again only when its bytes changed (a new hatch, a new season).
    - The card: a new buddy.card frame only when the buddy's card differs from the newest one in the stream.
    - Health: the whole stream walks the rapp/1 checklist.
    Returns {"record": "new"|"same"|"absent", "card": "new"|"same"|"none", "ok": bool, "why": str}."""
    import hashlib
    out = {"record": "absent", "card": "none"}
    chain = frames()
    last = {}
    for f in chain:
        if f["kind"] == "memory.save":
            last["buddy." + f["payload"].get("what", "")] = f
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
        if (last.get("buddy.record") or {}).get("payload", {}).get("sha256") == hashlib.sha256(raw).hexdigest():
            out["record"] = "same"
        else:
            suck_claude(path)
            out["record"] = "new"
    except OSError:
        pass
    if b:
        now = card_payload(b)
        c = R.canonical(_clean(now))
        mine = R._strict_json(c if isinstance(c, bytes) else c.encode())
        if (last.get("buddy.card") or {}).get("payload", {}).get("card") == mine["card"]:
            out["card"] = "same"
        else:
            append("buddy.card", now)
            out["card"] = "new"
    out["ok"], out["why"] = verify()
    return out


def said(b, line, voice="canned"):
    """A line the buddy said. Never raises: a buddy that cannot write still speaks."""
    if line:
        try:
            append("buddy.said", {"line": line[:200], "speaker": b.get("name"), "voice": voice})
        except Exception:
            pass


def heard(b, line, host="claude-code", observed="typed"):
    """A line its twin said, as observed from outside (typed in by the person, or read off the screen)."""
    if line:
        try:
            append("buddy.heard", {"line": line[:200], "speaker": b.get("name"), "from": {"host": host},
                                   "observed": observed})
        except Exception:
            pass


def turns(since=-1):
    """The buddy's conversation: its chat-turn frames after seq `since`."""
    return [f for f in frames() if f["kind"] == "memory.chat-turn" and f["seq"] > since]


def chat_file():
    """The twins' conversation as an ordinary Brainstem chat (kept/chats/kept/), rendered from the stream, so it can
    be read like any chat. Roles follow the /chat wire from our buddy's side: Claude Code's twin speaks in (user),
    ours answers (assistant). Rewritten whole each time: the stream is the record, this is a view of it."""
    import uuid
    ts = turns()
    if not ts:
        return None
    rid = frames()[0]["stream_id"]
    name = next((t["payload"].get("speaker") for t in ts if t["payload"].get("speaker")), "Buddy")
    doc = {
        "session_id": str(uuid.uuid5(uuid.NAMESPACE_URL, rid + "#twins")),
        "source": "brainstem-buddy",
        "started": ts[0]["utc"],
        "title": "Twins: %s and %s (Claude Code)" % (name, name),
        "turns": [{"role": t["payload"]["role"], "content": t["payload"]["content"], "timestamp": t["utc"],
                   "speaker": ("%s (Claude Code)" % name) if t["payload"]["role"] == "user" else "%s (Brainstem)" % name,
                   "observed": t["payload"].get("observed"), "frame": t["frame_hash"]} for t in ts],
        "updated_at": ts[-1]["utc"],
        "rapp": {"stream_id": rid, "head": frames()[-1]["frame_hash"]},
    }
    for t in doc["turns"]:
        if t["observed"] is None:
            del t["observed"]
    folder = os.path.join(_home(), "kept", "chats", "kept")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "Twins - %s (%s).json" % (name, rid.split(":")[2][:8]))
    with open(path, "w") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
    return path
