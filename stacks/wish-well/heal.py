#!/usr/bin/python3
"""The Wish Well's healer, run by OpenRappter's homeostasis every hour in its OS sandbox (docs/homeostasis.md there).

It carries wishes from the phone's iCloud folder to the well's inbox: macOS lets OpenRappter read that folder, and not
a plain background Python. It also watches the well itself, so a stopped well or a wish that gave up is an open issue
in Heal and never silence. In: {"home", "pack", "rooms"}. Out: {"issues", "did"}. No network, no model."""
import json
import os
import sys
import time
from pathlib import Path

QUIET = 3 * 3600   # a well with no turn for this long has stopped (it turns every 15 minutes; a build may take one)


def carry(wishes, inbox):
    """Each wish is written whole to the inbox before it leaves the phone's folder."""
    did = []
    for name in sorted(n for n in os.listdir(wishes) if n.endswith(".json")):
        data = (wishes / name).read_bytes()
        if len(data) > 4096:
            continue   # not a few words: left where it is
        tmp = inbox / (name + ".tmp")
        tmp.write_bytes(data)
        os.replace(tmp, inbox / name)
        (wishes / "filed").mkdir(exist_ok=True)
        os.replace(wishes / name, wishes / "filed" / name)
        did.append("carried a wish from the phone")
    return did


def watch(well, now):
    issues = []
    try:
        last = (well / "heartbeat").stat().st_mtime
        if now - last > QUIET:
            issues.append("the well has not turned for %d hours (launchd com.kody-w.wish-well)" % ((now - last) // 3600))
    except OSError:
        issues.append("the well has never turned (python3 well.py install)")
    try:
        wishes = json.loads((well / "state.json").read_text(encoding="utf-8"))["wishes"]
        issues += [("wish #%s waits for a person: %s" % (w.get("issue"), w["want"]))[:200] for w in wishes.values() if w.get("status") == "stuck"]
        issues += [("wish #%s is broken in RAR: %s" % (w.get("issue"), w["want"]))[:200] for w in wishes.values() if w.get("status") == "broken"]
    except (OSError, ValueError, KeyError):
        pass
    return issues[:20]


def main(given, now=None):
    home = Path(given["home"])
    well = home / ".wish-well"
    wishes = home / "Library/Mobile Documents/iCloud~com~airaptr~raptr/Documents/Wishes"
    out = {"issues": watch(well, now or time.time()), "did": []}
    try:
        if wishes.exists():
            out["did"] = carry(wishes, well / "inbox")[:32]
    except OSError as e:
        out["issues"].append("could not carry wishes from the phone's folder: %s" % (e.strerror or type(e).__name__))
    return out


if __name__ == "__main__":
    print(json.dumps(main(json.loads(sys.stdin.read()))))
