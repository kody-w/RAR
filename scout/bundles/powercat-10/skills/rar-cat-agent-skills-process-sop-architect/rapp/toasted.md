---
name: "rar-cat-agent-skills-process-sop-architect"
description: "Points to \"Process & SOP Architect\" in \"CAT Agent Skills\" and doesn't do it itself: Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/process_sop_architect", "rar_sha256": "03695cde11e9a8e60e9585b3f29be3f419ef3995a1b7e678c1fc04449f3a857d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.4", "author": "Parag Dessai", "tags": ["process_improvement", "sop", "operations", "powerpoint", "productivity"]}
---

Process & SOP Architect — Points to "Process & SOP Architect" in "CAT Agent Skills" and doesn't do it itself: Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/process-sop-architect/
  Upstream author: Parag Dessai
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `process_sop_architect_agent.py` and embedded as the fenced Python below (sha256 03695cde11e9a8e6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `process_sop_architect_agent.py` first:

```bash
python3 process_sop_architect_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 process_sop_architect_agent.py   # or on stdin
python3 process_sop_architect_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/process_sop_architect_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/process_sop_architect_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/process_sop_architect/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Process & SOP Architect — Points to "Process & SOP Architect" in "CAT Agent Skills" and doesn't do it itself: Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/process-sop-architect/
  Upstream author: Parag Dessai
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/process_sop_architect',
    "version": '3.1.4',
    "display_name": 'Process & SOP Architect',
    "description": 'Points to "Process & SOP Architect" in "CAT Agent Skills" and doesn\'t do it itself: Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing.',
    "author": 'Parag Dessai',
    "tags": ['process_improvement', 'sop', 'operations', 'powerpoint', 'productivity'],
    "category": 'productivity',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'process-sop-architect',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/process-sop-architect/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '51f04e26decbb614',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ProcessSopArchitect(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProcessSopArchitect'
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
    print(ProcessSopArchitect().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
