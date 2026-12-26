---
name: "rar-cat-agent-skills-hebrew-english-bidi"
description: "Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/hebrew_english_bidi", "rar_sha256": "bd03de5af6fd1e4a696b561178fefde24d418c6233f20e64a2ef572c4309a464", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "3.0.1", "author": "Ofir Gavish", "tags": ["hebrew", "english", "rtl", "bidi", "documents", "productivity"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#hebrew-english-bidi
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `hebrew_english_bidi_agent.py` and embedded as the fenced Python below (sha256 bd03de5af6fd1e4a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `hebrew_english_bidi_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#hebrew-english-bidi
  Upstream author: Ofir Gavish
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/hebrew_english_bidi',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#hebrew-english-bidi',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '70255b52fb7785cf',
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
