---
name: "rar-aibast-library-customer-sentiment-churn"
description: "Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/customer_sentiment_churn", "rar_sha256": "4c9a853db97311e7245621b083f3de884a306a7b6d31ca2d20d64addacb27008", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["sentiment", "churn", "retention", "nps", "analytics", "financial_services"]}
---

Customer Sentiment and Churn Prediction Agent — Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/customer_sentiment_churn_stack/customer_sentiment_churn_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `customer_sentiment_churn_agent.py` and embedded as the fenced Python below (sha256 4c9a853db97311e7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `customer_sentiment_churn_agent.py` first:

```bash
python3 customer_sentiment_churn_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 customer_sentiment_churn_agent.py   # or on stdin
python3 customer_sentiment_churn_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/customer_sentiment_churn_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/customer_sentiment_churn_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/customer_sentiment_churn/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Customer Sentiment and Churn Prediction Agent — Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/customer_sentiment_churn_stack/customer_sentiment_churn_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/customer_sentiment_churn',
    "version": '3.1.0',
    "display_name": 'Customer Sentiment and Churn Prediction Agent',
    "description": 'Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies.',
    "author": 'AIBAST',
    "tags": ['sentiment', 'churn', 'retention', 'nps', 'analytics', 'financial_services'],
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
        "upstream_slug": 'customer-sentiment-churn',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/customer_sentiment_churn_stack/customer_sentiment_churn_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'e380543b8d37d3d2',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/customer_sentiment_churn_stack/customer_sentiment_churn_agent.py'},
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


class CustomerSentimentChurn(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CustomerSentimentChurn'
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
    print(CustomerSentimentChurn().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
