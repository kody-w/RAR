---
name: "rar-aibast-library-next-best-action"
description: "Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/next_best_action", "rar_sha256": "28f4c6dc1a23242454a702bcc8b2af389085c155dd7841495ae95deb84c7cf35", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "next_best_action", "deal_progression", "recommendations"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/next_best_action`. The original RAPP
agent is preserved byte-for-byte in `next_best_action_agent.py` and in the RCI capsule.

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
