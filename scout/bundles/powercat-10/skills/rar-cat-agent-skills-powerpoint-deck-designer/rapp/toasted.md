---
name: "rar-cat-agent-skills-powerpoint-deck-designer"
description: "Points to \"PowerPoint Deck Designer\" in \"CAT Agent Skills\" and doesn't do it itself: Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent's Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/powerpoint_deck_designer", "rar_sha256": "746babd18e7e0a31e66eb6c4f9ceba09743fe94550ca476d2a122e6e3b1b5dbb", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Ferran Chopo", "tags": ["powerpoint", "presentations", "python", "charts"]}
---

PowerPoint Deck Designer — Points to "PowerPoint Deck Designer" in "CAT Agent Skills" and doesn't do it itself: Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent's Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `powerpoint_deck_designer_agent.py` and embedded as the fenced Python below (sha256 746babd18e7e0a31…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `powerpoint_deck_designer_agent.py` first:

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
PowerPoint Deck Designer — Points to "PowerPoint Deck Designer" in "CAT Agent Skills" and doesn't do it itself: Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent's Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'PowerPoint Deck Designer',
    "description": 'Points to "PowerPoint Deck Designer" in "CAT Agent Skills" and doesn\'t do it itself: Creates polished PowerPoint decks from a JSON specification using python-pptx. Designed as a Copilot Studio Skill that runs natively inside the agent\'s Python container (no Azure Function or custom connector required). Supports 8 layouts plus native charts (bar, column, line, pie, donut with stacked / 100% stacked variants).',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PowerpointDeckDesigner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
