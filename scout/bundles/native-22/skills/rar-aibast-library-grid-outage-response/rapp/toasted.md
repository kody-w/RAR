---
name: "rar-aibast-library-grid-outage-response"
description: "Points to \"Grid Outage Response Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/grid_outage_response", "rar_sha256": "c414c1dfcb5d465a5251046694580179091eb9e2082766995e328dd87c16c863", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["energy", "utilities", "outage", "saidi", "saifi", "field_service", "reliability"]}
---

Grid Outage Response Agent — Points to "Grid Outage Response Agent" in "AIBAST Agents Library" and doesn't do it itself: Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_outage_response_stack/grid_outage_response_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `grid_outage_response_agent.py` and embedded as the fenced Python below (sha256 c414c1dfcb5d465a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `grid_outage_response_agent.py` first:

```bash
python3 grid_outage_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 grid_outage_response_agent.py   # or on stdin
python3 grid_outage_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/grid_outage_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/grid_outage_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/grid_outage_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Grid Outage Response Agent — Points to "Grid Outage Response Agent" in "AIBAST Agents Library" and doesn't do it itself: Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_outage_response_stack/grid_outage_response_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/grid_outage_response',
    "version": '3.0.1',
    "display_name": 'Grid Outage Response Agent',
    "description": 'Points to "Grid Outage Response Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance.',
    "author": 'AIBAST',
    "tags": ['energy', 'utilities', 'outage', 'saidi', 'saifi', 'field_service', 'reliability'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'grid-outage-response',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_outage_response_stack/grid_outage_response_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'be87a549ac09840c',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/grid_outage_response_stack/grid_outage_response_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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


class GridOutageResponse(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GridOutageResponse'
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
    print(GridOutageResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
