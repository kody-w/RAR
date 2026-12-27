---
name: "rar-aibast-library-staffing-territory-planning"
description: "Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/staffing_territory_planning", "rar_sha256": "d03cd9f8007706116bf6b04235c3fa1be4d7744c2f2779925332415502c34e78", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["professional_services", "staffing", "territory_planning", "market_sizing", "sales_planning"]}
---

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
