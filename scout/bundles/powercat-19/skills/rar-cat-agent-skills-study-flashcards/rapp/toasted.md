---
name: "rar-cat-agent-skills-study-flashcards"
description: "Points to \"Study Flashcards\" in \"CAT Agent Skills\" and doesn't do it itself: Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz \u2014 delivered as a self-contained interactive HTML study app with spaced repetition."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/study_flashcards", "rar_sha256": "318f9c7269d76cb865ef51cb3aaeaa250849958783fea8cce1841128ac8bfe7e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Bobby Chang", "tags": ["learning", "productivity", "documents", "html"]}
---

Study Flashcards — Points to "Study Flashcards" in "CAT Agent Skills" and doesn't do it itself: Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `study_flashcards_agent.py` and embedded as the fenced Python below (sha256 318f9c7269d76cb8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `study_flashcards_agent.py` first:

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
Study Flashcards — Points to "Study Flashcards" in "CAT Agent Skills" and doesn't do it itself: Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Study Flashcards',
    "description": 'Points to "Study Flashcards" in "CAT Agent Skills" and doesn\'t do it itself: Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(StudyFlashcards().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
