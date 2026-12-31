---
name: "rar-cat-agent-skills-brand-voice-pass"
description: "Points to \"Brand Voice Pass\" in \"CAT Agent Skills\" and doesn't do it itself: Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/brand_voice_pass", "rar_sha256": "725b2ef9a952b30968f1385ba214b1b12c9b1efbe7ad5a2d3c45147a9bfacb89", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["writing", "content", "voice", "authoring", "productivity"]}
---

Brand Voice Pass — Points to "Brand Voice Pass" in "CAT Agent Skills" and doesn't do it itself: Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/brand-voice-pass/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `brand_voice_pass_agent.py` and embedded as the fenced Python below (sha256 725b2ef9a952b309…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `brand_voice_pass_agent.py` first:

```bash
python3 brand_voice_pass_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 brand_voice_pass_agent.py   # or on stdin
python3 brand_voice_pass_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/brand_voice_pass_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/brand_voice_pass_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/brand_voice_pass/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Brand Voice Pass — Points to "Brand Voice Pass" in "CAT Agent Skills" and doesn't do it itself: Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/brand-voice-pass/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/brand_voice_pass',
    "version": '2.1.4',
    "display_name": 'Brand Voice Pass',
    "description": 'Points to "Brand Voice Pass" in "CAT Agent Skills" and doesn\'t do it itself: Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing.',
    "author": 'Simon Owen',
    "tags": ['writing', 'content', 'voice', 'authoring', 'productivity'],
    "category": 'general',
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
        "upstream_slug": 'brand-voice-pass',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/brand-voice-pass/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'ca9b05b574cdc07f',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.8, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class BrandVoicePass(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BrandVoicePass'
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
    print(BrandVoicePass().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
