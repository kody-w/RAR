---
name: "rar-aibast-library-engineering-standards-advisor"
description: "Points to \"Engineering Standards Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/engineering_standards_advisor", "rar_sha256": "4871c9d7ed4746f557c504acea76142968b96462b6006f28b4e2b8040555e2c3", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["energy", "utilities", "engineering_standards", "distribution_design", "knowledge_management", "field_operations"]}
---

Engineering Standards Agent — Points to "Engineering Standards Agent" in "AIBAST Agents Library" and doesn't do it itself: Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py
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
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engineering_standards_advisor_agent.py` and embedded as the fenced Python below (sha256 4871c9d7ed4746f5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engineering_standards_advisor_agent.py` first:

```bash
python3 engineering_standards_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 engineering_standards_advisor_agent.py   # or on stdin
python3 engineering_standards_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/engineering_standards_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/engineering_standards_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/engineering_standards_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Engineering Standards Agent — Points to "Engineering Standards Agent" in "AIBAST Agents Library" and doesn't do it itself: Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/engineering_standards_advisor',
    "version": '3.0.1',
    "display_name": 'Engineering Standards Agent',
    "description": 'Points to "Engineering Standards Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.',
    "author": 'AIBAST',
    "tags": ['energy', 'utilities', 'engineering_standards', 'distribution_design', 'knowledge_management', 'field_operations'],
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
        "upstream_slug": 'engineering-standards-advisor',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '8d68eee5e213a614',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EngineeringStandardsAdvisor(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EngineeringStandardsAdvisor'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(EngineeringStandardsAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
