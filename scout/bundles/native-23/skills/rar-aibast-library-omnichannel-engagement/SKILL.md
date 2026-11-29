---
name: "rar-aibast-library-omnichannel-engagement"
description: "Unify one customer's interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/omnichannel_engagement", "rar_sha256": "12145e42b58d21f5ac8f5727d098cf096694fca2b72cd2b72de5e4c050529ffd", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["omnichannel", "engagement", "journey", "attribution", "campaign", "b2c"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/omnichannel_engagement`. The original RAPP
agent is preserved byte-for-byte in `omnichannel_engagement_agent.py` and in the RCI capsule.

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

Omnichannel Engagement Agent — Unify one customer's interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/omnichannel_engagement_stack/omnichannel_engagement_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `omnichannel_engagement_agent.py` and embedded as the fenced Python below (sha256 12145e42b58d21f5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `omnichannel_engagement_agent.py` first:

```bash
python3 omnichannel_engagement_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 omnichannel_engagement_agent.py   # or on stdin
python3 omnichannel_engagement_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/omnichannel_engagement_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/omnichannel_engagement_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/omnichannel_engagement/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Omnichannel Engagement Agent — Unify one customer's interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/omnichannel_engagement_stack/omnichannel_engagement_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/omnichannel_engagement',
    "version": '3.0.0',
    "display_name": 'Omnichannel Engagement Agent',
    "description": "Unify one customer's interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics.",
    "author": 'AIBAST',
    "tags": ['omnichannel', 'engagement', 'journey', 'attribution', 'campaign', 'b2c'],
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
        "upstream_slug": 'omnichannel-engagement',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/omnichannel_engagement_stack/omnichannel_engagement_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'acb97d3c3c92bf22',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2c_sales_stacks/omnichannel_engagement_stack/omnichannel_engagement_agent.py'},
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


class OmnichannelEngagement(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'OmnichannelEngagement'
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
    print(OmnichannelEngagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
