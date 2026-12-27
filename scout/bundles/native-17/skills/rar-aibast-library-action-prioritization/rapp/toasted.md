---
name: "rar-aibast-library-action-prioritization"
description: "Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/action_prioritization", "rar_sha256": "03fafd53319641344c96ecbe0221fd0c6528eab7750f15f89e27c39ba724bf3b", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "action_prioritization", "planning", "resource_allocation"]}
---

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
