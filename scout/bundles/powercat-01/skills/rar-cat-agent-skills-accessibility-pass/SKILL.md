---
name: "rar-cat-agent-skills-accessibility-pass"
description: "Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/accessibility_pass", "rar_sha256": "442c37619aa90a9c8cfb6967d46b57a26024e8b5b147a760b77c3456c196fdd3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Tim Karlsson", "tags": ["accessibility", "documents", "presentations", "powerpoint", "quality", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/accessibility_pass`. The original RAPP
agent is preserved byte-for-byte in `accessibility_pass_agent.py` and in the RCI capsule.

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

Accessibility Pass — Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/accessibility-pass/
  Upstream author: Tim Karlsson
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `accessibility_pass_agent.py` and embedded as the fenced Python below (sha256 442c37619aa90a9c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `accessibility_pass_agent.py` first:

```bash
python3 accessibility_pass_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 accessibility_pass_agent.py   # or on stdin
python3 accessibility_pass_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/accessibility_pass_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/accessibility_pass_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/accessibility_pass/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Accessibility Pass — Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/accessibility-pass/
  Upstream author: Tim Karlsson
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/accessibility_pass',
    "version": '3.0.3',
    "display_name": 'Accessibility Pass',
    "description": "Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.",
    "author": 'Tim Karlsson',
    "tags": ['accessibility', 'documents', 'presentations', 'powerpoint', 'quality', 'scripts'],
    "category": 'devtools',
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
        "upstream_slug": 'accessibility-pass',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/accessibility-pass/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1eea90ad035d00d1',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.471, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'tag:powerpoint', 'tag:presentations', 'word:deck', 'word:document'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class AccessibilityPass(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AccessibilityPass'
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
    print(AccessibilityPass().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
