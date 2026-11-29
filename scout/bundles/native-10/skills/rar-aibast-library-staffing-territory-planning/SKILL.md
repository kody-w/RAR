---
name: "rar-aibast-library-staffing-territory-planning"
description: "Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/staffing_territory_planning", "rar_sha256": "d03cd9f8007706116bf6b04235c3fa1be4d7744c2f2779925332415502c34e78", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["professional_services", "staffing", "territory_planning", "market_sizing", "sales_planning"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/staffing_territory_planning`. The original RAPP
agent is preserved byte-for-byte in `staffing_territory_planning_agent.py` and in the RCI capsule.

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

Staffing Territory Planning Agent — Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/staffing_territory_planning_stack/staffing_territory_planning_agent.py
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `staffing_territory_planning_agent.py` and embedded as the fenced Python below (sha256 d03cd9f800770611…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `staffing_territory_planning_agent.py` first:

```bash
python3 staffing_territory_planning_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 staffing_territory_planning_agent.py   # or on stdin
python3 staffing_territory_planning_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/staffing_territory_planning_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/staffing_territory_planning_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/staffing_territory_planning/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Staffing Territory Planning Agent — Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/staffing_territory_planning_stack/staffing_territory_planning_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/staffing_territory_planning',
    "version": '3.0.0',
    "display_name": 'Staffing Territory Planning Agent',
    "description": 'Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers.',
    "author": 'AIBAST',
    "tags": ['professional_services', 'staffing', 'territory_planning', 'market_sizing', 'sales_planning'],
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
        "upstream_slug": 'staffing-territory-planning',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/staffing_territory_planning_stack/staffing_territory_planning_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '5fa2b5a8044d8ef3',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/professional_services_stacks/staffing_territory_planning_stack/staffing_territory_planning_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.333, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class StaffingTerritoryPlanning(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StaffingTerritoryPlanning'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(StaffingTerritoryPlanning().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
