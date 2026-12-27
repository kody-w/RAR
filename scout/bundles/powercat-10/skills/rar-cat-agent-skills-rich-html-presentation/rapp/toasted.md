---
name: "rar-cat-agent-skills-rich-html-presentation"
description: "Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/rich_html_presentation", "rar_sha256": "746ecd6f7745ec401ec466ba77ee9bdd63a505745f4403e38ccdeff3226e9696", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.2.3", "author": "Henry Jammes", "tags": ["presentations", "html", "design", "productivity", "writing"]}
---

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
