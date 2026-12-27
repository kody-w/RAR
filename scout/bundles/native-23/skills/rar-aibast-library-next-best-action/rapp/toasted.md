---
name: "rar-aibast-library-next-best-action"
description: "Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/next_best_action", "rar_sha256": "28f4c6dc1a23242454a702bcc8b2af389085c155dd7841495ae95deb84c7cf35", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "next_best_action", "deal_progression", "recommendations"]}
---

Next Best Action — Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/next_best_action_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `next_best_action_agent.py` and embedded as the fenced Python below (sha256 28f4c6dc1a232424…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `next_best_action_agent.py` first:

```bash
python3 next_best_action_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 next_best_action_agent.py   # or on stdin
python3 next_best_action_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/next_best_action_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/next_best_action_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/next_best_action/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Next Best Action — Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/next_best_action_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/next_best_action',
    "version": '3.0.0',
    "display_name": 'Next Best Action',
    "description": 'Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'next_best_action', 'deal_progression', 'recommendations'],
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
        "upstream_slug": 'next-best-action',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/next_best_action_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '385e665601e977f8',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/next_best_action_agent.py'},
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


class NextBestAction(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'NextBestAction'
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
    print(NextBestAction().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
