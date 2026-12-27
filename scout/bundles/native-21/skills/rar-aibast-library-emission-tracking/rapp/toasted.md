---
name: "rar-aibast-library-emission-tracking"
description: "Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/emission_tracking", "rar_sha256": "e13765942ae7f11ce6ec1ceb4bec37d6790cb629f2d9b0522757c0d77e43458e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["emissions", "carbon", "compliance", "ghg", "sustainability", "energy"]}
---

Emissions Tracking Agent — Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/emission_tracking_stack/emission_tracking_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `emission_tracking_agent.py` and embedded as the fenced Python below (sha256 e13765942ae7f11c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `emission_tracking_agent.py` first:

```bash
python3 emission_tracking_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 emission_tracking_agent.py   # or on stdin
python3 emission_tracking_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/emission_tracking_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/emission_tracking_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/emission_tracking/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Emissions Tracking Agent — Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/emission_tracking_stack/emission_tracking_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/emission_tracking',
    "version": '3.1.0',
    "display_name": 'Emissions Tracking Agent',
    "description": 'Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic…',
    "author": 'AIBAST',
    "tags": ['emissions', 'carbon', 'compliance', 'ghg', 'sustainability', 'energy'],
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
        "upstream_slug": 'emission-tracking',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/emission_tracking_stack/emission_tracking_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '468ff89a9fe7f410',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/emission_tracking_stack/emission_tracking_agent.py'},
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.75, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EmissionTracking(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EmissionTracking'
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
    print(EmissionTracking().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
