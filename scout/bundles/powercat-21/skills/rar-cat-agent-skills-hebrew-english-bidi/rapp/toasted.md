---
name: "rar-cat-agent-skills-hebrew-english-bidi"
description: "Points to \"Hebrew-English Bidi\" in \"CAT Agent Skills\" and doesn't do it itself: Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/hebrew_english_bidi", "rar_sha256": "b9bc98aa54d8b1c5e75083283dcf73de4959194203a6e3c2ac061fc9bdf87d32", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.3", "author": "Ofir Gavish", "tags": ["hebrew", "english", "rtl", "bidi", "documents", "productivity"]}
---

Hebrew-English Bidi — Points to "Hebrew-English Bidi" in "CAT Agent Skills" and doesn't do it itself: Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `hebrew_english_bidi_agent.py` and embedded as the fenced Python below (sha256 b9bc98aa54d8b1c5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `hebrew_english_bidi_agent.py` first:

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
Hebrew-English Bidi — Points to "Hebrew-English Bidi" in "CAT Agent Skills" and doesn't do it itself: Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.3',
    "display_name": 'Hebrew-English Bidi',
    "description": 'Points to "Hebrew-English Bidi" in "CAT Agent Skills" and doesn\'t do it itself: Create and repair mixed Hebrew-English text with format-aware RTL/LTR guidance for Office, Markdown, HTML, spreadsheets, email, and PDF while preserving logical order and editability.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(HebrewEnglishBidi().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
