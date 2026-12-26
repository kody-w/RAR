---
name: "rar-cat-agent-skills-route-map-visualizer"
description: "Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine \u2014 road geometry rendered directly when provided, or OSRM used browser-side as\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/route_map_visualizer", "rar_sha256": "5e06441d2e84b0c3fe3091c34dd3ad2537bf66c95f482d586430516104951663", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Nazish Qasim", "tags": ["maps", "routing", "visualization", "openstreetmap", "python", "leaflet", "geojson", "kml"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/route_map_visualizer`. The original RAPP
agent is preserved byte-for-byte in `route_map_visualizer_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

Route Map Visualizer — Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine — road geometry rendered directly when provided, or OSRM used browser-side as…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/route-map-visualizer/
  Upstream author: Nazish Qasim
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "operation": {
      "description": "What to do: run, plan, checklist, describe.",
      "enum": [
        "run",
        "plan",
        "checklist",
        "describe"
      ],
      "type": "string"
    },
    "subject": {
      "description": "What to apply this capability to.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `route_map_visualizer_agent.py` and embedded as the fenced Python below (sha256 5e06441d2e84b0c3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `route_map_visualizer_agent.py` first:

```bash
python3 route_map_visualizer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 route_map_visualizer_agent.py   # or on stdin
python3 route_map_visualizer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/route_map_visualizer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/route_map_visualizer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/route_map_visualizer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Route Map Visualizer — Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine — road geometry rendered directly when provided, or OSRM used browser-side as…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/route-map-visualizer/
  Upstream author: Nazish Qasim
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/route_map_visualizer',
    "version": '3.0.3',
    "display_name": 'Route Map Visualizer',
    "description": 'Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine — road geometry rendered directly when provided, or OSRM used browser-side as…',
    "author": 'Nazish Qasim',
    "tags": ['maps', 'routing', 'visualization', 'openstreetmap', 'python', 'leaflet', 'geojson', 'kml'],
    "category": 'devtools',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'route-map-visualizer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/route-map-visualizer/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '0f5d69923c4a5e4c',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


# The toasted capability, generated by @kody-w/skill_toaster_agent. A licensed
# recipe entry carries the upstream recipe verbatim (with attribution) in
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class RouteMapVisualizer(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RouteMapVisualizer'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── helpers ─────────────────────────────────────────────────────────

    def _subject(self, kwargs):
        for key in ("subject", "input", "target", "topic"):
            value = str(kwargs.get(key) or "").strip()
            if value:
                return value
        return ""

    def _header(self, subject):
        label = subject or f"<no {_SPEC['subject_label']} supplied>"
        return f"{_SPEC['verb']}: {label}"

    def _context(self, kwargs):
        extras = []
        for key in _SPEC["params"]:
            if key == "subject":
                continue
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _plan(self, subject, kwargs):
        lines = [self._header(subject)]
        extras = self._context(kwargs)
        if extras:
            lines += ["", "Context:"] + [f"  {e}" for e in extras]
        lines += ["", "Procedure:"]
        lines += [f"  {i}. {step}" for i, step in enumerate(_SPEC["steps"], 1)]
        if not subject:
            lines += [
                "",
                f"Pass subject=\u0022...\u0022 to bind this procedure to a "
                f"specific {_SPEC['subject_label']}.",
            ]
        return lines

    def _checklist(self):
        return ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]]

    def _provenance(self):
        src = __manifest__["source"]
        lines = [
            f"{__manifest__['display_name']} (v{__manifest__['version']})",
            "",
            __manifest__["description"],
            "",
            f"Capability shape: {_SPEC['archetype']} "
            f"(confidence {_SPEC['confidence']})",
        ]
        platforms = __manifest__.get("platforms") or []
        if platforms:
            lines.append("Runs on:          " + ", ".join(platforms))
        lines += [
            "",
            f"Indexed from:     {src['source_name']}",
            f"Upstream entry:   {src['upstream_url']}",
            f"Upstream author:  {__manifest__['author']}",
            "",
            "RAR indexes this capability and implements its method; the "
            "upstream library remains the authority for its own instructions. "
            "Open the link above to get those from the source.",
        ]
        return lines

    # ── recipe entries: the upstream recipe, verbatim, deterministic ─────

    def _recipe_context(self, kwargs):
        extras = []
        subject = self._subject(kwargs)
        if subject:
            extras.append(f"subject: {subject}")
        for key in _SPEC["params"]:
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _recipe_prompt(self, kwargs):
        r = _SPEC["recipe"]
        lines = [r["prompt"]]
        extras = self._recipe_context(kwargs)
        if extras:
            lines += ["", "Context supplied by the caller:"] + [f"- {e}" for e in extras]
        return lines

    def _recipe_attribution(self):
        src = __manifest__["source"]
        r = _SPEC["recipe"]
        who = ", ".join(r.get("authors") or []) or __manifest__["author"]
        return [
            f"Recipe: {__manifest__['display_name']} — by {who}, {src['source_name']} "
            f"({src['license']}). Source: {src['upstream_url']}",
        ]

    def _perform_recipe(self, op, kwargs):
        r = _SPEC["recipe"]
        ref = _SPEC.get("refinement") or {}
        if op == "prompt":
            return "\n".join(self._recipe_prompt(kwargs) + [""] + self._recipe_attribution())
        if op == "plan":
            lines = [f"Steps for {__manifest__['display_name']} on {r['platform']}:"]
            lines += [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "checklist":
            lines = ["Before you run it:"] + [f"  [ ] {p}" for p in r["prerequisites"]]
            if r.get("expected_output"):
                lines += ["", "Done when:", f"  [ ] {r['expected_output']}"]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "describe":
            lines = self._provenance()
            if ref.get("when_to_use"):
                lines += ["", f"When to use: {ref['when_to_use']}"]
            if ref.get("example_request"):
                lines += [f"Ask for it like: {ref['example_request']}"]
            if ref.get("inputs"):
                lines += ["", "It will ask you for:"] + [f"  - {i['name']}: {i['description']}" for i in ref["inputs"]]
            if r.get("business_value"):
                lines += ["", f"Why it matters: {r['business_value']}"]
            return "\n".join(lines)
        if op == "run":
            lines = [f"{__manifest__['display_name']} — run on {r['platform']}", ""]
            if r.get("what_it_does"):
                lines += [r["what_it_does"], ""]
            lines += [f"Prompt (paste into {r['platform']}):", ""] + self._recipe_prompt(kwargs) + [""]
            lines += ["Procedure:"] + [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)] + [""]
            lines += ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]] + [""]
            lines += [f"Deliverable: {_SPEC['deliverable']}", ""]
            if r.get("tenant_caveat"):
                lines += [f"Verified upstream: {r['tenant_caveat']}", ""]
            return "\n".join(lines + self._recipe_attribution())
        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )

    # ── entry point ─────────────────────────────────────────────────────

    def perform(self, **kwargs):
        """Run the toasted capability. Always returns a string."""
        op = str(kwargs.get("operation") or "run").strip().lower()
        subject = self._subject(kwargs)

        if _SPEC.get("recipe"):
            return self._perform_recipe(op, kwargs)

        if op == "describe":
            return "\n".join(self._provenance())

        if op == "checklist":
            return "\n".join([self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._plan(subject, kwargs))

        if op == "run":
            lines = self._plan(subject, kwargs)
            lines += [""] + self._checklist()
            lines += ["", f"Deliverable: {_SPEC['deliverable']}"]
            lines += ["", f"Source: {__manifest__['source']['upstream_url']}"]
            return "\n".join(lines)

        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )


if __name__ == "__main__":
    print(RouteMapVisualizer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
