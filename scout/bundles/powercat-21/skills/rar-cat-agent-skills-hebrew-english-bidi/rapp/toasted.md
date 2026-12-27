---
name: "rar-cat-agent-skills-hebrew-english-bidi"
description: "Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/hebrew_english_bidi", "rar_sha256": "cde15c88920c4c27ce1b9cee6d0e3f6769901a3c794f84d6ae4afcb0ce17c0df", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Ofir Gavish", "tags": ["hebrew", "english", "rtl", "bidi", "documents", "productivity"]}
---

Hebrew-English Bidi — Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/hebrew-english-bidi/
  Upstream author: Ofir Gavish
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `hebrew_english_bidi_agent.py` and embedded as the fenced Python below (sha256 cde15c88920c4c27…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `hebrew_english_bidi_agent.py` first:

```bash
python3 hebrew_english_bidi_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 hebrew_english_bidi_agent.py   # or on stdin
python3 hebrew_english_bidi_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/hebrew_english_bidi_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/hebrew_english_bidi_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/hebrew_english_bidi/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Hebrew-English Bidi — Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/hebrew-english-bidi/
  Upstream author: Ofir Gavish
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/hebrew_english_bidi',
    "version": '3.0.2',
    "display_name": 'Hebrew-English Bidi',
    "description": 'Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability.',
    "author": 'Ofir Gavish',
    "tags": ['hebrew', 'english', 'rtl', 'bidi', 'documents', 'productivity'],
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
        "upstream_slug": 'hebrew-english-bidi',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/hebrew-english-bidi/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'ced04362355d23a2',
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


class HebrewEnglishBidi(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'HebrewEnglishBidi'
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
    print(HebrewEnglishBidi().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
