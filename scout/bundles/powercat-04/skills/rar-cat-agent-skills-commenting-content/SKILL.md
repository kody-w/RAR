---
name: "rar-cat-agent-skills-commenting-content"
description: "Comments Word or PowerPoint files with Comments."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/commenting_content", "rar_sha256": "0b1c53aa3c4572e41caa83571a1252743ae0eaf81c01404ed1b66f048b591373", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "AndrewHessMSFT", "tags": ["documents", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/commenting_content`. The original RAPP
agent is preserved byte-for-byte in `commenting_content_agent.py` and in the RCI capsule.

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

Commenting Content — Comments Word or PowerPoint files with Comments.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/commenting-content/
  Upstream author: AndrewHessMSFT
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `commenting_content_agent.py` and embedded as the fenced Python below (sha256 0b1c53aa3c4572e4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `commenting_content_agent.py` first:

```bash
python3 commenting_content_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 commenting_content_agent.py   # or on stdin
python3 commenting_content_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/commenting_content_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/commenting_content_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/commenting_content/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Commenting Content — Comments Word or PowerPoint files with Comments.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/commenting-content/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/commenting_content',
    "version": '3.0.3',
    "display_name": 'Commenting Content',
    "description": 'Comments Word or PowerPoint files with Comments.',
    "author": 'AndrewHessMSFT',
    "tags": ['documents', 'productivity'],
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
        "upstream_slug": 'commenting-content',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/commenting-content/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'b0ab21e0a97c0065',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class CommentingContent(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CommentingContent'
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
    print(CommentingContent().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
