---
name: "rar-aibast-library-customer-loyalty-rewards"
description: "Points to \"Customer Loyalty and Rewards Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/customer_loyalty_rewards", "rar_sha256": "4502592d393dc2f5b69419218c6c9bb253faa7c0ef2805227689aedf410c7e6c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["loyalty", "rewards", "points", "retention", "churn", "win_back", "tier", "b2c"]}
---

Customer Loyalty and Rewards Agent — Points to "Customer Loyalty and Rewards Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `customer_loyalty_rewards_agent.py` and embedded as the fenced Python below (sha256 4502592d393dc2f5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `customer_loyalty_rewards_agent.py` first:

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
Customer Loyalty and Rewards Agent — Points to "Customer Loyalty and Rewards Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Customer Loyalty and Rewards Agent',
    "description": 'Points to "Customer Loyalty and Rewards Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Provide synthetic loyalty insights: churn-risk segments, top at-risk members, win-back offer drafts, launch-ready campaign plans with projected results, program improvements, points summaries, reward options, and tier analysis, without contacting members or issuing or redeeming benefits.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CustomerLoyaltyRewards().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
