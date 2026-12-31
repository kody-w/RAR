---
name: "rar-aibast-library-payments-operations"
description: "Points to \"Payments Operations Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/payments_operations", "rar_sha256": "6885e225fa3a78381c8b3d31943411203300668297299d6e1f3f88d0e4e4e796", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["payments", "operations", "exceptions", "reconciliation", "financial_services"]}
---

Payments Operations Agent — Points to "Payments Operations Agent" in "AIBAST Agents Library" and doesn't do it itself: Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/payments_operations_stack/payments_operations_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `payments_operations_agent.py` and embedded as the fenced Python below (sha256 6885e225fa3a7838…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `payments_operations_agent.py` first:

```bash
python3 payments_operations_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 payments_operations_agent.py   # or on stdin
python3 payments_operations_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/payments_operations_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/payments_operations_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/payments_operations/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Payments Operations Agent — Points to "Payments Operations Agent" in "AIBAST Agents Library" and doesn't do it itself: Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/payments_operations_stack/payments_operations_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/payments_operations',
    "version": '3.1.1',
    "display_name": 'Payments Operations Agent',
    "description": 'Points to "Payments Operations Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while…',
    "author": 'AIBAST',
    "tags": ['payments', 'operations', 'exceptions', 'reconciliation', 'financial_services'],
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
        "upstream_slug": 'payments-operations',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/payments_operations_stack/payments_operations_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'ec5e9b4f3e2c583b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/payments_operations_stack/payments_operations_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PaymentsOperations(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PaymentsOperations'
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
    print(PaymentsOperations().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
