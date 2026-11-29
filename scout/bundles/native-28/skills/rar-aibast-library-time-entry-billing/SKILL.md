---
name: "rar-aibast-library-time-entry-billing"
description: "Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/time_entry_billing", "rar_sha256": "e001d049f4598ac017fbc099ade83dae7e3ad4505196e1d3615855c0522cfa33", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["billing", "time_entry", "invoicing", "audit", "professional_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/time_entry_billing`. The original RAPP
agent is preserved byte-for-byte in `time_entry_billing_agent.py` and in the RCI capsule.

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
