---
name: "rar-aibast-library-utility-billing-assistance"
description: "Points to \"Utility Billing and Assistance Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/utility_billing_assistance", "rar_sha256": "2bb08b6aca3fccffb7e59c0f7c130b6b084c34b41cab41e497ce85c8784eb655", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["utility", "billing", "water", "payment", "assistance", "municipal"]}
---

Utility Billing and Assistance Agent — Points to "Utility Billing and Assistance Agent" in "AIBAST Agents Library" and doesn't do it itself: Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `utility_billing_assistance_agent.py` and embedded as the fenced Python below (sha256 2bb08b6aca3fccff…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `utility_billing_assistance_agent.py` first:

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
Utility Billing and Assistance Agent — Points to "Utility Billing and Assistance Agent" in "AIBAST Agents Library" and doesn't do it itself: Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Utility Billing and Assistance Agent',
    "description": 'Points to "Utility Billing and Assistance Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Review synthetic municipal utility accounts for billing questions, smart-meter usage anomalies, draft payment-plan options, and preliminary assistance-program screening. The agent never adjusts a bill, enrolls a resident, starts a payment plan, schedules a repair, or changes an account; authorized utility staff must approve actions through future authenticated tools.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(UtilityBillingAssistance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
