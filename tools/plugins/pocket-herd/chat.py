#!/usr/bin/env python3
"""One chat's buddy, for the Claude Code plugin (hooks/register.tsx): the same buddy_herd_agent.py every Brainstem and
phone loads, given a home of its own per chat. In: {"chat": <session id>, "do": ..., ...} on stdin. Out: one JSON object.

  look    hatch it if this chat has none; its card and what it is
  ask     the person's words, as on any device ("pet my buddy", "what does my buddy remember")
  turns   its soul too, for a voice that is about to answer as it
  keep    {said, answer}: a talk a model voiced, kept in the buddy's own rapp/1 stream

Every answer carries its card and its last turns. Everything stays in ~/.brainstem/buddy-herd/chats/<session id>/ (BUDDY_CHATS names another folder)."""
import json
import os
import re
import sys
from pathlib import Path


def main(given):
    chat = str(given.get("chat") or "")
    if not re.fullmatch(r"[A-Za-z0-9-]{8,64}", chat):
        raise ValueError("no chat named")
    root = Path(os.environ.get("BUDDY_CHATS") or Path.home() / ".brainstem/buddy-herd/chats")
    os.environ["RAPPLEOS_HERD"] = str(root / chat)       # this chat's own herd, and no other's
    os.environ["HERD_PLACE"] = "in this chat"
    os.environ.pop("HERD_RARS", None)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import buddy_herd_agent as herd
    born = herd.hatch_here()
    b = next(x for x in herd.herd() if x["world"] == herd.HERE)
    out = {"name": b["name"], "rarity": b["card"]["rarity"], "stats": b["card"]["stats"], "born": bool(born),
           "rappid": (b["room"] / "rappid.txt").read_text().strip()}
    do = given.get("do") or "look"
    if do == "ask":
        out["said"] = herd.run(str(given.get("words") or ""))
    elif do == "turns":
        out["soul"] = (b["room"] / "soul.md").read_text(encoding="utf-8")
    elif do == "keep":
        herd.append(b, {"role": "user", "content": str(given["said"])[:2000], "speaker": "person", "on": "claude-code"})
        herd.append(b, {"role": "assistant", "content": str(given["answer"])[:2000], "speaker": b["name"], "voice": "model"})
        out["said"] = "%s: %s" % (b["name"], given["answer"])
    else:
        out["said"] = herd.run("what is my buddy like")
    out["turns"] = ["%s: %s" % (who, what) for _, who, what in herd.turns(b, 12)]
    return out


if __name__ == "__main__":
    try:
        print(json.dumps(main(json.loads(sys.stdin.read())), ensure_ascii=False))
    except Exception as e:
        print(json.dumps({"error": str(e)[:200]}))
