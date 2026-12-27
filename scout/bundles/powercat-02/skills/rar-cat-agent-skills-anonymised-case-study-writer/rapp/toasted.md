---
name: "rar-cat-agent-skills-anonymised-case-study-writer"
description: "Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/anonymised_case_study_writer", "rar_sha256": "294857d10ab34972c11417e3978a79ad5d0d47f4fa8d7ac41bcb6781c87cd175", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["writing", "case_study", "marketing", "documents", "content", "privacy"]}
---

Anonymised Case Study Writer — Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `anonymised_case_study_writer_agent.py` and embedded as the fenced Python below (sha256 294857d10ab34972…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `anonymised_case_study_writer_agent.py` first:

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
Anonymised Case Study Writer — Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '2.1.3',
    "display_name": 'Anonymised Case Study Writer',
    "description": 'Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(AnonymisedCaseStudyWriter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
