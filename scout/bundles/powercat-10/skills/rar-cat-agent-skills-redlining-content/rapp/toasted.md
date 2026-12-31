---
name: "rar-cat-agent-skills-redlining-content"
description: "Points to \"Redlining Content\" in \"CAT Agent Skills\" and doesn't do it itself: Redlines a document based on changes from a template with Track Changes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/redlining_content", "rar_sha256": "81320b098d863eebc7ba36430ba3544a30310d0b9d7c697fe3ecc67d54921bca", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "AndrewHessMSFT", "tags": ["documents", "productivity"]}
---

Redlining Content — Points to "Redlining Content" in "CAT Agent Skills" and doesn't do it itself: Redlines a document based on changes from a template with Track Changes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/redlining-content/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `redlining_content_agent.py` and embedded as the fenced Python below (sha256 81320b098d863eeb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `redlining_content_agent.py` first:

```bash
python3 redlining_content_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 redlining_content_agent.py   # or on stdin
python3 redlining_content_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/redlining_content_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/redlining_content_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/redlining_content/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Redlining Content — Points to "Redlining Content" in "CAT Agent Skills" and doesn't do it itself: Redlines a document based on changes from a template with Track Changes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/redlining-content/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/redlining_content',
    "version": '3.0.4',
    "display_name": 'Redlining Content',
    "description": 'Points to "Redlining Content" in "CAT Agent Skills" and doesn\'t do it itself: Redlines a document based on changes from a template with Track Changes.',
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
        "upstream_slug": 'redlining-content',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/redlining-content/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1a39b6b734e2ff39',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'word:document'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class RedliningContent(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RedliningContent'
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
    print(RedliningContent().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
