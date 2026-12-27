---
name: "rar-aibast-library-customer-loyalty-rewards"
description: "Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/customer_loyalty_rewards", "rar_sha256": "283d7e14c54ac926e1b84f396f32b64bb6be150d74ee5303c4de9371521981bd", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["loyalty", "rewards", "points", "retention", "churn", "win_back", "tier", "b2c"]}
---

Customer Loyalty and Rewards Agent — Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/customer_loyalty_rewards_stack/customer_loyalty_rewards_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `customer_loyalty_rewards_agent.py` and embedded as the fenced Python below (sha256 283d7e14c54ac926…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `customer_loyalty_rewards_agent.py` first:

```bash
python3 customer_loyalty_rewards_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 customer_loyalty_rewards_agent.py   # or on stdin
python3 customer_loyalty_rewards_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/customer_loyalty_rewards_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/customer_loyalty_rewards_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/customer_loyalty_rewards/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Customer Loyalty and Rewards Agent — Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/customer_loyalty_rewards_stack/customer_loyalty_rewards_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/customer_loyalty_rewards',
    "version": '3.1.0',
    "display_name": 'Customer Loyalty and Rewards Agent',
    "description": 'Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits.',
    "author": 'AIBAST',
    "tags": ['loyalty', 'rewards', 'points', 'retention', 'churn', 'win_back', 'tier', 'b2c'],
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
        "upstream_slug": 'customer-loyalty-rewards',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/customer_loyalty_rewards_stack/customer_loyalty_rewards_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '3c1ba29720ccd88b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2c_sales_stacks/customer_loyalty_rewards_stack/customer_loyalty_rewards_agent.py'},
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


class CustomerLoyaltyRewards(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CustomerLoyaltyRewards'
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
    print(CustomerLoyaltyRewards().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
