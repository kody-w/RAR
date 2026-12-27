---
name: "rar-cat-agent-skills-commenting-content"
description: "Comments Word or PowerPoint files with Comments."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/commenting_content", "rar_sha256": "0b1c53aa3c4572e41caa83571a1252743ae0eaf81c01404ed1b66f048b591373", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "AndrewHessMSFT", "tags": ["documents", "productivity"]}
---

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
