---
name: "rar-aibast-library-meeting-prep"
description: "Generates pre-meeting briefs, talking points, objection prep, and follow-up templates."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/meeting_prep", "rar_sha256": "32f2165ba513061fdbf573b10cabf03091fc043961fe340700e343badd3aea68", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "meeting_prep", "briefing", "objection_handling"]}
---

Meeting Prep — Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `meeting_prep_agent.py` and embedded as the fenced Python below (sha256 32f2165ba513061f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `meeting_prep_agent.py` first:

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
Meeting Prep — Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Meeting Prep',
    "description": 'Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(MeetingPrep().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
