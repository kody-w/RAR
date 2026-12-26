---
name: "rar-cat-agent-skills-rich-html-presentation"
description: "Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/rich_html_presentation", "rar_sha256": "746ecd6f7745ec401ec466ba77ee9bdd63a505745f4403e38ccdeff3226e9696", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.2.3", "author": "Henry Jammes", "tags": ["presentations", "html", "design", "productivity", "writing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/rich_html_presentation`. The original RAPP
agent is preserved byte-for-byte in `rich_html_presentation_agent.py` and in the RCI capsule.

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

Rich HTML Presentation — Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/rich-html-presentation/
  Upstream author: Henry Jammes
  Upstream version: 1.2.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rich_html_presentation_agent.py` and embedded as the fenced Python below (sha256 746ecd6f7745ec40…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rich_html_presentation_agent.py` first:

```bash
python3 rich_html_presentation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rich_html_presentation_agent.py   # or on stdin
python3 rich_html_presentation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/rich_html_presentation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rich_html_presentation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/rich_html_presentation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Rich HTML Presentation — Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/rich-html-presentation/
  Upstream author: Henry Jammes
  Upstream version: 1.2.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/rich_html_presentation',
    "version": '3.2.3',
    "display_name": 'Rich HTML Presentation',
    "description": 'Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components.',
    "author": 'Henry Jammes',
    "tags": ['presentations', 'html', 'design', 'productivity', 'writing'],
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
        "upstream_slug": 'rich-html-presentation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/rich-html-presentation/',
        "upstream_version": '1.2.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '14ddc55771d8f961',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:presentations', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class RichHtmlPresentation(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RichHtmlPresentation'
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
    print(RichHtmlPresentation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
