---
name: "rar-aibast-library-deal-stakeholder-engagement"
description: "Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_stakeholder_engagement", "rar_sha256": "5def8fadfac5c4e1cafa50cc434b5b65eb79af9f7b4e42c5a98a9744b5ab7885", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "stakeholder_engagement", "deal_progression", "relationships"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/deal_stakeholder_engagement`. The original RAPP
agent is preserved byte-for-byte in `deal_stakeholder_engagement_agent.py` and in the RCI capsule.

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
