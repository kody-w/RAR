---
name: "rar-cat-agent-skills-linkedin-content-writer"
description: "Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/linkedin_content_writer", "rar_sha256": "5bb8b8019d027b5455a9524045a675cf0208d4088654d3788fa00573e682312f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Becky Still, Digital Boop Ltd", "tags": ["linkedin", "social_media", "writing", "content"]}
---

LinkedIn Content Writer — Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-writer/
  Upstream author: Becky Still, Digital Boop Ltd
  Upstream version: 1.0.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `linkedin_content_writer_agent.py` and embedded as the fenced Python below (sha256 5bb8b8019d027b54…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `linkedin_content_writer_agent.py` first:

```bash
python3 linkedin_content_writer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 linkedin_content_writer_agent.py   # or on stdin
python3 linkedin_content_writer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/linkedin_content_writer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/linkedin_content_writer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/linkedin_content_writer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
LinkedIn Content Writer — Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-writer/
  Upstream author: Becky Still, Digital Boop Ltd
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/linkedin_content_writer',
    "version": '3.0.4',
    "display_name": 'LinkedIn Content Writer',
    "description": 'Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence.',
    "author": 'Becky Still, Digital Boop Ltd',
    "tags": ['linkedin', 'social_media', 'writing', 'content'],
    "category": 'general',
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
        "upstream_slug": 'linkedin-content-writer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-writer/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f9a2e3968bc4e0cb',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class LinkedinContentWriter(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LinkedinContentWriter'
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
    print(LinkedinContentWriter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
