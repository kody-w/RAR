#!/usr/bin/env python3
"""The parts of a product that only its owner changes, held by a program. It doesn't matter which AI, or who, made the change.

scripts/locked_parts.json lists the parts, each with a fingerprint and what the owner wants it to be. A change to one of them needs the
owner's yes: the label "owner-said-yes" on its pull request. Without it the pull request is red, and the site isn't published.

  python scripts/check_locked_parts.py                    does every locked part still match its fingerprint?
  python scripts/check_locked_parts.py --pull-request 12  and, if the list itself changed, does that pull request carry the label?
  python scripts/check_locked_parts.py --site             and did the last change to the list on main come with the label?
  python scripts/check_locked_parts.py --write            new fingerprints, AFTER the owner said yes

For another repository: copy this file, the list, AGENTS.md and .github/workflows/locked-parts.yml, name that product's own parts,
make the label, and run the --site line before whatever publishes it. It needs Python and nothing else.

What it can't do: an AI that works with the owner's own account can put the label on by itself. That is then a lie on the record,
with a name and a date, and no longer a slip that nobody notices for a month."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIST = "scripts/locked_parts.json"
LABEL = "owner-said-yes"
STOP = f"""
STOP. This is the front of the product, and only its owner changes it.
  1. Did the owner ask for this change, in their own words? If not, take it out. That is the usual answer.
  2. If you think it is needed, ask them ONE plain question and wait.
  3. After their yes: write what they said yes to in {LIST}, in plain words, run this with --write, and label the pull request "{LABEL}".
     If it is merged already: label it, then run the workflow Deploy Site by hand.
Never put the label on without that yes. AGENTS.md says why."""


class Words(HTMLParser):
    """What a person reads or presses on a page. How it is made may change freely."""
    def __init__(self):
        super().__init__()
        self.said, self.quiet = [], 0

    def handle_starttag(self, tag, attrs):
        self.quiet += tag in ("script", "style")
        self.said += [f"({tag} is hidden)" for k, v in attrs if k == "hidden"]
        self.said += [v.strip() for k, v in attrs if k in ("placeholder", "href") and v and tag in ("a", "input")]

    def handle_endtag(self, tag):
        self.quiet -= tag in ("script", "style")

    def handle_data(self, data):
        if not self.quiet and data.strip():
            self.said.append(" ".join(data.split()))


def part(p, root=ROOT):
    """The text of one locked part, or None when it can't be found: then somebody moved it, and that counts as a change."""
    f = Path(root) / p["file"]
    if not f.is_file():
        return None
    t = f.read_text(encoding="utf-8").replace("\r\n", "\n")
    if "from" in p:
        if t.count(p["from"]) != 1:
            return None
        t = t[t.index(p["from"]):]
        end = t.find(p["to"], len(p["from"]))
        if end < 0:
            return None
        t = t[:end]
    if p.get("words"):
        w = Words()
        w.feed(t)
        w.close()
        t = " ".join(w.said)
    if "lines" in p:   # only the lines that speak of these things, wherever they stand
        t = "\n".join(x.strip() for x in t.splitlines() if re.search(p["lines"], x))
    return t


def mark(p, root=ROOT):
    t = part(p, root)
    return None if t is None else hashlib.sha256(t.encode("utf-8")).hexdigest()


def changed(parts, root=ROOT):
    return [p for p in parts if mark(p, root) != p["sha256"]]


def ask_github(path):
    """GitHub's answer. It tries three times; no answer is an error, never a yes."""
    head = {"Accept": "application/vnd.github+json", "User-Agent": "locked-parts"}
    if os.environ.get("GH_TOKEN"):
        head["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    url = f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/{path}"
    for i in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=20))
        except OSError as e:
            last = e
            time.sleep(5 * i)
    raise SystemExit(f"GitHub didn't say whether the owner said yes ({last}). Run it again.")


def has_label(pull):
    return LABEL in [x["name"] for x in pull.get("labels", [])]


def yes_for_main():
    """The pull request that last changed the list on main carries the label."""
    last = ask_github(f"commits?sha=main&path={LIST}&per_page=1")
    return bool(last) and any(has_label(p) for p in ask_github(f"commits/{last[0]['sha']}/pulls"))


def list_changed(base="origin/main"):
    """Compared with where the branch began, or an older branch would answer for what main has changed since."""
    start = subprocess.run(["git", "merge-base", base, "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    old = subprocess.run(["git", "show", f"{start}:{LIST}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    return old.returncode != 0 or json.loads(old.stdout) != json.loads((ROOT / LIST).read_text(encoding="utf-8"))


def main(args):
    where = ROOT / LIST
    held = json.loads(where.read_text(encoding="utf-8"))
    if "--write" in args:
        for p in held["parts"]:
            p["sha256"] = mark(p) or sys.exit(f"Can't find: {p['what']} ({p['file']})")
        where.write_text(json.dumps(held, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{len(held['parts'])} fingerprints written. Only right if the owner said yes.")
        return 0
    bad = [f"{p['what']} ({p['file']}) was changed. What the owner wants, since {p['on']}: {p['owner_wants']}" for p in changed(held["parts"])]
    if not bad and "--pull-request" in args and list_changed():
        if not has_label(ask_github(f"pulls/{int(args[args.index('--pull-request') + 1])}")):
            bad.append(f"The list of locked parts changed, and this pull request doesn't carry the label {LABEL}.")
    if not bad and "--site" in args and not yes_for_main():
        bad.append(f"The list of locked parts changed on main without the label {LABEL}.")
    if bad:
        print("\n".join(bad) + "\n" + STOP)
        return 1
    print(f"OK: {len(held['parts'])} locked parts are as the owner left them.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
