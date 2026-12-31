---
name: "rar-aibast-library-meeting-prep"
description: "Points to \"Meeting Prep\" in \"AIBAST Agents Library\" and doesn't do it itself: Generates pre-meeting briefs, talking points, objection prep, and follow-up templates."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/meeting_prep", "rar_sha256": "45575baf75f6aa668cce64323f8e06fca0aa35551afca2e20d9ba99f8255f993", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "meeting_prep", "briefing", "objection_handling"]}
---

Meeting Prep — Points to "Meeting Prep" in "AIBAST Agents Library" and doesn't do it itself: Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/meeting_prep_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `meeting_prep_agent.py` and embedded as the fenced Python below (sha256 45575baf75f6aa66…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `meeting_prep_agent.py` first:

```bash
python3 meeting_prep_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 meeting_prep_agent.py   # or on stdin
python3 meeting_prep_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/meeting_prep_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/meeting_prep_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/meeting_prep/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Meeting Prep — Points to "Meeting Prep" in "AIBAST Agents Library" and doesn't do it itself: Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/meeting_prep_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/meeting_prep',
    "version": '3.0.1',
    "display_name": 'Meeting Prep',
    "description": 'Points to "Meeting Prep" in "AIBAST Agents Library" and doesn\'t do it itself: Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'meeting_prep', 'briefing', 'objection_handling'],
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
        "upstream_slug": 'meeting-prep',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/meeting_prep_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'dd77577311a9503e',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/meeting_prep_agent.py'},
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


class MeetingPrep(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MeetingPrep'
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
    print(MeetingPrep().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
