---
name: "rar-aibast-library-utility-billing-assistance"
description: "Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/utility_billing_assistance", "rar_sha256": "13cd1695411260e2b01d8d95472ea273111895eaf753f3547e6b159314d49820", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["utility", "billing", "water", "payment", "assistance", "municipal"]}
---

Utility Billing and Assistance Agent — Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/utility_billing_assistance_stack/utility_billing_assistance_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `utility_billing_assistance_agent.py` and embedded as the fenced Python below (sha256 13cd1695411260e2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `utility_billing_assistance_agent.py` first:

```bash
python3 utility_billing_assistance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 utility_billing_assistance_agent.py   # or on stdin
python3 utility_billing_assistance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/utility_billing_assistance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/utility_billing_assistance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/utility_billing_assistance/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Utility Billing and Assistance Agent — Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/utility_billing_assistance_stack/utility_billing_assistance_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/utility_billing_assistance',
    "version": '3.1.0',
    "display_name": 'Utility Billing and Assistance Agent',
    "description": 'Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools.',
    "author": 'AIBAST',
    "tags": ['utility', 'billing', 'water', 'payment', 'assistance', 'municipal'],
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
        "upstream_slug": 'utility-billing-assistance',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/utility_billing_assistance_stack/utility_billing_assistance_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'a7673bbc1438e21e',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/slg_government_stacks/utility_billing_assistance_stack/utility_billing_assistance_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class UtilityBillingAssistance(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'UtilityBillingAssistance'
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
    print(UtilityBillingAssistance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
