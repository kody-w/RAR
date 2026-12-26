---
name: "rar-cat-agent-skills-linkedin-content-writer"
description: "Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/linkedin_content_writer", "rar_sha256": "5bb8b8019d027b5455a9524045a675cf0208d4088654d3788fa00573e682312f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Becky Still, Digital Boop Ltd", "tags": ["linkedin", "social_media", "writing", "content"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/linkedin_content_writer`. The original RAPP
agent is preserved byte-for-byte in `linkedin_content_writer_agent.py` and in the RCI capsule.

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
