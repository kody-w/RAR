---
name: "rar-aibast-library-workshop"
description: "Points to \"AIBAST Workshop Engine\" in \"AIBAST Agents Library\" and doesn't do it itself: Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/workshop", "rar_sha256": "7a434ef45c27ed988a65d03608a55ed567b69936991f40c8c15942497d823a88", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["workshop", "personless_harness", "brainstem", "copilot_studio", "generic"]}
---

AIBAST Workshop Engine — Points to "AIBAST Workshop Engine" in "AIBAST Agents Library" and doesn't do it itself: Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/workshop_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `workshop_agent.py` and embedded as the fenced Python below (sha256 7a434ef45c27ed98…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `workshop_agent.py` first:

```bash
python3 workshop_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 workshop_agent.py   # or on stdin
python3 workshop_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/workshop_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/workshop_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/workshop/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
AIBAST Workshop Engine — Points to "AIBAST Workshop Engine" in "AIBAST Agents Library" and doesn't do it itself: Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/workshop_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/workshop',
    "version": '3.0.1',
    "display_name": 'AIBAST Workshop Engine',
    "description": 'Points to "AIBAST Workshop Engine" in "AIBAST Agents Library" and doesn\'t do it itself: Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence.',
    "author": 'AIBAST',
    "tags": ['workshop', 'personless_harness', 'brainstem', 'copilot_studio', 'generic'],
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
        "upstream_slug": 'workshop',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/workshop_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'ed78e6e6fd8a8e75',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/templates/workshop_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class Workshop(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'Workshop'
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
    print(Workshop().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
