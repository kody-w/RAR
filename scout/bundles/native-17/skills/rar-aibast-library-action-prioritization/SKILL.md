---
name: "rar-aibast-library-action-prioritization"
description: "Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/action_prioritization", "rar_sha256": "03fafd53319641344c96ecbe0221fd0c6528eab7750f15f89e27c39ba724bf3b", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "action_prioritization", "planning", "resource_allocation"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/action_prioritization`. The original RAPP
agent is preserved byte-for-byte in `action_prioritization_agent.py` and in the RCI capsule.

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

Action Prioritization — Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/action_prioritization_agent.py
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
      "type": "string"
    },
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `action_prioritization_agent.py` and embedded as the fenced Python below (sha256 03fafd5331964134…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `action_prioritization_agent.py` first:

```bash
python3 action_prioritization_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 action_prioritization_agent.py   # or on stdin
python3 action_prioritization_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/action_prioritization_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/action_prioritization_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/action_prioritization/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Action Prioritization — Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/action_prioritization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/action_prioritization',
    "version": '3.0.0',
    "display_name": 'Action Prioritization',
    "description": 'Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'action_prioritization', 'planning', 'resource_allocation'],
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
        "upstream_slug": 'action-prioritization',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/action_prioritization_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4dee64838a36f83d',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/action_prioritization_agent.py'},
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:planning'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class ActionPrioritization(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ActionPrioritization'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(ActionPrioritization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
