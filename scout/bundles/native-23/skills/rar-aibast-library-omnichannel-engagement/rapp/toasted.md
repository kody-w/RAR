---
name: "rar-aibast-library-omnichannel-engagement"
description: "Unify one customer's interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/omnichannel_engagement", "rar_sha256": "12145e42b58d21f5ac8f5727d098cf096694fca2b72cd2b72de5e4c050529ffd", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["omnichannel", "engagement", "journey", "attribution", "campaign", "b2c"]}
---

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
