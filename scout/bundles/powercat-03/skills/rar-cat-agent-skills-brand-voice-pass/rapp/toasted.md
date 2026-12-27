---
name: "rar-cat-agent-skills-brand-voice-pass"
description: "Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/brand_voice_pass", "rar_sha256": "7a31be6b854d11472fe323aa901edc5bd3036228f821285dda24375d4e4ec7a7", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["writing", "content", "voice", "authoring", "productivity"]}
---

Brand Voice Pass — Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `brand_voice_pass_agent.py` and embedded as the fenced Python below (sha256 7a31be6b854d1147…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `brand_voice_pass_agent.py` first:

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
Brand Voice Pass — Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '2.1.3',
    "display_name": 'Brand Voice Pass',
    "description": 'Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(BrandVoicePass().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
