---
name: "rar-aibast-library-production-line-optimization"
description: "Points to \"Product Line Optimization Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/production_line_optimization", "rar_sha256": "a3b05101afd0f9f3b8229a8ce1acf66d7fecdd6f460c7ddb5663eecb581c508c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["production", "oee", "bottleneck", "throughput", "manufacturing"]}
---

Product Line Optimization Agent — Points to "Product Line Optimization Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `production_line_optimization_agent.py` and embedded as the fenced Python below (sha256 a3b05101afd0f9f3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `production_line_optimization_agent.py` first:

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
Product Line Optimization Agent — Points to "Product Line Optimization Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.2.1',
    "display_name": 'Product Line Optimization Agent',
    "description": 'Points to "Product Line Optimization Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ProductionLineOptimization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
