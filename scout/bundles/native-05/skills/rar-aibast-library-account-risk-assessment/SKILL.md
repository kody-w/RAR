---
name: "rar-aibast-library-account-risk-assessment"
description: "Assesses deal risk, churn probability, and financial health with mitigation recommendations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_risk_assessment", "rar_sha256": "09bebf1436e78bf990ace173cdb52c52d88a17504e69965881490d9989f76ed4", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "risk_assessment", "churn_prediction", "deal_risk"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/account_risk_assessment`. The original RAPP
agent is preserved byte-for-byte in `account_risk_assessment_agent.py` and in the RCI capsule.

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
