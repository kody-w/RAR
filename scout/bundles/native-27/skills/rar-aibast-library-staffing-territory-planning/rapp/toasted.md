---
name: "rar-aibast-library-staffing-territory-planning"
description: "Points to \"Staffing Territory Planning Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/staffing_territory_planning", "rar_sha256": "6849222e12527df4ff6ce7c0061c2f41a4c6ddcc90add24f613e8e3cc3c39665", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["professional_services", "staffing", "territory_planning", "market_sizing", "sales_planning"]}
---

Staffing Territory Planning Agent — Points to "Staffing Territory Planning Agent" in "AIBAST Agents Library" and doesn't do it itself: Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `staffing_territory_planning_agent.py` and embedded as the fenced Python below (sha256 6849222e12527df4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `staffing_territory_planning_agent.py` first:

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
Staffing Territory Planning Agent — Points to "Staffing Territory Planning Agent" in "AIBAST Agents Library" and doesn't do it itself: Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Staffing Territory Planning Agent',
    "description": 'Points to "Staffing Territory Planning Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Help staffing sales leaders size their territory, find where demand outruns recruiter coverage, read the competition and labor trends, and walk into the quarter with a draft plan grounded in the numbers.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(StaffingTerritoryPlanning().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
