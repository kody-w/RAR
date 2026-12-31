---
name: "rar-cat-agent-skills-anonymised-case-study-writer"
description: "Points to \"Anonymised Case Study Writer\" in \"CAT Agent Skills\" and doesn't do it itself: Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/anonymised_case_study_writer", "rar_sha256": "a6843761824fe1fc5f688f68e6570e25f58a7eb763532b05527672bbf9364d4d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["writing", "case_study", "marketing", "documents", "content", "privacy"]}
---

Anonymised Case Study Writer — Points to "Anonymised Case Study Writer" in "CAT Agent Skills" and doesn't do it itself: Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/anonymised-case-study-writer/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `anonymised_case_study_writer_agent.py` and embedded as the fenced Python below (sha256 a6843761824fe1fc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `anonymised_case_study_writer_agent.py` first:

```bash
python3 anonymised_case_study_writer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 anonymised_case_study_writer_agent.py   # or on stdin
python3 anonymised_case_study_writer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/anonymised_case_study_writer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/anonymised_case_study_writer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/anonymised_case_study_writer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Anonymised Case Study Writer — Points to "Anonymised Case Study Writer" in "CAT Agent Skills" and doesn't do it itself: Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/anonymised-case-study-writer/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/anonymised_case_study_writer',
    "version": '2.1.4',
    "display_name": 'Anonymised Case Study Writer',
    "description": 'Points to "Anonymised Case Study Writer" in "CAT Agent Skills" and doesn\'t do it itself: Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details.',
    "author": 'Simon Owen',
    "tags": ['writing', 'case_study', 'marketing', 'documents', 'content', 'privacy'],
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
        "upstream_slug": 'anonymised-case-study-writer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/anonymised-case-study-writer/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e1640a56b0393310',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.857, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:documents', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class AnonymisedCaseStudyWriter(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AnonymisedCaseStudyWriter'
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
    print(AnonymisedCaseStudyWriter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
