---
name: "rar-cat-agent-skills-powerpoint-deck-designer"
description: "Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent's Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/powerpoint_deck_designer", "rar_sha256": "c2a8088fcfd36aea6f1e0bbb02fba7eb41e6462d7307e00043e1b32ee1aa033e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Ferran Chopo", "tags": ["powerpoint", "presentations", "python", "charts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/powerpoint_deck_designer`. The original RAPP
agent is preserved byte-for-byte in `powerpoint_deck_designer_agent.py` and in the RCI capsule.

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

PowerPoint Deck Designer — Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent's Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/powerpoint-deck-designer/
  Upstream author: Ferran Chopo
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `powerpoint_deck_designer_agent.py` and embedded as the fenced Python below (sha256 c2a8088fcfd36aea…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `powerpoint_deck_designer_agent.py` first:

```bash
python3 powerpoint_deck_designer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 powerpoint_deck_designer_agent.py   # or on stdin
python3 powerpoint_deck_designer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/powerpoint_deck_designer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/powerpoint_deck_designer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/powerpoint_deck_designer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
PowerPoint Deck Designer — Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent's Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/powerpoint-deck-designer/
  Upstream author: Ferran Chopo
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/powerpoint_deck_designer',
    "version": '3.0.3',
    "display_name": 'PowerPoint Deck Designer',
    "description": "Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent's Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants).",
    "author": 'Ferran Chopo',
    "tags": ['powerpoint', 'presentations', 'python', 'charts'],
    "category": 'devtools',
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
        "upstream_slug": 'powerpoint-deck-designer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/powerpoint-deck-designer/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '49d3dfce5083280b',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint', 'tag:presentations', 'word:deck'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PowerpointDeckDesigner(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerpointDeckDesigner'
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
    print(PowerpointDeckDesigner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
