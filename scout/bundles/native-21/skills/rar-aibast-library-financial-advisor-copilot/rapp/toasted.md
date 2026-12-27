---
name: "rar-aibast-library-financial-advisor-copilot"
description: "Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/financial_advisor_copilot", "rar_sha256": "de45f86869c8355e5c9b29414a14d6c4bae8b9755c740126849ed0381d4f1745", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["advisor", "portfolio", "investment", "compliance", "financial_services"]}
---

Financial Advisor Agent — Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/financial_advisor_copilot_stack/financial_advisor_copilot_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `financial_advisor_copilot_agent.py` and embedded as the fenced Python below (sha256 de45f86869c8355e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `financial_advisor_copilot_agent.py` first:

```bash
python3 financial_advisor_copilot_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 financial_advisor_copilot_agent.py   # or on stdin
python3 financial_advisor_copilot_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/financial_advisor_copilot_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/financial_advisor_copilot_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/financial_advisor_copilot/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Financial Advisor Agent — Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/financial_advisor_copilot_stack/financial_advisor_copilot_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/financial_advisor_copilot',
    "version": '3.0.0',
    "display_name": 'Financial Advisor Agent',
    "description": 'Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance.',
    "author": 'AIBAST',
    "tags": ['advisor', 'portfolio', 'investment', 'compliance', 'financial_services'],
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
        "upstream_slug": 'financial-advisor-copilot',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/financial_advisor_copilot_stack/financial_advisor_copilot_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4fc653fd82c81c94',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/financial_advisor_copilot_stack/financial_advisor_copilot_agent.py'},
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


class FinancialAdvisorCopilot(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FinancialAdvisorCopilot'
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
    print(FinancialAdvisorCopilot().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
