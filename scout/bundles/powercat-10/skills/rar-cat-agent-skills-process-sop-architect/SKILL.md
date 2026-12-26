---
name: "rar-cat-agent-skills-process-sop-architect"
description: "Turn process notes and transcripts into an editable SOP, process map, RACI, control register, improvement backlog, and polished PowerPoint briefing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/process_sop_architect", "rar_sha256": "0b72c45158c8c0eec8548ed801b6d255d43b6280ae5a38ccb325c0fb5bc97649", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.3", "author": "Parag Dessai", "tags": ["process_improvement", "sop", "operations", "powerpoint", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/process_sop_architect`. The original RAPP
agent is preserved byte-for-byte in `process_sop_architect_agent.py` and in the RCI capsule.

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
