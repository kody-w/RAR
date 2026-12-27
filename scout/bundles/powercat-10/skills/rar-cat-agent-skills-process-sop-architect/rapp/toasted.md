---
name: "rar-cat-agent-skills-process-sop-architect"
description: "Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/process_sop_architect", "rar_sha256": "0b72c45158c8c0eec8548ed801b6d255d43b6280ae5a38ccb325c0fb5bc97649", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.3", "author": "Parag Dessai", "tags": ["process_improvement", "sop", "operations", "powerpoint", "productivity"]}
---

Process & SOP Architect — Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `process_sop_architect_agent.py` and embedded as the fenced Python below (sha256 0b72c45158c8c0ee…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `process_sop_architect_agent.py` first:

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
Process & SOP Architect — Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.1.3',
    "display_name": 'Process & SOP Architect',
    "description": 'Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(ProcessSopArchitect().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
