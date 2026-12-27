---
name: "rar-aibast-library-account-risk-assessment"
description: "Assesses deal risk, churn probability, and financial health with mitigation recommendations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_risk_assessment", "rar_sha256": "09bebf1436e78bf990ace173cdb52c52d88a17504e69965881490d9989f76ed4", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "risk_assessment", "churn_prediction", "deal_risk"]}
---

Account Risk Assessment — Assesses deal risk, churn probability, and financial health with mitigation recommendations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/risk_assessment_agent.py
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `account_risk_assessment_agent.py` and embedded as the fenced Python below (sha256 09bebf1436e78bf9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `account_risk_assessment_agent.py` first:

```bash
python3 account_risk_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 account_risk_assessment_agent.py   # or on stdin
python3 account_risk_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/account_risk_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/account_risk_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/account_risk_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Account Risk Assessment — Assesses deal risk, churn probability, and financial health with mitigation recommendations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/risk_assessment_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/account_risk_assessment',
    "version": '3.0.0',
    "display_name": 'Account Risk Assessment',
    "description": 'Assesses deal risk, churn probability, and financial health with mitigation recommendations.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'risk_assessment', 'churn_prediction', 'deal_risk'],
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
        "upstream_slug": 'account-risk-assessment',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/risk_assessment_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '375fe169ce14129a',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/risk_assessment_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class AccountRiskAssessment(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AccountRiskAssessment'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(AccountRiskAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
