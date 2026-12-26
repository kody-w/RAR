---
name: "rar-cat-agent-skills-anonymised-case-study-writer"
description: "Turn engagement notes into anonymised, publishable case studies without exposing client-confidential details."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/anonymised_case_study_writer", "rar_sha256": "294857d10ab34972c11417e3978a79ad5d0d47f4fa8d7ac41bcb6781c87cd175", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["writing", "case_study", "marketing", "documents", "content", "privacy"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/anonymised_case_study_writer`. The original RAPP
agent is preserved byte-for-byte in `anonymised_case_study_writer_agent.py` and in the RCI capsule.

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
