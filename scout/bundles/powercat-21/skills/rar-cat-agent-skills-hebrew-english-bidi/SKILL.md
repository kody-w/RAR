---
name: "rar-cat-agent-skills-hebrew-english-bidi"
description: "Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/hebrew_english_bidi", "rar_sha256": "cde15c88920c4c27ce1b9cee6d0e3f6769901a3c794f84d6ae4afcb0ce17c0df", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Ofir Gavish", "tags": ["hebrew", "english", "rtl", "bidi", "documents", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/hebrew_english_bidi`. The original RAPP
agent is preserved byte-for-byte in `hebrew_english_bidi_agent.py` and in the RCI capsule.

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
