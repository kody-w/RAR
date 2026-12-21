"""heal.py: the herd's healer. OpenRappter's homeostasis runs it (Heal, hourly and on any open issue) in its sandbox,
as the herd's pack index names it ("tend"): one JSON object in, one JSON object out, nothing else on stdout.

  in:  {"home": "<the person's home folder>", "pack": "buddy-herd", "rooms": {"<world>": "<room folder>"}}
  out: {"issues": ["..."], "did": ["..."]}

For every room: its buddy's rapp/1 stream must verify, and it must have its own RAR card (made if missing). A room
whose buddy arrives on its card (the Ghost) is refreshed from a new card when its stream in the Brainstem moved on.
When anything changed, the phone's copy of the herd is written again. It mends only what it can prove; anything else
is an issue, which waits in Heal until a later pass finds it mended. It never deletes, never rewrites a stream.
"""
import contextlib
import json
import os
import sys


def heal(rooms):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import worlds
    issues, did = [], []
    for role, h in sorted(rooms.items()):
        if not os.path.isdir(h):
            issues.append("%s: its room is missing" % role)
            continue
        os.environ["BUDDY_HOME"] = h
        try:
            import frames
            if not os.path.isfile(os.path.join(h, "buddy.json")):
                issues.append("%s: it has no buddy" % role)
                continue
            had = any(f.endswith(".card.html") for f in os.listdir(h))
            worlds.rar(h)                                            # its own rappid, stream and card
            if not had:
                did.append("%s: made its card" % role)
            ok, why = frames.verify()
            if not ok:
                issues.append("%s: its stream does not verify (%s)" % (role, why[:120]))
        except Exception as e:
            issues.append("%s: %s" % (role, str(e)[:160]))
        finally:
            os.environ.pop("BUDDY_HOME", None)
    try:
        for role, what in worlds.carry_rars().items():
            if what == "arrived":
                did.append("%s: arrived again on a new card" % role)
            elif what != "same":
                issues.append("%s: %s" % (role, what))
    except Exception as e:
        issues.append("carrying: %s" % str(e)[:160])
    try:
        sent = worlds.send_rars()                                   # the phone's eggs, mended when missing or stale
        if sent:
            did.append("phone: sent %s" % ", ".join(sent))
    except Exception as e:
        issues.append("phone eggs: %s" % str(e)[:160])
    if did:
        said = worlds.sync_phone()
        if "skipped" in said or "exit" in said:
            issues.append("phone: %s" % said[:160])
        else:
            did.append("phone: the herd was sent again")
    return {"issues": issues, "did": did}


def main():
    raw = sys.stdin.read() if not sys.stdin.isatty() else ""
    inp = json.loads(raw or "{}")
    if inp.get("home"):
        os.environ["HOME"] = inp["home"]                              # the sandbox runs us with a scratch HOME
    with contextlib.redirect_stdout(sys.stderr):                       # stdout carries only the answer
        if inp.get("rooms"):
            out = heal(inp["rooms"])
        else:
            sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            import worlds
            out = heal({r: os.path.join(worlds.or_root(), "homes", g) for r, g in worlds.all_rooms().items()})
    sys.stdout.write(json.dumps(out) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
