---
name: "rar-cat-agent-skills-powerpoint-deck-designer"
description: "Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent's Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/powerpoint_deck_designer", "rar_sha256": "c2a8088fcfd36aea6f1e0bbb02fba7eb41e6462d7307e00043e1b32ee1aa033e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Ferran Chopo", "tags": ["powerpoint", "presentations", "python", "charts"]}
---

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
