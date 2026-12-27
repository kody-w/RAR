---
name: "rar-rapp-forge-provenance"
description: "Stamp a forged artifact bundle with the fingerprint of the RAPP agent it came from, then prove later that it never drifted. Reports per file: current, STALE (source moved), HAND-EDITED (derived file was edited and the edit will be lost), MISSING, or UNSTAMPED (provenance unknown, which never renders as healthy). Fingerprints the agent's declarative surface, read with ast and never imported, so a comment change does not cry wolf but a description change does."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/forge_provenance_agent", "rar_sha256": "9698949e8248472aa11df8dd58192826b3cbdab56ee3fd8c2ff5fa6819d9f14c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["copilot-studio", "power-platform", "forge", "provenance", "drift", "deterministic", "verification", "m365"]}
---

forge_provenance_agent.py — stamp a forged bundle, then prove it never drifted.

THE GAP THIS FILLS. The estate already forges Copilot Studio / M365 / Foundry artifacts
from RAPP agents, and does it well: it reads the source with `ast` rather than importing it,
so inspection has no side effects and the emission is deterministic. What it does not do —
what none of the forge, transpile or deploy agents does — is answer the question that
matters a week later: **is what is sitting in this bundle still what the source agent
says?** Generated artifacts go stale while continuing to look authoritative, which is the
same failure as a specification pin that was correct the day it was written.

A header saying GENERATED is a request. A hash is a control.

FOUR DRIFT STATES, EACH NAMED. Aggregate verdicts like "mostly current" are unactionable,
so every file gets its own answer:

    current       matches its source, byte for byte
    STALE         the source agent changed after this was forged
    HAND-EDITED   someone edited the derived file; the edit dies at the next forge
    MISSING       the manifest expects it and it is not there
    UNSTAMPED     no provenance at all — forged by an older tool, or hand-made. This is
                  NOT "probably fine": it means the question cannot be answered, and an
                  unanswerable question must never render as healthy.

WHY IT HASHES THE PROJECTION, NOT THE FILE. Hashing the whole source agent.py would flag
every bundle on a typo fix in a comment. An alarm that cries wolf trains people to ignore
it, which is worse than no alarm. So the source fingerprint covers only the DECLARATIVE
surface — the module-level literals a downstream artifact actually depends on. Rewrite a
docstring and nothing is stale; change a description, a parameter or a tag, and everything
downstream is.

TOASTING. When a derived file has drifted, the fix is to discard and re-forge, never to
merge. The source is authoritative by construction; a hand-edit to a generated file is
already lost, and pretending otherwise just delays finding out.

TOOL-AGNOSTIC ON PURPOSE. It stamps whatever is in the bundle directory, so it works with
the forge agent, the transpiler, or anything else that emits a workspace. It is a
complement, not a competitor — the estate does not need a second forge, it needs the one it
has to be checkable.

    perform(action="stamp",  bundle=<dir>, source=<agent.py>)
    perform(action="check",  bundle=<dir>, source=<agent.py>)
    perform(action="toast",  bundle=<dir>)     list what a re-forge would discard

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "stamp | check | toast",
      "type": "string"
    },
    "bundle": {
      "description": "the forged workspace directory",
      "type": "string"
    },
    "source": {
      "description": "path to the source RAPP agent .py",
      "type": "string"
    }
  },
  "required": [
    "action",
    "bundle"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `forge_provenance_agent.py` and embedded as the fenced Python below (sha256 9698949e8248472a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `forge_provenance_agent.py` first:

```bash
python3 forge_provenance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 forge_provenance_agent.py   # or on stdin
python3 forge_provenance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/forge_provenance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/forge_provenance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/forge_provenance_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""forge_provenance_agent.py — stamp a forged bundle, then prove it never drifted.

THE GAP THIS FILLS. The estate already forges Copilot Studio / M365 / Foundry artifacts
from RAPP agents, and does it well: it reads the source with `ast` rather than importing it,
so inspection has no side effects and the emission is deterministic. What it does not do —
what none of the forge, transpile or deploy agents does — is answer the question that
matters a week later: **is what is sitting in this bundle still what the source agent
says?** Generated artifacts go stale while continuing to look authoritative, which is the
same failure as a specification pin that was correct the day it was written.

A header saying GENERATED is a request. A hash is a control.

FOUR DRIFT STATES, EACH NAMED. Aggregate verdicts like "mostly current" are unactionable,
so every file gets its own answer:

    current       matches its source, byte for byte
    STALE         the source agent changed after this was forged
    HAND-EDITED   someone edited the derived file; the edit dies at the next forge
    MISSING       the manifest expects it and it is not there
    UNSTAMPED     no provenance at all — forged by an older tool, or hand-made. This is
                  NOT "probably fine": it means the question cannot be answered, and an
                  unanswerable question must never render as healthy.

WHY IT HASHES THE PROJECTION, NOT THE FILE. Hashing the whole source agent.py would flag
every bundle on a typo fix in a comment. An alarm that cries wolf trains people to ignore
it, which is worse than no alarm. So the source fingerprint covers only the DECLARATIVE
surface — the module-level literals a downstream artifact actually depends on. Rewrite a
docstring and nothing is stale; change a description, a parameter or a tag, and everything
downstream is.

TOASTING. When a derived file has drifted, the fix is to discard and re-forge, never to
merge. The source is authoritative by construction; a hand-edit to a generated file is
already lost, and pretending otherwise just delays finding out.

TOOL-AGNOSTIC ON PURPOSE. It stamps whatever is in the bundle directory, so it works with
the forge agent, the transpiler, or anything else that emits a workspace. It is a
complement, not a competitor — the estate does not need a second forge, it needs the one it
has to be checkable.

    perform(action="stamp",  bundle=<dir>, source=<agent.py>)
    perform(action="check",  bundle=<dir>, source=<agent.py>)
    perform(action="toast",  bundle=<dir>)     list what a re-forge would discard
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/forge_provenance_agent",
    "version": "1.0.0",
    "display_name": "Forge Provenance",
    "description": (
        "Stamp a forged artifact bundle with the fingerprint of the RAPP agent it came "
        "from, then prove later that it never drifted. Reports per file: current, STALE "
        "(source moved), HAND-EDITED (derived file was edited and the edit will be lost), "
        "MISSING, or UNSTAMPED (provenance unknown, which never renders as healthy). "
        "Fingerprints the agent's declarative surface, read with ast and never imported, "
        "so a comment change does not cry wolf but a description change does."),
    "author": "Kody Wildfeuer",
    "tags": ["copilot-studio", "power-platform", "forge", "provenance", "drift",
             "deterministic", "verification", "m365"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import ast
import hashlib
import json
import os
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:                       # standalone: verification must not need a host
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                self.name = name or getattr(self, "name", "agent")
                self.metadata = metadata or getattr(self, "metadata", {})

            def system_context(self):
                return None

            def to_tool(self):
                return {"type": "function", "function": {
                    "name": self.name,
                    "description": self.metadata.get("description", ""),
                    "parameters": self.metadata.get("parameters", {})}}


MANIFEST = ".mcs/forge-provenance.json"
SKIP = {".DS_Store"}

# The module-level names a downstream artifact can actually depend on. Assimilated from the
# projection tooling rather than re-derived, so the fingerprint means the same thing here as
# it does everywhere else in the estate.
DECLARATIVE = ("__manifest__", "EMBEDDED", "SIGNALS_DEFAULT", "DEFAULT_AUDIENCES",
               "DEFAULT_PORTS", "CENSUS_ASK", "DOGG_BASE", "CENSUS_PATH", "NEURONS",
               "PERSONAS", "ACTIONS")


def _canon(o):
    """Stable text for any literal, so the fingerprint does not move on dict ordering."""
    if isinstance(o, dict):
        return "{" + ",".join(f"{json.dumps(str(k))}:{_canon(o[k])}"
                              for k in sorted(o, key=str)) + "}"
    if isinstance(o, (list, tuple)):
        return "[" + ",".join(_canon(x) for x in o) + "]"
    return json.dumps(o, sort_keys=True, default=str)


def source_fingerprint(agent_path):
    """Read the declarative surface with ast — never import. Importing an agent to inspect
    it runs its imports, which for a fetching agent means network calls and cache writes as
    a side effect of *looking at it*."""
    src = Path(agent_path).read_text()
    tree = ast.parse(src)
    surface = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        for t in node.targets:
            if isinstance(t, ast.Name) and t.id in DECLARATIVE:
                try:
                    surface[t.id] = ast.literal_eval(node.value)
                except ValueError:
                    surface[t.id] = "<computed: lives in code, not in the projection>"
    return hashlib.sha256(_canon(surface).encode()).hexdigest()


def _files(bundle):
    root = Path(bundle)
    for p in sorted(root.rglob("*")):
        if p.is_dir() or p.name in SKIP:
            continue
        rel = str(p.relative_to(root))
        if rel.startswith(".mcs/forge-provenance"):
            continue                          # the manifest never stamps itself
        yield rel, p


def stamp(bundle, source):
    """Record what is here and where it came from. Non-invasive: it adds one manifest and
    modifies none of the forged files, so it composes with any forge."""
    fp = source_fingerprint(source)
    entries = {rel: hashlib.sha256(p.read_bytes()).hexdigest()
               for rel, p in _files(bundle)}
    man = {"schema": "rapp/1-forge-provenance",
           "source_agent": str(Path(source).name),
           "source_fingerprint": fp,
           "files": dict(sorted(entries.items()))}
    out = Path(bundle) / MANIFEST
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(man, indent=2, sort_keys=True) + "\n")
    return man


def check(bundle, source=None):
    """Per-file verdicts. Never an aggregate 'mostly current'."""
    p = Path(bundle) / MANIFEST
    if not p.exists():
        return False, [("UNSTAMPED", "<bundle>", "no provenance manifest — this bundle's "
                        "origin cannot be established, which is not the same as it being "
                        "fine")]
    man = json.loads(p.read_text())
    rows, ok = [], True
    now = source_fingerprint(source) if source else None

    if now and now != man.get("source_fingerprint"):
        ok = False
        rows.append(("STALE", "<source>",
                     f"the agent changed after this was forged "
                     f"(stamped {man['source_fingerprint'][:12]}… now {now[:12]}…) — "
                     f"every file below is suspect regardless of its own hash"))

    on_disk = dict(_files(bundle))
    for rel, want in man.get("files", {}).items():
        if rel not in on_disk:
            rows.append(("MISSING", rel, "expected by the manifest, not on disk"))
            ok = False
            continue
        got = hashlib.sha256(on_disk[rel].read_bytes()).hexdigest()
        if got != want:
            rows.append(("HAND-EDITED", rel,
                         "content changed since forging; the edit will be lost on the "
                         "next forge — re-forge from source instead"))
            ok = False
        else:
            rows.append(("current", rel, ""))
    for rel in on_disk:
        if rel not in man.get("files", {}):
            rows.append(("UNSTAMPED", rel, "present but not in the manifest — added by "
                                           "hand, or forged by a different tool"))
            ok = False
    return ok, rows


def render(ok, rows):
    order = {"STALE": 0, "HAND-EDITED": 1, "MISSING": 2, "UNSTAMPED": 3, "current": 4}
    rows = sorted(rows, key=lambda r: (order.get(r[0], 9), r[1]))
    out = []
    for state, rel, why in rows:
        out.append(f"  {state:<12} {rel}" + (f"  — {why}" if why else ""))
    out.append("")
    out.append("✓ bundle matches its source" if ok else
               "✗ DRIFT — re-forge from source. A generated file is not a place to keep "
               "work: the source is authoritative, so a hand-edit there is already lost.")
    return "\n".join(out)


class ForgeProvenanceAgent(BasicAgent):
    def __init__(self):
        self.name = "forge_provenance"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "description": "stamp | check | toast"},
                    "bundle": {"type": "string",
                               "description": "the forged workspace directory"},
                    "source": {"type": "string",
                               "description": "path to the source RAPP agent .py"},
                },
                "required": ["action", "bundle"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kw):
        action = str(kw.get("action", "check")).lower()
        bundle = kw.get("bundle")
        source = kw.get("source")
        if not bundle or not os.path.isdir(os.path.expanduser(bundle)):
            return f"no such bundle: {bundle}"
        bundle = os.path.expanduser(bundle)
        if action == "stamp":
            if not source:
                return "stamp needs the source agent path"
            m = stamp(bundle, os.path.expanduser(source))
            return (f"stamped {len(m['files'])} file(s) from {m['source_agent']}\n"
                    f"  fingerprint {m['source_fingerprint'][:16]}…\n"
                    f"  manifest    {MANIFEST}")
        ok, rows = check(bundle, os.path.expanduser(source) if source else None)
        if action == "toast":
            doomed = [r for r in rows if r[0] in ("HAND-EDITED", "UNSTAMPED")]
            if not doomed:
                return "nothing would be lost by re-forging."
            return ("a re-forge would DISCARD these local changes:\n"
                    + "\n".join(f"  {r[1]}  ({r[0]})" for r in doomed)
                    + "\n\nCopy anything worth keeping into the SOURCE agent first.")
        return render(ok, rows)


if __name__ == "__main__":
    import sys
    a = ForgeProvenanceAgent()
    print(a.perform(action=sys.argv[1] if len(sys.argv) > 1 else "check",
                    bundle=sys.argv[2] if len(sys.argv) > 2 else ".",
                    source=sys.argv[3] if len(sys.argv) > 3 else None))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
