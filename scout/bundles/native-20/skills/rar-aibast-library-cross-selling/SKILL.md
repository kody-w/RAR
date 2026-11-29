---
name: "rar-aibast-library-cross-selling"
description: "Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/cross_selling", "rar_sha256": "722ef3f7570d44d1881dd6e4d53039144af06201953c3978c4f9b23dfc2debde", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["cross_sell", "upsell", "revenue", "product_affinity", "recommendations"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/cross_selling`. The original RAPP
agent is preserved byte-for-byte in `cross_selling_agent.py` and in the RCI capsule.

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

Cross Selling Opportunities Agent — Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cross_selling_agent.py` and embedded as the fenced Python below (sha256 722ef3f7570d44d1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cross_selling_agent.py` first:

```bash
python3 cross_selling_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cross_selling_agent.py   # or on stdin
python3 cross_selling_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/cross_selling_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cross_selling_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/cross_selling/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Cross Selling Opportunities Agent — Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/cross_selling',
    "version": '3.0.0',
    "display_name": 'Cross Selling Opportunities Agent',
    "description": 'Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships.',
    "author": 'AIBAST',
    "tags": ['cross_sell', 'upsell', 'revenue', 'product_affinity', 'recommendations'],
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
        "upstream_slug": 'cross-selling',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'b286385a062133cd',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py'},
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


class CrossSelling(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CrossSelling'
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
    print(CrossSelling().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
