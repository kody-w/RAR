---
name: "rar-cat-agent-skills-study-flashcards"
description: "Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz \u2014 delivered as a self-contained interactive HTML study app with spaced repetition."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/study_flashcards", "rar_sha256": "fbab90e3fa311f56374a243db181437209818dfaa287d0a702f28cd3c13029fe", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Bobby Chang", "tags": ["learning", "productivity", "documents", "html"]}
---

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
