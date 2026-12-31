---
name: "rar-cat-agent-skills-accessibility-pass"
description: "Points to \"Accessibility Pass\" in \"CAT Agent Skills\" and doesn't do it itself: Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/accessibility_pass", "rar_sha256": "ab1b86c6330bb301632bae2f251a15a1d1a41142cc5f1f78d47b7b1ef4769d12", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Tim Karlsson", "tags": ["accessibility", "documents", "presentations", "powerpoint", "quality", "scripts"]}
---

Accessibility Pass — Points to "Accessibility Pass" in "CAT Agent Skills" and doesn't do it itself: Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `accessibility_pass_agent.py` and embedded as the fenced Python below (sha256 ab1b86c6330bb301…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `accessibility_pass_agent.py` first:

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
Accessibility Pass — Points to "Accessibility Pass" in "CAT Agent Skills" and doesn't do it itself: Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Accessibility Pass',
    "description": 'Points to "Accessibility Pass" in "CAT Agent Skills" and doesn\'t do it itself: Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft\'s Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AccessibilityPass().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
