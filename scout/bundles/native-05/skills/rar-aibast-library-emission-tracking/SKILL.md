---
name: "rar-aibast-library-emission-tracking"
description: "Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/emission_tracking", "rar_sha256": "e13765942ae7f11ce6ec1ceb4bec37d6790cb629f2d9b0522757c0d77e43458e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["emissions", "carbon", "compliance", "ghg", "sustainability", "energy"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/emission_tracking`. The original RAPP
agent is preserved byte-for-byte in `emission_tracking_agent.py` and in the RCI capsule.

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
