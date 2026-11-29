---
name: "rar-aibast-library-financial-advisor-copilot"
description: "Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/financial_advisor_copilot", "rar_sha256": "de45f86869c8355e5c9b29414a14d6c4bae8b9755c740126849ed0381d4f1745", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["advisor", "portfolio", "investment", "compliance", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/financial_advisor_copilot`. The original RAPP
agent is preserved byte-for-byte in `financial_advisor_copilot_agent.py` and in the RCI capsule.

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
