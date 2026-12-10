#!/usr/bin/env python3
"""rar_resolve.py: the resolving rule, as data and as one small function.

The rule. A name someone types always resolves to exactly one file, or to a plain refusal:

  1. "@publisher/slug" (or a bare "slug", or a display name) that names one live entry
     -> api/v1/agent/<publisher>__<slug>.py
  2. "<name> @vN" -> the published bytes of that version under versions/ (N may be "2" for
     the newest 2.x, or an exact "2.1.0"). Versions come from notarized receipts.
  3. an old name (an alias) -> its target, with the note "this is now X".
  4. an unknown name -> refused ("not found").
  5. a bare slug or display name shared by two entries -> refused ("ambiguous"), with the
     full names to pick from. The rule never guesses.

build_index() turns registry.json (+ receipts, + aliases) into the index that ships as
api/v1/resolve.json. resolve() reads only that index, so a browser, a Brainstem or
OpenRappter can apply the same rule with no code from this repo.

entry_fields() and check_entries() give every entry the shared fields a browser lists
without opening code (name, one line, status, version, platforms, safety notes) and check
the pattern. Missing fields are listed, never filled in.

Standard library only.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = "rar-resolve/1.0"
SHARED_FIELDS = ("name", "one_line", "status", "version", "platforms", "safety_notes")
ONE_LINE_MAX = 200


def agent_id(name: str) -> str:
    return name.lstrip("@").replace("/", "__")


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "").strip().lower())


# ── shared fields ───────────────────────────────────────────────────────────

def safety_notes(agent: dict) -> list[str]:
    """Plain notes from what the build already scans and declares. Never guessed."""
    notes = []
    for env in agent.get("requires_env") or []:
        notes.append(f"needs the setting {env}")
    caps = set(agent.get("_capabilities") or [])
    if caps & {"exec", "compile_exec", "eval"}:
        notes.append("runs code it builds at run time")
    if "dynamic_import" in caps:
        notes.append("loads other code at run time")
    for pre in agent.get("external_prereqs") or []:
        notes.append(f"needs {pre}")
    return notes


def entry_fields(agent: dict, status: str = "current") -> dict:
    """The shared fields for one registry entry, plus `missing` (what the manifest lacks)."""
    desc = agent.get("description")
    platforms = agent.get("platforms")
    fields = {
        "name": agent.get("name") or None,
        "one_line": desc if isinstance(desc, str) and desc.strip() else None,
        "status": agent.get("status") or status,
        "version": agent.get("version") or None,
        "platforms": list(platforms) if isinstance(platforms, list) and platforms else None,
        "safety_notes": safety_notes(agent),
    }
    missing = [k for k in SHARED_FIELDS if fields[k] is None]
    problems = []
    one = fields["one_line"]
    if one and ("\n" in one.strip() or len(one) > ONE_LINE_MAX):
        problems.append(f"one_line is not one line (over {ONE_LINE_MAX} characters or several lines)")
    fields["missing"] = missing
    fields["problems"] = problems
    return fields


# ── the index ───────────────────────────────────────────────────────────────

def _receipt_versions(receipts_dir: Path) -> dict[str, dict[str, set]]:
    """agent name -> version -> {digest} from notarized receipts."""
    out: dict[str, dict[str, set]] = {}
    if not receipts_dir.is_dir():
        return out
    for f in receipts_dir.glob("*.json"):
        try:
            r = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        name, ver = r.get("agent"), r.get("version") or (r.get("manifest") or {}).get("version")
        digest = (r.get("artifact") or {}).get("digest")
        if name and ver and digest and r.get("status") in (None, "notarized"):
            out.setdefault(name, {}).setdefault(ver, set()).add(digest)
    return out


def _version_file(name: str, digest: str, root: Path) -> str | None:
    pub, slug = name.split("/", 1)
    folder = root / "versions" / pub / f"{slug}"
    for cand in (folder / f"{digest[:12]}.py", folder / f"{digest[:12]}.py.card"):
        if cand.exists():
            return cand.relative_to(root).as_posix()
    return None


def build_index(registry: dict, root: Path = ROOT, aliases_doc: dict | None = None,
                receipts_dir: Path | None = None, pokedex_dir: Path | None = None) -> dict:
    agents = [a for a in registry.get("agents", []) if isinstance(a, dict) and a.get("name")]
    receipts_dir = receipts_dir or root / "state" / "receipts"
    pokedex_dir = pokedex_dir or root / "api" / "v1" / "agent"
    names: dict[str, dict] = {}
    duplicates: list[str] = []
    keys: dict[str, set] = {}
    for a in agents:
        n = a["name"]
        if n in names:
            duplicates.append(n)
        file = f"api/v1/agent/{agent_id(n)}.py"
        names[n] = {"file": file if (root / file).exists() else None, "version": a.get("version")}
        for k in (n.split("/")[-1], a.get("display_name")):
            if k:
                keys.setdefault(_norm(k), set()).add(n)
    bare = {k: sorted(v) for k, v in sorted(keys.items()) if _norm(k) not in {_norm(x) for x in names}}

    versions = {}
    by_receipt = _receipt_versions(receipts_dir)
    for n in names:
        vs = {}
        for ver, digests in sorted(by_receipt.get(n, {}).items()):
            files = sorted({f for d in digests if (f := _version_file(n, d, root))})
            if files:
                vs[ver] = files if len(files) > 1 else files[0]
        cur = next((a.get("_version") for a in agents if a["name"] == n), None) or {}
        cv = names[n]["version"]
        if cv and cv not in vs and cur.get("path") and (root / cur["path"]).exists():
            vs[cv] = cur["path"]
        if vs:
            versions[n] = vs

    aliases: dict[str, dict] = {}

    def add_alias(old: str, target: str, kind: str, note: str | None = None):
        if old in names or old == target:
            return
        prev = aliases.get(old)
        if prev and prev["target"] != target:
            prev["target"] = None
            prev["note"] = f"ambiguous alias: points at {prev.get('was')} and {target}"
            return
        aliases[old] = {"target": target, "kind": kind, "was": target,
                        "note": note or f"this is now {target}"}

    # old identities served by the per-agent API (rappid migrations)
    if pokedex_dir.is_dir():
        for f in sorted(pokedex_dir.glob("*.json")):
            try:
                d = json.loads(f.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            tgt = d.get("rar_name")
            if tgt in names:
                for old in d.get("_migrated_from_all") or []:
                    add_alias(old, tgt, "rappid")
    # manifest supersedes
    for a in agents:
        for old in a.get("supersedes") or []:
            add_alias(old, a["name"], "supersedes")
    # superseded publishers whose entries moved to a channel namespace
    for rule in (registry.get("superseded") or {}).get("rules", []):
        ns, pub = rule.get("channel_namespace"), rule.get("publisher")
        if ns and pub:
            for n in names:
                if n.startswith(ns + "/"):
                    add_alias(f"{pub}/{n.split('/', 1)[1]}", n, "channel")
    # store-level aliases (aliases.json): resolve only when they name one pack file
    packs = {p.get("name"): p for p in registry.get("stack_packs", []) if isinstance(p, dict)}
    for old, info in ((aliases_doc or {}).get("aliases") or {}).items():
        m = re.match(r"alias of RAR pack '([^']+)'", str(info.get("status", "")))
        if m and m.group(1) in packs and (root / "stacks" / m.group(1) / "pack.json").exists():
            aliases[old] = {"target": f"pack:{m.group(1)}", "kind": "store",
                            "file": f"stacks/{m.group(1)}/pack.json",
                            "note": f"this is now RAR pack '{m.group(1)}'"}
        else:
            aliases[old] = {"target": None, "kind": "store",
                            "note": f"{info.get('status', 'alias')}: not one file, so it does not resolve"}
    for v in aliases.values():
        v.pop("was", None)

    retired = {}
    for t in (registry.get("lifecycle") or {}).get("tombstones", []):
        if t.get("agent") and t["agent"] not in names:
            retired[t["agent"]] = {"status": t.get("status", "retired"),
                                   "file": t.get("canonical_path")}

    return {
        "schema": SCHEMA,
        "rule": [
            "a full name, bare slug or display name naming one entry -> names[...].file",
            "<name> @vN -> versions[name] (N = newest of that major, or an exact version)",
            "an old name -> aliases[old].target, with its note 'this is now X'",
            "unknown -> refused; a bare name shared by several entries -> refused as ambiguous",
        ],
        "names": dict(sorted(names.items())),
        "bare": bare,
        "versions": dict(sorted(versions.items())),
        "aliases": dict(sorted(aliases.items())),
        "retired": dict(sorted(retired.items())),
        "duplicates": sorted(set(duplicates)),
    }


# ── the function ────────────────────────────────────────────────────────────

def _semver(v: str) -> tuple:
    try:
        return tuple(int(x) for x in v.split("."))
    except ValueError:
        return (-1,)


def resolve(index: dict, query: str) -> dict:
    """Apply the rule. Returns {"ok", "file", "name", "note"} or {"ok": False, "reason", ...}."""
    q = str(query or "").strip()
    m = re.match(r"^(.*?)\s*@v(\d+(?:\.\d+){0,2})$", q)
    want = m.group(2) if m else None
    q = m.group(1).strip() if m else q
    if not q:
        return {"ok": False, "reason": "empty", "query": query}

    note = None
    name = None
    if q in index["names"]:
        name = q
    elif q in index["aliases"]:
        al = index["aliases"][q]
        if not al.get("target"):
            return {"ok": False, "reason": "alias_unresolvable", "query": query, "note": al.get("note")}
        if al.get("file") and want is None:
            return {"ok": True, "file": al["file"], "name": al["target"], "note": al["note"]}
        name, note = al["target"], al["note"]
        if name not in index["names"]:
            return {"ok": False, "reason": "alias_unresolvable", "query": query, "note": al["note"]}
    elif _norm(q) in index["bare"]:
        hits = index["bare"][_norm(q)]
        if len(hits) > 1:
            return {"ok": False, "reason": "ambiguous", "query": query, "candidates": hits}
        name = hits[0]
    elif q in index.get("retired", {}):
        r = index["retired"][q]
        return {"ok": False, "reason": "retired", "query": query, "note": f"{q} is {r['status']}; its address still serves {r['file']}"}
    else:
        return {"ok": False, "reason": "not_found", "query": query}

    if want is None:
        f = index["names"][name]["file"]
        if not f:
            return {"ok": False, "reason": "no_file", "query": query, "name": name}
        return {"ok": True, "file": f, "name": name, "note": note}

    vs = index["versions"].get(name, {})
    picks = [v for v in vs if v == want or v.split(".")[: len(want.split("."))] == want.split(".")]
    if not picks:
        return {"ok": False, "reason": "version_not_found", "query": query, "name": name,
                "versions": sorted(vs, key=_semver)}
    best = max(picks, key=_semver)
    f = vs[best]
    if isinstance(f, list):
        return {"ok": False, "reason": "ambiguous", "query": query, "candidates": f}
    return {"ok": True, "file": f, "name": name, "version": best, "note": note}


# ── the check ───────────────────────────────────────────────────────────────

def check_entries(registry: dict, index: dict) -> dict:
    """Per-entry problems: missing shared field, not-one-line, no file, duplicate name;
    plus every alias that does not resolve. Returns {"entries": {name: [problems]}, "aliases": [...]}."""
    out = {}
    for a in registry.get("agents", []):
        n = a.get("name") or "<no name>"
        f = entry_fields(a)
        probs = [f"missing {k}" for k in f["missing"]] + f["problems"]
        if n in index["duplicates"]:
            probs.append("duplicate name")
        if not index["names"].get(n, {}).get("file"):
            probs.append("no api/v1/agent file")
        out[n] = probs
    bad_aliases = sorted(k for k, v in index["aliases"].items()
                         if not resolve(index, k)["ok"] and v.get("kind") != "store")
    return {"entries": out, "aliases": bad_aliases}


def ratchet(result: dict, baseline: dict) -> list[str]:
    """Failures that are not in the baseline: new entries, or old entries with new problems."""
    base = baseline.get("entries", {})
    new = []
    for n, probs in result["entries"].items():
        allowed = set(base.get(n, []))
        for p in probs:
            if p not in allowed:
                new.append(f"{n}: {p}")
    for a in result["aliases"]:
        if a not in set(baseline.get("aliases", [])):
            new.append(f"alias {a}: does not resolve")
    return new


def main(argv: list[str]) -> int:
    reg = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    aliases = json.loads((ROOT / "aliases.json").read_text(encoding="utf-8"))
    idx = build_index(reg, ROOT, aliases)
    if argv and argv[0] == "--check":
        res = check_entries(reg, idx)
        ok = sum(1 for p in res["entries"].values() if not p)
        print(f"{ok} of {len(res['entries'])} entries pass; {len(res['aliases'])} aliases do not resolve")
        return 0
    for q in argv:
        print(json.dumps(resolve(idx, q)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
