---
name: "rar-aibast-library-cross-selling"
description: "Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/cross_selling", "rar_sha256": "722ef3f7570d44d1881dd6e4d53039144af06201953c3978c4f9b23dfc2debde", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["cross_sell", "upsell", "revenue", "product_affinity", "recommendations"]}
---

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
