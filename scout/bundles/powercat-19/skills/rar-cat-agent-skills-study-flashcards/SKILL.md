---
name: "rar-cat-agent-skills-study-flashcards"
description: "Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz \u2014 delivered as a self-contained interactive HTML study app with spaced repetition."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/study_flashcards", "rar_sha256": "fbab90e3fa311f56374a243db181437209818dfaa287d0a702f28cd3c13029fe", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Bobby Chang", "tags": ["learning", "productivity", "documents", "html"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/study_flashcards`. The original RAPP
agent is preserved byte-for-byte in `study_flashcards_agent.py` and in the RCI capsule.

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

Study Flashcards — Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/study-flashcards/
  Upstream author: Bobby Chang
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `study_flashcards_agent.py` and embedded as the fenced Python below (sha256 fbab90e3fa311f56…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `study_flashcards_agent.py` first:

```bash
python3 study_flashcards_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 study_flashcards_agent.py   # or on stdin
python3 study_flashcards_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/study_flashcards_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/study_flashcards_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/study_flashcards/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Study Flashcards — Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/study-flashcards/
  Upstream author: Bobby Chang
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/study_flashcards',
    "version": '3.0.1',
    "display_name": 'Study Flashcards',
    "description": 'Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.',
    "author": 'Bobby Chang',
    "tags": ['learning', 'productivity', 'documents', 'html'],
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
        "upstream_slug": 'study-flashcards',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/study-flashcards/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a03ab60f801a6b59',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class StudyFlashcards(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StudyFlashcards'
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
    print(StudyFlashcards().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
