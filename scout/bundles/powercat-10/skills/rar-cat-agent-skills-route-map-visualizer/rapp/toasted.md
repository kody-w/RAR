---
name: "rar-cat-agent-skills-route-map-visualizer"
description: "Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine \u2014 road geometry rendered directly when provided, or OSRM used browser-side as\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/route_map_visualizer", "rar_sha256": "5e06441d2e84b0c3fe3091c34dd3ad2537bf66c95f482d586430516104951663", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Nazish Qasim", "tags": ["maps", "routing", "visualization", "openstreetmap", "python", "leaflet", "geojson", "kml"]}
---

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
