---
name: "rar-aibast-library-field-service-dispatch"
description: "Points to \"Field Service Dispatch Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/field_service_dispatch", "rar_sha256": "5d0693d48a902bbf3ab949538209ffecf79f8b8837e3f32a2b7974d8b9e2c8bd", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["field_service", "dispatch", "routing", "technicians", "emergency", "energy"]}
---

Field Service Dispatch Agent — Points to "Field Service Dispatch Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
      "type": "string"
    },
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `field_service_dispatch_agent.py` and embedded as the fenced Python below (sha256 5d0693d48a902bbf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `field_service_dispatch_agent.py` first:

```bash
python3 field_service_dispatch_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 field_service_dispatch_agent.py   # or on stdin
python3 field_service_dispatch_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/field_service_dispatch_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/field_service_dispatch_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/field_service_dispatch/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Field Service Dispatch Agent — Points to "Field Service Dispatch Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/field_service_dispatch',
    "version": '3.2.1',
    "display_name": 'Field Service Dispatch Agent',
    "description": 'Points to "Field Service Dispatch Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow\'s job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…',
    "author": 'AIBAST',
    "tags": ['field_service', 'dispatch', 'routing', 'technicians', 'emergency', 'energy'],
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
        "upstream_slug": 'field-service-dispatch',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2b7c977dcb2573f4',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FieldServiceDispatch(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FieldServiceDispatch'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(FieldServiceDispatch().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
