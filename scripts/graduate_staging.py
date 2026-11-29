#!/usr/bin/env python3
"""Soft graduation for staging stacks: print the plan, change nothing by default.

The rule (CONTRIBUTING.md "Leaving Staging"):

* staging + pulled 2 or more times from the staging release -> graduates
  (``maturity: production`` + ``graduated: {since, reason}``);
* staging + first published 30 or more days ago + 0 pulls -> retired and kept
  (``status: retired`` + ``retired: {since, reason, replacement: null}``);
* anything else stays.

Pulls come from ``api/v1/stats/downloads.json`` -> ``stacks`` (written by
``scripts/fetch_download_counts.py``, summed across every release). A stack
with no entry there has never been carried by a release, so its pulls are
unknown, not zero: it is never retired on that basis.

Caveats: the count is anonymous, so the maintainers' own test pulls count;
and per-release counters restart at zero, which the harvest handles by summing
an asset across all releases it appeared in.

Usage
-----
    python scripts/graduate_staging.py            # print the plan
    python scripts/graduate_staging.py --write    # edit pack.json files only
    python scripts/graduate_staging.py --today 2026-12-27
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STACKS_DIR = REPO_ROOT / "stacks"
DOWNLOADS_FILE = REPO_ROOT / "api" / "v1" / "stats" / "downloads.json"

GRADUATE_AT = 2
RETIRE_AFTER_DAYS = 30


def decide(pack: dict, pulls: int | None, first_published: date | None,
           today: date) -> tuple[str, str]:
    """Return (action, reason); action is 'graduate', 'retire' or 'stay'.

    Pure: no files, no clock, no network.
    """
    if pack.get("status") == "retired":
        return "stay", "already retired"
    if pack.get("maturity") != "staging":
        return "stay", "not in staging"
    if pulls is None:
        return "stay", "not counted yet (no release has carried its asset)"
    if pulls >= GRADUATE_AT:
        return "graduate", f"pulled {pulls} times from the staging release"
    if (pulls == 0 and first_published is not None
            and today - first_published >= timedelta(days=RETIRE_AFTER_DAYS)):
        return "retire", f"{RETIRE_AFTER_DAYS} days in staging with no pull"
    return "stay", f"{pulls} pull(s) so far"


def apply(pack: dict, action: str, reason: str, today: date) -> dict:
    """Return a copy of pack with the leaving-staging record added."""
    out = dict(pack)
    since = today.isoformat()
    if action == "graduate":
        out["maturity"] = "production"
        out["graduated"] = {"since": since, "reason": reason}
    elif action == "retire":
        out["status"] = "retired"
        out["retired"] = {"since": since, "reason": reason, "replacement": None}
    return out


def first_published(pack_path: Path) -> date | None:
    """Date the pack.json was first added, from git history."""
    try:
        out = subprocess.run(
            ["git", "log", "--diff-filter=A", "--follow", "--format=%as", "--",
             str(pack_path.relative_to(REPO_ROOT))],
            cwd=REPO_ROOT, capture_output=True, text=True, check=True,
        ).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return None
    return date.fromisoformat(out[-1]) if out else None


def load_pulls() -> dict[str, int]:
    try:
        data = json.loads(DOWNLOADS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {name: int(v.get("downloads") or 0)
            for name, v in (data.get("stacks") or {}).items()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--write", action="store_true",
                    help="edit pack.json files (never deletes anything)")
    ap.add_argument("--today", help="YYYY-MM-DD (default: today, UTC)")
    args = ap.parse_args(argv)
    today = date.fromisoformat(args.today) if args.today else date.today()

    pulls = load_pulls()
    changed = 0
    for pack_path in sorted(STACKS_DIR.glob("*/pack.json")):
        pack = json.loads(pack_path.read_text(encoding="utf-8"))
        if pack.get("maturity") != "staging" or pack.get("status") == "retired":
            continue
        name = pack_path.parent.name
        first = first_published(pack_path)
        action, reason = decide(pack, pulls.get(name), first, today)
        review = (first + timedelta(days=RETIRE_AFTER_DAYS)).isoformat() if first else "?"
        verb = {"graduate": "would graduate", "retire": "would retire (kept)",
                "stay": "stays"}[action]
        print(f"{name}: {verb} - {reason} (first published {first or '?'}, "
              f"30-day review {review})")
        if args.write and action != "stay":
            pack_path.write_text(
                json.dumps(apply(pack, action, reason, today), indent=2,
                           ensure_ascii=False) + "\n", encoding="utf-8")
            changed += 1
    if args.write:
        print(f"[graduate] edited {changed} pack.json file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
