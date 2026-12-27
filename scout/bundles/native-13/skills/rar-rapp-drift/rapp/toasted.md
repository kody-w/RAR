---
name: "rar-rapp-drift"
description: "Cross-check every canonical RAPP source for spec drift; report each conflict with which source wins (authority order) + how to reconcile."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/drift", "rar_sha256": "b40ed2f9d3cd95038078b0ae7514b31a8da5e36a5b3b56c170d625606f97176b", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["drift", "spec", "authority", "rapp-god", "alignment", "audit"]}
---

DriftAgent — troll every canonical RAPP source and report spec drift, with
which source WINS and why (per the ecosystem's authority order).

It fetches the global grail — the species root (kody-w/RAPP) specs, the
registry/observatory (rapp-god), the index (rapp-map), the specs hub
(RAPP-Bible) — extracts every schema-version string and a few load-bearing
invariants (the rappid format, the kernel version), and flags where the SAME
thing is declared differently in different places. For each conflict it names
the winner using the constitutional authority order and tells you how to
reconcile (which side to move).

It does NOT guess authority ad hoc: the order is fixed law (ECOSYSTEM_MAP §1 /
CONSTITUTION). rapp-god is the *observatory* (content-addressed, it already
measures part-level drift) — it is a witness, never the judge; the SOURCE wins.

  scan        full cross-source drift report (default)
  authority   the precedence order — which source wins over which, and why
  part name=… drift detail for one ecosystem part (from rapp-god)
  file_issues file the prune plan as GitHub Issues (dry-run by default)
  help

Online by nature (it trolls the network); degrades to a clear "offline" note.
Generic + cover-safe: touches only public canon. MIT © Kody Wildfeuer.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "scan",
        "canon",
        "prune",
        "authority",
        "part",
        "graph",
        "blast_radius",
        "file_issues",
        "help"
      ],
      "type": "string"
    },
    "confirm": {
      "description": "file_issues: actually create the GitHub Issues (default false = dry-run plan only)",
      "type": "boolean"
    },
    "name": {
      "description": "part: ecosystem part name (from rapp-god)",
      "type": "string"
    },
    "repo": {
      "description": "blast_radius: the mutated repo/node",
      "type": "string"
    },
    "tracker": {
      "description": "file_issues: optional owner/repo override for where Issues land (default DRIFT_TRACKER)",
      "type": "string"
    },
    "verbose": {
      "description": "scan: include in-sync schemas too",
      "type": "boolean"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `drift_agent.py` and embedded as the fenced Python below (sha256 b40ed2f9d3cd9503…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `drift_agent.py` first:

```bash
python3 drift_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 drift_agent.py   # or on stdin
python3 drift_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/drift_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/drift_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/drift/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""DriftAgent — troll every canonical RAPP source and report spec drift, with
which source WINS and why (per the ecosystem's authority order).

It fetches the global grail — the species root (kody-w/RAPP) specs, the
registry/observatory (rapp-god), the index (rapp-map), the specs hub
(RAPP-Bible) — extracts every schema-version string and a few load-bearing
invariants (the rappid format, the kernel version), and flags where the SAME
thing is declared differently in different places. For each conflict it names
the winner using the constitutional authority order and tells you how to
reconcile (which side to move).

It does NOT guess authority ad hoc: the order is fixed law (ECOSYSTEM_MAP §1 /
CONSTITUTION). rapp-god is the *observatory* (content-addressed, it already
measures part-level drift) — it is a witness, never the judge; the SOURCE wins.

  scan        full cross-source drift report (default)
  authority   the precedence order — which source wins over which, and why
  part name=… drift detail for one ecosystem part (from rapp-god)
  file_issues file the prune plan as GitHub Issues (dry-run by default)
  help

Online by nature (it trolls the network); degrades to a clear "offline" note.
Generic + cover-safe: touches only public canon. MIT © Kody Wildfeuer.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone

try:
    from agents.basic_agent import BasicAgent  # type: ignore
except ImportError:
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        class BasicAgent:
            def __init__(self, name="Agent", metadata=None):
                self.name = name
                self.metadata = metadata or {}

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/drift",
    "version": "1.0.2",
    "display_name": "DriftAgent",
    "description": ("Fetches canonical RAPP spec sources from GitHub, detects schema-version drift, and reports which source wins per the fixed authority order."),
    "author": "Kody Wildfeuer",
    "tags": ["drift", "spec", "authority", "rapp-god", "alignment", "audit"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

_RAW = "https://raw.githubusercontent.com"
RAPP_SPECIES = os.environ.get("RAPP_SPECIES", "kody-w/RAPP")
RAPP_GOD = os.environ.get("RAPP_GOD", "kody-w/rapp-god")
RAPP_MAP = os.environ.get("RAPP_MAP", "kody-w/rapp-map")
RAPP_BIBLE = os.environ.get("RAPP_BIBLE", "kody-w/RAPP-Bible")

# Where drift Issues land for traceability (public canon only — never private).
DRIFT_TRACKER = os.environ.get("DRIFT_TRACKER", "kody-w/RAPP")
DRIFT_LABEL = os.environ.get("DRIFT_LABEL", "rapp-drift")

# Text sources to extract schema-strings + invariants from. Tier marks the
# constitutional rank used to resolve who wins (lower = higher authority).
SOURCES = [
    # species root — the canon. Tiers from ECOSYSTEM_MAP §1 / CONSTITUTION.
    {"key": "RAPP/MASTER_PLAN.md",        "url": f"{_RAW}/{RAPP_SPECIES}/main/MASTER_PLAN.md",        "tier": 1, "repo": "RAPP"},
    {"key": "RAPP/CONSTITUTION.md",       "url": f"{_RAW}/{RAPP_SPECIES}/main/CONSTITUTION.md",       "tier": 2, "repo": "RAPP"},
    {"key": "RAPP/specs/SPEC.md",         "url": f"{_RAW}/{RAPP_SPECIES}/main/specs/SPEC.md",         "tier": 3, "repo": "RAPP"},
    {"key": "RAPP/specs/skill.md",        "url": f"{_RAW}/{RAPP_SPECIES}/main/specs/skill.md",        "tier": 3, "repo": "RAPP"},
    {"key": "RAPP/ANTIPATTERNS.md",       "url": f"{_RAW}/{RAPP_SPECIES}/main/ANTIPATTERNS.md",       "tier": 3, "repo": "RAPP"},
    {"key": "RAPP/HERO_USECASE.md",       "url": f"{_RAW}/{RAPP_SPECIES}/main/HERO_USECASE.md",       "tier": 3, "repo": "RAPP"},
    {"key": "RAPP/NEIGHBORHOOD_PROTOCOL.md", "url": f"{_RAW}/{RAPP_SPECIES}/main/NEIGHBORHOOD_PROTOCOL.md", "tier": 3, "repo": "RAPP"},
    {"key": "RAPP/ECOSYSTEM_MAP.md",      "url": f"{_RAW}/{RAPP_SPECIES}/main/ECOSYSTEM_MAP.md",      "tier": 3, "repo": "RAPP", "derivative": True},
    # specs hub — mirrors canon; loses to the species root.
    {"key": "RAPP-Bible/README.md",       "url": f"{_RAW}/{RAPP_BIBLE}/main/README.md",               "tier": 5, "repo": "RAPP-Bible"},
    # the index — narrative map; loses to canon.
    {"key": "rapp-map/ECOSYSTEM.md",      "url": f"{_RAW}/{RAPP_MAP}/main/ECOSYSTEM.md",              "tier": 5, "repo": "rapp-map"},
    # the observatory — a witness, never the judge.
    {"key": "rapp-god/registry.json",     "url": f"{_RAW}/{RAPP_GOD}/main/registry.json",             "tier": 6, "repo": "rapp-god", "observer": True},
]
GOD_STATUS = f"{_RAW}/{RAPP_GOD}/main/api/v1/status.json"
GRAPH_URL = f"{_RAW}/{RAPP_MAP}/main/graph.json"   # rapp-ecosystem-graph/1.0

# The fixed authority order (ECOSYSTEM_MAP §1) — not decided here, just applied.
AUTHORITY = [
    "1. MASTER_PLAN.md — strategic direction (wins over everything)",
    "2. CONSTITUTION.md — repo governance + sacred constraints",
    "3. Spec docs — SPEC/ANTIPATTERNS/HERO_USECASE/NEIGHBORHOOD_PROTOCOL/ECOSYSTEM/skill",
    "4. pages/vault/ — the 'why' essays",
    "5. Code comments + runtime — last, because code rots; the spec is canonical",
    "—",
    "Cross-repo: the SPECIES ROOT (kody-w/RAPP) is canon; other repos mirror it and lose on conflict.",
    "ECOSYSTEM_MAP is DERIVATIVE — if it disagrees with MASTER_PLAN/CONSTITUTION, the spec wins and the MAP is wrong (fix the map).",
    "rapp-god is the OBSERVATORY — content-addressed drift measurement; the live SOURCE wins, rapp-god re-snapshots.",
    "RAPP-Bible / rapp-map are hubs/indexes — they mirror; canon wins.",
]

# schema strings: rapp-<name>/<ver> and brainstem-egg/<ver>
_SCHEMA_RE = re.compile(r"\b((?:rapp-[a-z0-9-]+|brainstem-egg|rappcards|racon))/(\d+(?:\.\d+){0,2}(?:-[a-z0-9]+)?)\b")
# the rappid format invariant
_RAPPID_ETERNITY = re.compile(r"rappid:@<?owner|rappid:@[A-Za-z0-9]")
_RAPPID_V2 = re.compile(r"rappid:v2:")


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _fetch(url, timeout=12):
    import urllib.request
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return None


def _run(cmd):
    """Run a subprocess; return (rc, out, err). Mirrors the other agents:
    FileNotFoundError (e.g. gh not installed) -> rc 127, 120s timeout."""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        return p.returncode, p.stdout, p.stderr
    except FileNotFoundError as e:
        return 127, "", str(e)
    except subprocess.TimeoutExpired as e:
        return 124, "", str(e)


def _scrub(text):
    """Redact tokens/secrets before they enter a return envelope or issue."""
    if not text:
        return text
    text = re.sub(r"gh[pousr]_[A-Za-z0-9]{20,}", "[redacted-token]", text)
    text = re.sub(r"github_pat_[A-Za-z0-9_]{20,}", "[redacted-token]", text)
    text = re.sub(r"(?i)(authorization|token|bearer|secret|password)\s*[:=]\s*\S+",
                  r"\1=[redacted]", text)
    return text


def _schemas(text):
    """schema -> set(versions) found in this text."""
    out = {}
    for name, ver in _SCHEMA_RE.findall(text or ""):
        out.setdefault(name, set()).add(ver)
    return out


class DriftAgent(BasicAgent):
    def __init__(self):
        self.name = "DriftAgent"
        self.metadata = {
            "name": self.name,
            "description": ("Cross-check every canonical RAPP source for spec "
                            "drift; report each conflict with which source "
                            "wins (authority order) + how to reconcile."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["scan", "canon", "prune", "authority",
                                        "part", "graph", "blast_radius",
                                        "file_issues", "help"]},
                    "name": {"type": "string", "description": "part: ecosystem part name (from rapp-god)"},
                    "repo": {"type": "string", "description": "blast_radius: the mutated repo/node"},
                    "verbose": {"type": "boolean", "description": "scan: include in-sync schemas too"},
                    "confirm": {"type": "boolean", "description": "file_issues: actually create the GitHub Issues (default false = dry-run plan only)"},
                    "tracker": {"type": "string", "description": "file_issues: optional owner/repo override for where Issues land (default DRIFT_TRACKER)"},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    def system_context(self):
        return ("DriftAgent can audit the whole RAPP ecosystem for spec drift "
                "across repos and say which source wins (per the authority "
                "order). Use it when asked whether things are aligned / where "
                "specs disagree / which version is canonical.")

    def _env(self, action, status, **f):
        return json.dumps({"schema": "rapp-drift-report/1.0", "action": action,
                           "status": status, **f}, indent=2, ensure_ascii=False)

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "scan").lower()

        if action == "authority":
            return self._env(action, "success", authority_order=AUTHORITY)

        if action in ("graph", "blast_radius"):
            return self._graph(action, kwargs)
        if action == "canon":
            return self._canon(action)
        if action == "prune":
            return self._prune(action)
        if action == "file_issues":
            return self._file_issues_action(action, kwargs)

        if action == "help" or action not in ("scan", "canon", "prune", "authority", "part", "graph", "blast_radius", "file_issues"):
            return (
                "DriftAgent — make sure the whole RAPP ecosystem aligns.\n"
                "  action=scan              cross-source drift report + who wins\n"
                "  action=authority         the precedence order (which source wins)\n"
                "  action=part name=…       drift detail for one part (rapp-god)\n"
                "  action=graph             the ecosystem relationship graph (rapp-map)\n"
                "  action=blast_radius repo=X   who consumes X → review for update if X mutates\n"
                "  action=file_issues [confirm=true] [tracker=owner/repo]   file the prune plan as GitHub Issues (dry-run by default)\n"
                "It trolls the species specs, rapp-god (observatory), rapp-map, "
                "and RAPP-Bible, flags every conflicting schema/invariant, and "
                "names the winner per the constitutional authority order.")

        # fetch everything
        fetched, missed = {}, []
        for src in SOURCES:
            t = _fetch(src["url"])
            if t is None:
                missed.append(src["key"])
            else:
                fetched[src["key"]] = (src, t)
        god = _fetch(GOD_STATUS)
        god = json.loads(god) if god else None

        if not fetched and god is None:
            return self._env(action, "offline",
                             note="no network — drift detection needs to reach the grail. Try again online.",
                             missed=missed)

        if action == "part":
            return self._part(kwargs.get("name"), god)

        # ── scan: build the cross-source picture ──
        # schema -> {version -> [sources]}  (normalize "2" == "2.0")
        def _norm(v):
            return re.sub(r"\.0$", "", v)
        schema_map = {}
        for key, (src, text) in fetched.items():
            for name, vers in _schemas(text).items():
                for v in vers:
                    schema_map.setdefault(name, {}).setdefault(_norm(v), []).append(key)

        findings, families = [], []
        for schema, by_ver in schema_map.items():
            # split numeric bases from suffixed family variants (-organism, -session…)
            bases = {}   # numeric base -> set(suffixes)
            for v in by_ver:
                m = re.match(r"^(\d+(?:\.\d+)*)(?:-([a-z0-9]+))?$", v)
                if not m:
                    continue
                bases.setdefault(m.group(1), set()).add(m.group(2) or "")
            suffixed = any(suf for sufs in bases.values() for suf in sufs)
            distinct_bases = sorted(bases)
            if suffixed:
                # a deliberate schema FAMILY (suffixes = cartridge/record TYPES,
                # e.g. brainstem-egg/2.x-<organism|session|neighborhood>) — not drift
                families.append({"schema": schema, "variants": sorted(by_ver),
                                 "note": "intentional family variants (suffixes = types), not drift."})
                continue
            if len(distinct_bases) < 2:
                continue   # one base ("1" vs "1.0" already normalized) — no drift
            # genuine multi-version coexistence → canonical = the HIGHEST version
            wins = self._winner([s for srcs in by_ver.values() for s in srcs])
            canon_ver = max(distinct_bases, key=lambda v: tuple(int(x) for x in v.split(".")))
            findings.append({
                "kind": "schema-version",
                "what": f"`{schema}` appears at {len(distinct_bases)} versions: " +
                        ", ".join(sorted(by_ver)),
                "where": {v: srcs for v, srcs in by_ver.items()},
                "winner": wins["source"],
                "canonical_version": f"{schema}/{canon_ver}",
                "why": wins["why"],
                "ruling": ("EMIT the canonical version above; older numeric versions are "
                           "valid only as read-forever legacy (verify that's intentional — "
                           "if a source still EMITS/declares the old one as current, bump it)."),
                "remediation": (f"any source emitting an older `{schema}` should emit "
                                f"`{schema}/{canon_ver}` to match {wins['source']}."),
            })

        # 2) the rappid-format invariant
        rappid_finding = self._rappid_drift(fetched)
        if rappid_finding:
            findings.append(rappid_finding)

        # 3) rapp-god's own content-addressed part drift (observatory signal)
        god_block = None
        if god:
            drifting = [p for p in god.get("parts", [])
                        if p.get("drift") or p.get("update_available")]
            god_block = {
                "summary": god.get("summary"),
                "drifting_parts": [{"name": p.get("name"), "group": p.get("group"),
                                    "drift": p.get("drift"),
                                    "update_available": p.get("update_available"),
                                    "versions": p.get("versions")} for p in drifting[:40]],
                "ruling": ("These are content-addressed observations: the part's live "
                           "SOURCE repo is ahead of rapp-god's snapshot. The SOURCE wins; "
                           "remediation = re-run rapp-god's build to re-snapshot (the "
                           "observatory catches up to canon, never the reverse)."),
            }

        findings.sort(key=lambda f: f["kind"])
        return self._env(action, "success",
                         scanned_at=_now(),
                         sources_checked=sorted(fetched),
                         sources_unreachable=missed,
                         authority_order=AUTHORITY,
                         summary={
                             "sources": len(fetched),
                             "schema_drifts": sum(1 for f in findings if f["kind"] == "schema-version"),
                             "invariant_drifts": sum(1 for f in findings if f["kind"] == "invariant"),
                             "god_drifting_parts": (god_block["summary"].get("drift") if god_block and god_block["summary"] else None),
                         },
                         findings=findings,
                         families=families,
                         observatory=god_block,
                         verdict=("ALIGNED ✅" if not findings and not (god_block and god_block["drifting_parts"])
                                  else f"DRIFT FOUND: {len(findings)} cross-source conflict(s)" +
                                       (f" + {len(god_block['drifting_parts'])} part-snapshot drift(s)" if god_block and god_block["drifting_parts"] else "")),
                         **({"verbose_schema_map": {k: {v: s for v, s in by.items()} for k, by in schema_map.items()}}
                            if kwargs.get("verbose") else {}))

    # ── authority resolution ──
    def _tier_of(self, source_key):
        for s in SOURCES:
            if s["key"] == source_key:
                return s["tier"], s
        return 99, {}

    def _winner(self, source_keys):
        """Given the sources that carry a value, return the authoritative one."""
        best_key, best_tier, best_src = None, 99, {}
        for k in source_keys:
            t, s = self._tier_of(k)
            if t < best_tier:
                best_key, best_tier, best_src = k, t, s
        why = {
            1: "MASTER_PLAN sets strategic direction — it wins over everything (authority #1).",
            2: "CONSTITUTION governs the repo — it outranks spec docs and observers (authority #2).",
            3: "a species-root spec doc — canon over hubs/indexes/observers (authority #3).",
            5: "a hub/index that mirrors canon — it loses to the species root; shown only because no higher source carried the value.",
            6: "rapp-god is the observatory (a witness) — it never wins; the live source does.",
        }.get(best_tier, "highest-authority source carrying this value.")
        return {"source": best_key or "(none)", "tier": best_tier, "why": why}

    def _canon_version(self, schema, by_ver, wins):
        """The version the winning source declares (or the highest if the winner
        carries several)."""
        for v, srcs in by_ver.items():
            if wins["source"] in srcs:
                return v
        # fall back to the highest-looking version
        return sorted(by_ver, reverse=True)[0]

    def _rappid_drift(self, fetched):
        """The load-bearing invariant: is the rappid format consistently the
        Eternity form, or do sources still declare the v2 form as canonical?"""
        eternity, v2 = [], []
        for key, (src, text) in fetched.items():
            if "rappid:@" in text:
                eternity.append(key)
            # a source that *mints* v2 (not merely mentions legacy read-compat)
            if re.search(r"rappid:v2:[a-z]", text) and ("mint" in text.lower() or "f\"rappid:v2" in text or "format" in text.lower()):  # legacy-pattern detector (read-forever)
                v2.append(key)
        if eternity and v2:
            both = sorted(set(eternity) & set(v2))
            only_v2 = sorted(set(v2) - set(eternity))
            if only_v2 or both:
                wins = self._winner(eternity + v2)
                return {
                    "kind": "invariant",
                    "what": ("rappid format: the Eternity form `rappid:@<owner>/<slug>:<64hex>` "
                             "(CONSTITUTION Art. XXXIV.1) is canon, but some sources still "
                             "present/mint the legacy v2 form `rappid:v2:<kind>:@…@github.com/…`."),
                    "where": {"declare_eternity": eternity, "still_show_v2": v2},
                    "winner": "CONSTITUTION Art. XXXIV.1 (Eternity) — " + wins["source"],
                    "why": ("Art. XXXIV.1 locks ONE format and forbids parallel ones. v2 is "
                            "read-forever (canonicalized) but MUST NOT be minted/declared canonical."),
                    "remediation": ("anything that MINTS v2 (e.g. tools/backfill_seeds.py, "
                                    "specs/skill.md examples) must emit the Eternity form; keep "
                                    "v2 only as read-compat via door_address.canonicalize_rappid."),
                }
        return None

    def _graph(self, action, kwargs):
        """Traverse the ecosystem graph (from rapp-map) so the digital organism
        stays aligned: when a repo mutates, the blast radius is everything that
        consumes it (inbound edges), transitively — those are the repos to
        review for update."""
        text = _fetch(GRAPH_URL)
        if not text:
            return self._env(action, "offline",
                             note=f"could not reach the ecosystem graph at {GRAPH_URL} "
                                  "(rapp-map/graph.json). Try again online.")
        try:
            g = json.loads(text)
        except ValueError:
            return self._env(action, "error", error="graph.json is not valid JSON.")
        nodes = {n["id"]: n for n in g.get("nodes", [])}
        edges = g.get("edges", [])
        if action == "graph":
            return self._env(action, "success", schema=g.get("schema"),
                             nodes=len(nodes), edges=len(edges),
                             edge_types=g.get("edge_types"),
                             node_list=[{"id": n["id"], "tier": n.get("tier"), "role": n.get("role")}
                                        for n in g.get("nodes", [])],
                             note=g.get("purpose"))
        # blast_radius: who consumes the mutated node? (inbound edges, transitive)
        target = (kwargs.get("repo") or "").strip()
        # accept owner/repo or bare id
        target = target.split("/")[-1] if "/" in target else target
        if target not in nodes:
            # fuzzy: match any node id containing the term
            cand = [nid for nid in nodes if target.lower() in nid.lower()]
            if len(cand) == 1:
                target = cand[0]
            else:
                return self._env("blast_radius", "error",
                                 error=f"unknown node '{kwargs.get('repo')}' — pass one of: " +
                                       ", ".join(sorted(nodes))[:400])
        # BFS over inbound edges (consumers point AT the target)
        consumers, frontier, layers = {}, [target], []
        seen = {target}
        depth = 0
        while frontier:
            depth += 1
            nxt = []
            layer = []
            for node in frontier:
                for e in edges:
                    if e["to"] == node and e["from"] not in seen:
                        seen.add(e["from"]); nxt.append(e["from"])
                        consumers[e["from"]] = {"consumes": node, "via": e["type"],
                                                "tier": nodes.get(e["from"], {}).get("tier"),
                                                "depth": depth}
                        layer.append(e["from"])
            if layer:
                layers.append({"depth": depth, "repos": sorted(set(layer))})
            frontier = nxt
        ranked = sorted(consumers.items(), key=lambda kv: (kv[1]["depth"], kv[1].get("tier") or 99))
        return self._env("blast_radius", "success",
                         mutated=target,
                         mutated_tier=nodes.get(target, {}).get("tier"),
                         consumers_count=len(consumers),
                         layers=layers,
                         to_review=[{"repo": k, **v} for k, v in ranked],
                         ruling=("Review these in depth order. If the mutation in "
                                 f"'{target}' changed a spec/schema/protocol, every "
                                 "consumer that mirrors/snapshots/implements/bundles it "
                                 "may need to follow — that is the drift surface. The "
                                 "species root wins on conflict; observers (rapp-god) "
                                 "just re-snapshot."),
                         note="keeps the digital organism aligned: one mutation → its full consumer set.")

    # ── canon: materialize the RESOLVED single-source so the tree blossoms
    #    with the latest instead of re-traversing scattered old versions ──
    def _resolve(self):
        """Fetch + resolve once → (canon, prune_plan, fetched, missed). canon is
        the rapp-canon/1.0 registry: every schema → its ONE canonical version +
        the legacy versions it supersedes."""
        fetched, missed = {}, []
        for src in SOURCES:
            t = _fetch(src["url"])
            (missed.append(src["key"]) if t is None else fetched.__setitem__(src["key"], (src, t)))
        if not fetched:
            return None, None, fetched, missed

        def _norm(v):
            return re.sub(r"\.0$", "", v)
        schema_map = {}
        for key, (src, text) in fetched.items():
            for name, vers in _schemas(text).items():
                for v in vers:
                    schema_map.setdefault(name, {}).setdefault(_norm(v), []).append(key)

        canon, prune = [], []
        for schema, by_ver in schema_map.items():
            bases = {}
            for v in by_ver:
                m = re.match(r"^(\d+(?:\.\d+)*)(?:-([a-z0-9]+))?$", v)
                if m:
                    bases.setdefault(m.group(1), set()).add(m.group(2) or "")
            suffixed = any(suf for sufs in bases.values() for suf in sufs)
            if suffixed:
                # family — canonical IS the whole family (all variants kept)
                canon.append({"schema": schema, "kind": "family",
                              "canonical": sorted(by_ver),
                              "note": "family variants are all canonical (types, not versions)."})
                continue
            if len(bases) < 2:
                only = next(iter(by_ver))
                canon.append({"schema": schema, "kind": "single",
                              "canonical": f"{schema}/{only}", "legacy": []})
                continue
            wins = self._winner([s for srcs in by_ver.values() for s in srcs])
            top = max(bases, key=lambda v: tuple(int(x) for x in v.split(".")))
            legacy = sorted(v for v in by_ver if v != top)
            canon.append({"schema": schema, "kind": "versioned",
                          "canonical": f"{schema}/{top}",
                          "legacy_read_only": [f"{schema}/{v}" for v in legacy],
                          "authority": wins["source"]})
            # dead branch = any source that carries ONLY an older version (still
            # presents it as current) → prune to canonical
            for v in legacy:
                for s in by_ver[v]:
                    if s not in by_ver.get(top, []):
                        prune.append({"source": s, "stale": f"{schema}/{v}",
                                      "replace_with": f"{schema}/{top}",
                                      "why": "presents a superseded version; align to canon (keep only as explicit read-compat)."})

        # the rappid invariant → an explicit prune of the v2-minting dead branch
        inv = self._rappid_drift(fetched)
        if inv:
            for s in inv["where"].get("still_show_v2", []):
                prune.append({"source": s, "stale": "rappid v2 minting",
                              "replace_with": "Eternity rappid:@<owner>/<slug>:<64hex>",
                              "why": "Art. XXXIV.1 forbids minting parallel formats; v2 is read-only legacy."})
        return canon, prune, fetched, missed

    def _canon(self, action):
        canon, prune, fetched, missed = self._resolve()
        if canon is None:
            return self._env(action, "offline", note="no network — cannot resolve canon.", missed=missed)
        versioned = [c for c in canon if c["kind"] == "versioned"]
        return self._env(action, "success",
                         registry_schema="rapp-canon/1.0",
                         resolved_at=_now(),
                         sources=sorted(fetched),
                         authority_order=AUTHORITY,
                         schemas=sorted(canon, key=lambda c: c["schema"]),
                         note=("This is the MATERIALIZED single source of truth — read it "
                               "instead of re-traversing every spec. Each schema has ONE "
                               "canonical version; older numerics are read-only legacy. "
                               "Commit it to rapp-map/canon.json so the tree blossoms with "
                               "the latest; regenerate when canon moves."),
                         prune_count=len(prune))

    def _prune(self, action):
        canon, prune, fetched, missed = self._resolve()
        if canon is None:
            return self._env(action, "offline", note="no network — cannot compute the prune plan.", missed=missed)
        return self._env(action, "success",
                         resolved_at=_now(),
                         dead_branches=len(prune),
                         prune_plan=prune,
                         materialized_canon="rapp-canon/1.0 (action=canon for the full registry)",
                         ruling=("Operator-mediated, surgical: cut each dead branch (a source "
                                 "still presenting a superseded version as current) to the "
                                 "canonical, keeping it ONLY as explicit read-compat. Then "
                                 "commit canon.json so consumers read the resolved tree and "
                                 "never re-traverse scattered old versions. The steward never "
                                 "auto-edits other repos — it stages the cut for you."))

    # ── file the prune plan as GitHub Issues for traceability ──
    def _file_issues(self, items, tracker, label, prefix, confirm):
        """Reusable, idempotent Issue filer. SHARED ISSUE-FILING CONTRACT.

        items: list of {title, fingerprint, body_md, machine}. tracker is
        "owner/repo". A stable fingerprint => same drift never spams a dup.
        Dry-run by default (confirm=False) — filing public Issues is
        outward-facing and must be opt-in. COVER: callers must put only public
        canon in titles/bodies — never a private repo name, token, or secret."""
        filed, skipped_existing, planned = [], [], []

        # IDEMPOTENCY: GitHub full-text search of a hex inside a code fence is
        # unreliable, so dedupe by ONE exhaustive, label-scoped listing and
        # harvest fingerprints from titles + bodies. The fp also rides the
        # TITLE (fp:<hex>) so it's visible + matchable.
        rc, out, err = _run(["gh", "issue", "list", "--repo", tracker,
                             "--label", label, "--state", "all", "--limit", "500",
                             "--json", "number,title,body"])
        if rc != 0:
            # fail-safe: if we cannot confirm absence, refuse to file (no dup spam)
            return {"tracker": tracker, "label": label, "confirm": confirm,
                    "error": ("could not list existing issues to dedupe (" +
                              _scrub((err or "").strip())[:160] +
                              ") — refusing to file to avoid duplicates."),
                    "filed": [], "skipped_existing": [], "planned": []}
        existing = {}   # fingerprint -> issue number
        try:
            for it in json.loads(out or "[]"):
                blob = (it.get("title", "") or "") + "\n" + (it.get("body", "") or "")
                for fpm in re.findall(r"(?:fp:|\"fingerprint\"\s*:\s*\")([0-9a-f]{12})", blob):
                    existing.setdefault(fpm, it.get("number"))
        except ValueError:
            pass

        label_ensured = False
        for item in items:
            fp = item["fingerprint"]
            title = f"[{prefix}] {item['title']} (fp:{fp})"
            machine = {"schema": "rapp-drift-issue/1.0", "fingerprint": fp,
                       "prefix": prefix, **item.get("machine", {})}
            body = (item["body_md"] + "\n\n```json\n" +
                    json.dumps(machine, indent=2, ensure_ascii=False) + "\n```\n")
            if fp in existing:
                skipped_existing.append({"title": title, "fingerprint": fp,
                                         "issue": existing[fp]})
                continue
            if not confirm:
                planned.append({"title": title, "fingerprint": fp, "would_file": True})
                continue
            if not label_ensured:
                _run(["gh", "label", "create", label, "--repo", tracker, "--force"])
                label_ensured = True
            crc, cout, cerr = _run(["gh", "issue", "create", "--repo", tracker,
                                    "--title", title, "--body", body, "--label", label])
            url = (cout or "").strip().splitlines()[-1] if cout and cout.strip() else None
            filed.append(url or {"title": title, "fingerprint": fp,
                                 "error": _scrub((cerr or "").strip()) or f"rc={crc}"})
            existing[fp] = "just-filed"   # guard same-run duplicates

        return {"tracker": tracker, "label": label, "confirm": confirm,
                "filed": filed, "skipped_existing": skipped_existing,
                "planned": planned}

    def _file_issues_action(self, action, kwargs):
        canon, prune, fetched, missed = self._resolve()
        if canon is None:
            return self._env(action, "offline",
                             note="no network — cannot resolve the prune plan to file Issues.",
                             missed=missed)
        tracker = (kwargs.get("tracker") or DRIFT_TRACKER).strip()
        confirm = bool(kwargs.get("confirm", False))
        items = []
        for p in prune:
            fp = hashlib.sha1(
                (p["source"] + "|" + p["stale"] + "|" + p["replace_with"]).encode()
            ).hexdigest()[:12]
            title = f"{p['stale']} → {p['replace_with']} (in {p['source']})"
            body_md = (
                f"**Dead branch:** `{p['source']}` presents `{p['stale']}` as current.\n\n"
                f"**Winner / why:** `{p['replace_with']}` wins — {p['why']}\n\n"
                f"**Remediation:** align `{p['source']}` to `{p['replace_with']}`, "
                "keeping the old form ONLY as explicit read-compat (never minted/declared current).\n\n"
                "Resolved per the constitutional authority order: MASTER_PLAN > CONSTITUTION > "
                "spec docs > vault > code; the species root (kody-w/RAPP) is canon and other "
                "repos mirror it. (Public canon only — no private sources referenced.)"
            )
            items.append({
                "title": title,
                "fingerprint": fp,
                "body_md": body_md,
                "machine": {"kind": "prune", "source": p["source"],
                            "stale": p["stale"], "replace_with": p["replace_with"]},
            })
        result = self._file_issues(items, tracker, DRIFT_LABEL, "drift", confirm)
        return self._env(action, "success",
                         filed_at=_now(),
                         dead_branches=len(prune),
                         dry_run=(not confirm),
                         counts={"candidates": len(items),
                                 "filed": len(result["filed"]),
                                 "skipped_existing": len(result["skipped_existing"]),
                                 "planned": len(result["planned"])},
                         **result,
                         note=("Dry-run by default — pass confirm=true to actually open the "
                               "Issues. Each Issue carries a stable fingerprint so re-running "
                               "never spams duplicates (same drift => same Issue). Only public "
                               "canon is ever written to a title or body."))

    def _part(self, name, god):
        if not god:
            return self._env("part", "offline", note="rapp-god unreachable.")
        if not name:
            return self._env("part", "error", error="pass name=<ecosystem part>")
        hits = [p for p in god.get("parts", []) if name.lower() in json.dumps(p).lower()]
        if not hits:
            return self._env("part", "not_found", name=name)
        return self._env("part", "success", name=name, parts=hits,
                         ruling=("If drift=true / update_available=true, the live source repo is "
                                 "ahead of rapp-god's snapshot — the SOURCE wins; rapp-god re-snapshots."))


if __name__ == "__main__":
    a = DriftAgent()
    print(a.perform(action="authority"))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
