---
name: "rar-cat-agent-skills-presentation-talk-track-builder"
description: "Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/presentation_talk_track_builder", "rar_sha256": "00a450ded03c4c5c7030b5bcdc3cf6f3985eed874a10ea77e5b146f851e6584a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Jagmeet Chabra", "tags": ["presentations", "speaker_notes", "powerpoint", "writing", "productivity"]}
---

Presentation Talk Track Builder — Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `presentation_talk_track_builder_agent.py` and embedded as the fenced Python below (sha256 00a450ded03c4c5c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `presentation_talk_track_builder_agent.py` first:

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
Presentation Talk Track Builder — Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Presentation Talk Track Builder',
    "description": 'Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(PresentationTalkTrackBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
