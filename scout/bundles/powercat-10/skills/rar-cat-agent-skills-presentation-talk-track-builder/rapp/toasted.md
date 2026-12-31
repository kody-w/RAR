---
name: "rar-cat-agent-skills-presentation-talk-track-builder"
description: "Points to \"Presentation Talk Track Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/presentation_talk_track_builder", "rar_sha256": "b1b4fac1387180d55d8031a10b5062af4846637e844260dd03aadda5fdeee140", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Jagmeet Chabra", "tags": ["presentations", "speaker_notes", "powerpoint", "writing", "productivity"]}
---

Presentation Talk Track Builder — Points to "Presentation Talk Track Builder" in "CAT Agent Skills" and doesn't do it itself: Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/presentation-talk-track-builder/
  Upstream author: Jagmeet Chabra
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `presentation_talk_track_builder_agent.py` and embedded as the fenced Python below (sha256 b1b4fac1387180d5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `presentation_talk_track_builder_agent.py` first:

```bash
python3 presentation_talk_track_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 presentation_talk_track_builder_agent.py   # or on stdin
python3 presentation_talk_track_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/presentation_talk_track_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/presentation_talk_track_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/presentation_talk_track_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Presentation Talk Track Builder — Points to "Presentation Talk Track Builder" in "CAT Agent Skills" and doesn't do it itself: Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/presentation-talk-track-builder/
  Upstream author: Jagmeet Chabra
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/presentation_talk_track_builder',
    "version": '3.0.4',
    "display_name": 'Presentation Talk Track Builder',
    "description": 'Points to "Presentation Talk Track Builder" in "CAT Agent Skills" and doesn\'t do it itself: Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content.',
    "author": 'Jagmeet Chabra',
    "tags": ['presentations', 'speaker_notes', 'powerpoint', 'writing', 'productivity'],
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
        "upstream_slug": 'presentation-talk-track-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/presentation-talk-track-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '05cd2e539ea65eb0',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint', 'tag:presentations', 'tag:writing', 'word:deck'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PresentationTalkTrackBuilder(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PresentationTalkTrackBuilder'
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
    print(PresentationTalkTrackBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
