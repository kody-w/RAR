---
name: "rar-aibast-library-utility-billing-assistance"
description: "Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/utility_billing_assistance", "rar_sha256": "13cd1695411260e2b01d8d95472ea273111895eaf753f3547e6b159314d49820", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["utility", "billing", "water", "payment", "assistance", "municipal"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/utility_billing_assistance`. The original RAPP
agent is preserved byte-for-byte in `utility_billing_assistance_agent.py` and in the RCI capsule.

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
