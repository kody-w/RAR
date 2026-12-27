---
name: "rar-aibast-library-stakeholder-intelligence"
description: "Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/stakeholder_intelligence", "rar_sha256": "89cab2787ed9c92c24e977cd1dd97178928a8cee83e2379b2c2475fd13b65f3c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "stakeholder_mapping", "org_chart", "buying_committee"]}
---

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
