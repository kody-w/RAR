#!/usr/bin/env python3
"""Snapshot GitHub's server-side release-asset download counts.

Why this is the real download number
------------------------------------
GitHub counts every fetch of a public release asset itself, server-side,
with no token required on either end — the download or the count read.
That is the same property that makes npm's download API meaningful, and
it is the only anonymous, no-infrastructure counter available to us.

Two things this deliberately does NOT do:

* It does not reset on a new release. ``download_count`` is per asset per
  release, so a fresh tag starts its assets at zero. We sum an asset's
  counts across every release it has ever appeared in, which makes the
  published number monotonic and comparable over time.
* It does not stamp a timestamp into the output. Like
  ``scripts/discussion_ratings.py``, the file changes only when the counts
  change — which is what lets the daily workflow skip no-op commits, and
  makes the git history of this file the download time series.

Honest framing for anyone reading the number: it is a FLOOR. The raw
``raw.githubusercontent.com`` URLs stay reachable, so anyone fetching an
agent by its raw path is not counted. npm has the identical hole — a
tarball URL can be curl'd directly — so this is a normal registry caveat,
not a defect. Report it as "release downloads", never as "installs".

Usage
-----
    python scripts/fetch_download_counts.py

    GITHUB_TOKEN=...  raises the API rate limit; works unauthenticated.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from counted_files import COUNTED, agent_file, card_file, is_shelf  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_FILE = REPO_ROOT / "registry.json"
SNAPSHOT_FILE = REPO_ROOT / "state" / "downloads.json"
API_STATS_FILE = REPO_ROOT / "api" / "v1" / "stats" / "downloads.json"

REPO = os.environ.get("RAR_DOWNLOADS_REPO", "kody-w/RAR")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""

SNAPSHOT_SCHEMA = "rar-downloads/1.0"


def warn(msg: str) -> None:
    print(f"[downloads] {msg}", file=sys.stderr)


def api_get(url: str) -> tuple[list, str | None]:
    """GET a paginated API URL. Returns (json, next_url)."""
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "rar-download-stats",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode())
        link = resp.headers.get("Link", "") or ""
    nxt = None
    for part in link.split(","):
        if 'rel="next"' in part:
            nxt = part.split(";")[0].strip().strip("<>")
    return payload, nxt


def fetch_all_releases() -> list[dict]:
    releases: list[dict] = []
    url = f"https://api.github.com/repos/{REPO}/releases?per_page=100"
    while url:
        page, url = api_get(url)
        if not isinstance(page, list):
            raise RuntimeError(f"unexpected API payload: {str(page)[:120]}")
        releases.extend(page)
    for rel in releases:            # the list may leave out files of a big release: ask for all of them
        if len(rel.get("assets") or []) >= 100:
            assets, url = [], f"https://api.github.com/repos/{REPO}/releases/{rel['id']}/assets?per_page=100"
            while url:
                page, url = api_get(url)
                assets.extend(page)
            rel["assets"] = assets
    return releases


def counted_files() -> dict[str, dict[str, str]]:
    """{"agents": {file: name}, "cards": {file: name}}: the file of what RAR lists today (counted_files.py)."""
    agents = json.loads(REGISTRY_FILE.read_text(encoding="utf-8")).get("agents", []) if REGISTRY_FILE.exists() else []
    cards_file = REPO_ROOT / "api" / "v1" / "cards.json"
    cards = json.loads(cards_file.read_text(encoding="utf-8")).get("cards", []) if cards_file.exists() else []
    return {"agents": {f: a["name"] for a in agents for f in [agent_file(a)] if f},
            "cards": {f: c["name"] for c in cards for f in [card_file(c)] if f}}


def asset_to_agent() -> dict[str, str]:
    """Map release-asset filename -> @publisher/slug, from the registry."""
    if not REGISTRY_FILE.exists():
        return {}
    data = json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
    agents = data.get("agents", []) if isinstance(data, dict) else list(data)
    mapping: dict[str, str] = {}
    for a in agents:
        asset, name = a.get("_install_filename"), a.get("name")
        if asset and name:
            mapping[asset] = name
    return mapping


# On 25 December 2026 a check of our own fetched every agent of this release once. Nobody used those, and GitHub can't take a count back.
OWN_CHECKS = {"v2.0.0": 1}

STACK_ASSET_PREFIX = "rar-stack-"  # same rule as stage_release_assets.py


def asset_to_stack() -> dict[str, str]:
    """Map release-asset filename -> stack name, for every stack (staging or
    not), so a stack that graduated keeps the pulls it earned in staging."""
    stacks_dir = REPO_ROOT / "stacks"
    return {f"{STACK_ASSET_PREFIX}{p.parent.name}.zip": p.parent.name
            for p in sorted(stacks_dir.glob("*/pack.json"))}


def build_snapshot(releases: list[dict], mapping: dict[str, str],
                   stack_mapping: dict[str, str] | None = None,
                   files: dict[str, dict[str, str]] | None = None) -> dict:
    """Sum download_count per asset across every release it appears in, and every version of a counted file."""
    files = files or {"agents": {}, "cards": {}}
    by_version = {("_agent.py"): dict(mapping), (".card.html"): {}}      # what stays the same in a file's name -> whose it is
    for kind, end in (("agents", "_agent.py"), ("cards", ".card.html")):
        for f, name in files[kind].items():
            by_version[end][COUNTED.match(f)["stem"] + end] = name
    counted: dict[str, dict[str, dict]] = {"agents": {}, "cards": {}}
    lost = 0
    for rel in releases:
        if not is_shelf(rel.get("tag_name")):
            continue
        for asset in rel.get("assets") or []:
            m = COUNTED.match(asset.get("name") or "")
            n, kind = int(asset.get("download_count") or 0), "agents" if m and m["end"] == "_agent.py" else "cards"
            name = by_version[m["end"]].get(m["stem"] + m["end"]) if m else None
            if not name:
                lost += n
                continue
            row = counted[kind].setdefault(name, {"downloads": 0})
            row["downloads"] += n
            if asset["name"] in files[kind]:
                row["file"] = f"{rel['tag_name']}/{asset['name']}"
    shelves = [r for r in releases if is_shelf(r.get("tag_name"))]
    releases = [r for r in releases if not is_shelf(r.get("tag_name"))]
    per_asset: dict[str, int] = {}
    for rel in releases:
        for asset in rel.get("assets") or []:
            fname = asset.get("name")
            if not fname:
                continue
            ours = OWN_CHECKS.get(rel.get("tag_name"), 0) if fname in mapping else 0
            per_asset[fname] = per_asset.get(fname, 0) + max(0, int(asset.get("download_count") or 0) - ours)

    stack_mapping = stack_mapping or {}
    agents: dict[str, dict] = {}
    stacks: dict[str, dict] = {}
    unmapped = lost
    for fname, count in per_asset.items():
        stack = stack_mapping.get(fname)
        if stack:
            stacks[stack] = {"downloads": count, "asset": fname}
            continue
        name = mapping.get(fname)
        if not name:
            # An asset from an older release whose agent has since been
            # renamed or retired. Counted in the total, not attributed.
            unmapped += count
            continue
        agents[name] = {"downloads": count, "asset": fname}
    for name, row in counted["agents"].items():
        old = agents.get(name, {"downloads": 0})
        agents[name] = {**old, **row, "downloads": old["downloads"] + row["downloads"]}
    cards = counted["cards"]

    return {
        "schema": SNAPSHOT_SCHEMA,
        "repo": REPO,
        "source": "github release asset download_count (server-side, anonymous)",
        "note": ("A floor, not a total: raw.githubusercontent.com fetches are "
                 "not counted. Report as 'release downloads', never 'installs'."),
        # "file" is there only when what RAR lists today is published. A page links to
        # https://github.com/<repo>/releases/download/<file>, and to nothing it doesn't find here.
        "agents": {n: agents[n] for n in sorted(agents)},
        "cards": {n: cards[n] for n in sorted(cards)},
        # Staging stacks, one zip asset each, summed across releases the same
        # way. A stack appears here only once a release has carried its asset,
        # so "absent" means "not counted yet", never "zero pulls".
        "stacks": {n: stacks[n] for n in sorted(stacks)},
        "totals": {
            "downloads": (sum(v["downloads"] for v in agents.values())
                          + sum(v["downloads"] for v in stacks.values())
                          + sum(v["downloads"] for v in cards.values()) + unmapped),
            "card_downloads": sum(v["downloads"] for v in cards.values()),
            "stack_downloads": sum(v["downloads"] for v in stacks.values()),
            "attributed_downloads": sum(v["downloads"] for v in agents.values()),
            "unattributed_downloads": unmapped,
            "assets_published": len(per_asset) + sum(len(r.get("assets") or []) for r in shelves),
            "agents_with_downloads": sum(
                1 for v in agents.values() if v["downloads"] > 0),
        },
    }


def persist(snapshot: dict) -> bool:
    """Write the snapshot. Never replace real counts with an empty result —
    a failed fetch must not erase history."""
    existing = None
    if SNAPSHOT_FILE.exists():
        try:
            existing = json.loads(SNAPSHOT_FILE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            existing = None

    if not snapshot["agents"] and existing and existing.get("agents"):
        warn("no asset counts found; keeping existing snapshot.")
        return False

    # "No assets have ever been released" is NOT "zero downloads". Writing
    # an all-zeros file would publish a real-looking number for a counter
    # that was never wired — the exact failure the reaction tally already
    # has. Stay silent until there is something to count.
    if snapshot["totals"]["assets_published"] == 0 and existing is None:
        warn("no release carries assets yet; not writing a zeroed snapshot. "
             "Cut a release with assets first (see release.yml).")
        return False

    body = json.dumps(snapshot, indent=2) + "\n"
    for target in (SNAPSHOT_FILE, API_STATS_FILE):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body, encoding="utf-8")
    return True


def main() -> int:
    try:
        releases = fetch_all_releases()
    except (OSError, RuntimeError, urllib.error.URLError) as exc:
        # Non-fatal by design, matching refresh-ratings.yml's other steps:
        # an API problem leaves the snapshot untouched rather than failing
        # the run or zeroing real numbers.
        warn(f"release fetch failed ({exc}); snapshot unchanged.")
        return 0

    if not releases:
        warn("repo has no releases yet — nothing to count. "
             "Cut a release with assets first (see release.yml).")
        return 0

    snapshot = build_snapshot(releases, asset_to_agent(), asset_to_stack(), counted_files())
    if persist(snapshot):
        t = snapshot["totals"]
        print(f"[downloads] {t['attributed_downloads']} attributed download(s) "
              f"across {t['assets_published']} asset(s); "
              f"{t['agents_with_downloads']} agent(s) with >0.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
