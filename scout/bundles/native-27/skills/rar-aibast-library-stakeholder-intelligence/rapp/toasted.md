---
name: "rar-aibast-library-stakeholder-intelligence"
description: "Points to \"Stakeholder Intelligence\" in \"AIBAST Agents Library\" and doesn't do it itself: Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/stakeholder_intelligence", "rar_sha256": "74753bfe0b6023eb31830476e63ecd163a3ad93a4e11d77a76d1e09427b82b9d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "stakeholder_mapping", "org_chart", "buying_committee"]}
---

Stakeholder Intelligence — Points to "Stakeholder Intelligence" in "AIBAST Agents Library" and doesn't do it itself: Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `stakeholder_intelligence_agent.py` and embedded as the fenced Python below (sha256 74753bfe0b6023eb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `stakeholder_intelligence_agent.py` first:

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
Stakeholder Intelligence — Points to "Stakeholder Intelligence" in "AIBAST Agents Library" and doesn't do it itself: Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Stakeholder Intelligence',
    "description": 'Points to "Stakeholder Intelligence" in "AIBAST Agents Library" and doesn\'t do it itself: Maps org charts, analyzes buying committees, and scores relationship strength for enterprise accounts.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(StakeholderIntelligence().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
