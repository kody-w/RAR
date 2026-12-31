---
name: "rar-aibast-library-customer-sentiment-churn"
description: "Points to \"Customer Sentiment and Churn Prediction Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/customer_sentiment_churn", "rar_sha256": "fff9d3b3250a22fb9c2711bbe1f262d0e92ecd9bd3c6bf94c3e00908be328343", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["sentiment", "churn", "retention", "nps", "analytics", "financial_services"]}
---

Customer Sentiment and Churn Prediction Agent — Points to "Customer Sentiment and Churn Prediction Agent" in "AIBAST Agents Library" and doesn't do it itself: Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `customer_sentiment_churn_agent.py` and embedded as the fenced Python below (sha256 fff9d3b3250a22fb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `customer_sentiment_churn_agent.py` first:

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
Customer Sentiment and Churn Prediction Agent — Points to "Customer Sentiment and Churn Prediction Agent" in "AIBAST Agents Library" and doesn't do it itself: Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Customer Sentiment and Churn Prediction Agent',
    "description": 'Points to "Customer Sentiment and Churn Prediction Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Deliver AI-powered sentiment intelligence that detects churn risk early and enables proactive retention strategies.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CustomerSentimentChurn().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
