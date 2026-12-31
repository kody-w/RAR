---
name: "rar-aibast-library-time-entry-billing"
description: "Points to \"Time and Entry Billing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/time_entry_billing", "rar_sha256": "d570c56ea7df779a0e987a9c14086128f8ddc9526af64fe8bed620d42b016d0b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["billing", "time_entry", "invoicing", "audit", "professional_services"]}
---

Time and Entry Billing Agent — Points to "Time and Entry Billing Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `time_entry_billing_agent.py` and embedded as the fenced Python below (sha256 d570c56ea7df779a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `time_entry_billing_agent.py` first:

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
Time and Entry Billing Agent — Points to "Time and Entry Billing Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Time and Entry Billing Agent',
    "description": 'Points to "Time and Entry Billing Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate month-end billing cycles to accelerate invoicing, reduce risk, and ensure audit-ready compliance.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(TimeEntryBilling().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
