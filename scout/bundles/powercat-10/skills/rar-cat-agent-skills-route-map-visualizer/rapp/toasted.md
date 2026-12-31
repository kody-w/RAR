---
name: "rar-cat-agent-skills-route-map-visualizer"
description: "Points to \"Route Map Visualizer\" in \"CAT Agent Skills\" and doesn't do it itself: Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine \u2014 road geometry rendered directly when provided, or OSRM used browser-side as\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/route_map_visualizer", "rar_sha256": "d4495dca5ea5cc98fefb4bca879e4c37b1be6f382594e932772d361dddee2416", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Nazish Qasim", "tags": ["maps", "routing", "visualization", "openstreetmap", "python", "leaflet", "geojson", "kml"]}
---

Route Map Visualizer — Points to "Route Map Visualizer" in "CAT Agent Skills" and doesn't do it itself: Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine — road geometry rendered directly when provided, or OSRM used browser-side as…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `route_map_visualizer_agent.py` and embedded as the fenced Python below (sha256 d4495dca5ea5cc98…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `route_map_visualizer_agent.py` first:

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
Route Map Visualizer — Points to "Route Map Visualizer" in "CAT Agent Skills" and doesn't do it itself: Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine — road geometry rendered directly when provided, or OSRM used browser-side as…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Route Map Visualizer',
    "description": 'Points to "Route Map Visualizer" in "CAT Agent Skills" and doesn\'t do it itself: Visualize routes and locations on a map. Accepts pre-ordered stops with coordinates from upstream connectors (Azure Maps, Bing Maps, Dataverse, CRM) plus optional road geometry, leg distances, and durations. Produces PNG, interactive HTML (Leaflet/OSM), GeoJSON, KML, deep links, and QR codes. Fully offline Python engine — road geometry rendered directly when provided, or OSRM used browser-side as…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
