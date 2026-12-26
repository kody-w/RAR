---
name: "rar-cat-agent-skills-brand-voice-pass"
description: "Rewrite drafts into a configurable house style, preserving meaning while removing generic AI phrasing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/brand_voice_pass", "rar_sha256": "7a31be6b854d11472fe323aa901edc5bd3036228f821285dda24375d4e4ec7a7", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["writing", "content", "voice", "authoring", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/brand_voice_pass`. The original RAPP
agent is preserved byte-for-byte in `brand_voice_pass_agent.py` and in the RCI capsule.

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
