---
name: "rar-aibast-library-deal-stakeholder-engagement"
description: "Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_stakeholder_engagement", "rar_sha256": "5def8fadfac5c4e1cafa50cc434b5b65eb79af9f7b4e42c5a98a9744b5ab7885", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "stakeholder_engagement", "deal_progression", "relationships"]}
---

Stakeholder Engagement — Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stakeholder_engagement_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_stakeholder_engagement_agent.py` and embedded as the fenced Python below (sha256 5def8fadfac5c4e1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_stakeholder_engagement_agent.py` first:

```bash
python3 deal_stakeholder_engagement_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_stakeholder_engagement_agent.py   # or on stdin
python3 deal_stakeholder_engagement_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_stakeholder_engagement_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_stakeholder_engagement_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_stakeholder_engagement/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Stakeholder Engagement — Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stakeholder_engagement_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_stakeholder_engagement',
    "version": '3.0.0',
    "display_name": 'Stakeholder Engagement',
    "description": 'Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'stakeholder_engagement', 'deal_progression', 'relationships'],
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
        "upstream_slug": 'deal-stakeholder-engagement',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stakeholder_engagement_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '84302d03cef19f07',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stakeholder_engagement_agent.py'},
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


class DealStakeholderEngagement(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealStakeholderEngagement'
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
    print(DealStakeholderEngagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
