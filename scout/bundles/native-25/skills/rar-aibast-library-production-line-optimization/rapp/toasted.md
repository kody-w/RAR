---
name: "rar-aibast-library-production-line-optimization"
description: "Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/production_line_optimization", "rar_sha256": "d3071847fb9018b8afd3539759e65348c3b69dd3fe4b8859eb90df980507de9d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["production", "oee", "bottleneck", "throughput", "manufacturing"]}
---

Product Line Optimization Agent — Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/production_line_optimization_stack/production_line_optimization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `production_line_optimization_agent.py` and embedded as the fenced Python below (sha256 d3071847fb9018b8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `production_line_optimization_agent.py` first:

```bash
python3 production_line_optimization_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 production_line_optimization_agent.py   # or on stdin
python3 production_line_optimization_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/production_line_optimization_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/production_line_optimization_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/production_line_optimization/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Product Line Optimization Agent — Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/production_line_optimization_stack/production_line_optimization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/production_line_optimization',
    "version": '3.2.0',
    "display_name": 'Product Line Optimization Agent',
    "description": 'Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.',
    "author": 'AIBAST',
    "tags": ['production', 'oee', 'bottleneck', 'throughput', 'manufacturing'],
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
        "upstream_slug": 'production-line-optimization',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/production_line_optimization_stack/production_line_optimization_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '70e75e91af89c462',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/production_line_optimization_stack/production_line_optimization_agent.py'},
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


class ProductionLineOptimization(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProductionLineOptimization'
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
    print(ProductionLineOptimization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
