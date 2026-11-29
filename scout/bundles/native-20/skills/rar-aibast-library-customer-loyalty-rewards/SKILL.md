---
name: "rar-aibast-library-customer-loyalty-rewards"
description: "Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/customer_loyalty_rewards", "rar_sha256": "283d7e14c54ac926e1b84f396f32b64bb6be150d74ee5303c4de9371521981bd", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["loyalty", "rewards", "points", "retention", "churn", "win_back", "tier", "b2c"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/customer_loyalty_rewards`. The original RAPP
agent is preserved byte-for-byte in `customer_loyalty_rewards_agent.py` and in the RCI capsule.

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
