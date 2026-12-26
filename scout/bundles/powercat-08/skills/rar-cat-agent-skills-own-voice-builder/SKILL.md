---
name: "rar-cat-agent-skills-own-voice-builder"
description: "Mines your sent emails to extract your real writing voice \u2014 languages, tone modes, structure, vocabulary, taboo phrases \u2014 and generates a personal voice skill that makes every email and Teams draft sound like you."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/own_voice_builder", "rar_sha256": "c2e8654e6ce1d06494448be2ef3a1e6552ca3951577c7b4b28220f5a51796065", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marcel", "tags": ["writing", "voice", "email", "teams", "productivity", "microsoft_365"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/own_voice_builder`. The original RAPP
agent is preserved byte-for-byte in `own_voice_builder_agent.py` and in the RCI capsule.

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

Own Voice Builder — Mines your sent emails to extract your real writing voice — languages, tone modes, structure, vocabulary, taboo phrases — and generates a personal voice skill that makes every email and Teams draft sound like you.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/own-voice-builder/
  Upstream author: Marcel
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `own_voice_builder_agent.py` and embedded as the fenced Python below (sha256 c2e8654e6ce1d064…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `own_voice_builder_agent.py` first:

```bash
python3 own_voice_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 own_voice_builder_agent.py   # or on stdin
python3 own_voice_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/own_voice_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/own_voice_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/own_voice_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Own Voice Builder — Mines your sent emails to extract your real writing voice — languages, tone modes, structure, vocabulary, taboo phrases — and generates a personal voice skill that makes every email and Teams draft sound like you.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/own-voice-builder/
  Upstream author: Marcel
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/own_voice_builder',
    "version": '3.0.3',
    "display_name": 'Own Voice Builder',
    "description": 'Mines your sent emails to extract your real writing voice — languages, tone modes, structure, vocabulary, taboo phrases — and generates a personal voice skill that makes every email and Teams draft sound like you.',
    "author": 'Marcel',
    "tags": ['writing', 'voice', 'email', 'teams', 'productivity', 'microsoft_365'],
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
        "upstream_slug": 'own-voice-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/own-voice-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '3dad8097765c0492',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.714, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email', 'tag:writing', 'word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class OwnVoiceBuilder(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'OwnVoiceBuilder'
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
    print(OwnVoiceBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
