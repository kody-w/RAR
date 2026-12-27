---
name: "rar-aibast-library-time-entry-billing"
description: "Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/time_entry_billing", "rar_sha256": "e001d049f4598ac017fbc099ade83dae7e3ad4505196e1d3615855c0522cfa33", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["billing", "time_entry", "invoicing", "audit", "professional_services"]}
---

Time and Entry Billing Agent — Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/time_entry_billing_stack/time_entry_billing_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `time_entry_billing_agent.py` and embedded as the fenced Python below (sha256 e001d049f4598ac0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `time_entry_billing_agent.py` first:

```bash
python3 time_entry_billing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 time_entry_billing_agent.py   # or on stdin
python3 time_entry_billing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/time_entry_billing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/time_entry_billing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/time_entry_billing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Time and Entry Billing Agent — Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/time_entry_billing_stack/time_entry_billing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/time_entry_billing',
    "version": '3.1.0',
    "display_name": 'Time and Entry Billing Agent',
    "description": 'Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance.',
    "author": 'AIBAST',
    "tags": ['billing', 'time_entry', 'invoicing', 'audit', 'professional_services'],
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
        "upstream_slug": 'time-entry-billing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/time_entry_billing_stack/time_entry_billing_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '899392b042cbb22a',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/professional_services_stacks/time_entry_billing_stack/time_entry_billing_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.8, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:audit', 'word:audit', 'word:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class TimeEntryBilling(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'TimeEntryBilling'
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
    print(TimeEntryBilling().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
