---
name: "rar-aibast-library-customer-sentiment-churn"
description: "Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/customer_sentiment_churn", "rar_sha256": "4c9a853db97311e7245621b083f3de884a306a7b6d31ca2d20d64addacb27008", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["sentiment", "churn", "retention", "nps", "analytics", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/customer_sentiment_churn`. The original RAPP
agent is preserved byte-for-byte in `customer_sentiment_churn_agent.py` and in the RCI capsule.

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
