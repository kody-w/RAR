---
name: "rar-cat-agent-skills-rich-html-presentation"
description: "Points to \"Rich HTML Presentation\" in \"CAT Agent Skills\" and doesn't do it itself: Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/rich_html_presentation", "rar_sha256": "97bebe041b3fb80bda175b5d698b577db7cdc2a170e93941d185fa318ff964db", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.4", "author": "Henry Jammes", "tags": ["presentations", "html", "design", "productivity", "writing"]}
---

Rich HTML Presentation — Points to "Rich HTML Presentation" in "CAT Agent Skills" and doesn't do it itself: Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rich_html_presentation_agent.py` and embedded as the fenced Python below (sha256 97bebe041b3fb80b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rich_html_presentation_agent.py` first:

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
Rich HTML Presentation — Points to "Rich HTML Presentation" in "CAT Agent Skills" and doesn't do it itself: Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.2.4',
    "display_name": 'Rich HTML Presentation',
    "description": 'Points to "Rich HTML Presentation" in "CAT Agent Skills" and doesn\'t do it itself: Create polished, self-contained HTML slide decks with keynote-style visuals, keyboard navigation, themes, animations, and reusable presentation components.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(RichHtmlPresentation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
