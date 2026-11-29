---
name: "rar-aibast-library-stakeholder-intelligence"
description: "Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/stakeholder_intelligence", "rar_sha256": "89cab2787ed9c92c24e977cd1dd97178928a8cee83e2379b2c2475fd13b65f3c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "stakeholder_mapping", "org_chart", "buying_committee"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/stakeholder_intelligence`. The original RAPP
agent is preserved byte-for-byte in `stakeholder_intelligence_agent.py` and in the RCI capsule.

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

Stakeholder Intelligence — Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/stakeholder_intelligence_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `stakeholder_intelligence_agent.py` and embedded as the fenced Python below (sha256 89cab2787ed9c92c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `stakeholder_intelligence_agent.py` first:

```bash
python3 stakeholder_intelligence_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 stakeholder_intelligence_agent.py   # or on stdin
python3 stakeholder_intelligence_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/stakeholder_intelligence_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/stakeholder_intelligence_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/stakeholder_intelligence/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Stakeholder Intelligence — Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/stakeholder_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/stakeholder_intelligence',
    "version": '3.0.0',
    "display_name": 'Stakeholder Intelligence',
    "description": 'Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'stakeholder_mapping', 'org_chart', 'buying_committee'],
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
        "upstream_slug": 'stakeholder-intelligence',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/stakeholder_intelligence_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4a08e51961a62787',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/stakeholder_intelligence_agent.py'},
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


class StakeholderIntelligence(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StakeholderIntelligence'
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
    print(StakeholderIntelligence().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
