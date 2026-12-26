---
name: "rar-cat-agent-skills-presentation-talk-track-builder"
description: "Writes natural, first-person spoken presenter scripts for the slides in a deck. Treats existing speaker notes as authoritative when they contradict slide text. Calibrates length to a target duration and speaking pace and returns a timing table. Never modifies visible slide content."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/presentation_talk_track_builder", "rar_sha256": "00a450ded03c4c5c7030b5bcdc3cf6f3985eed874a10ea77e5b146f851e6584a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Jagmeet Chabra", "tags": ["presentations", "speaker_notes", "powerpoint", "writing", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/presentation_talk_track_builder`. The original RAPP
agent is preserved byte-for-byte in `presentation_talk_track_builder_agent.py` and in the RCI capsule.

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
