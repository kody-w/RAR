---
name: "rar-cat-agent-skills-own-voice-builder"
description: "Mines your sent emails to extract your real writing voice \u2014 languages, tone modes, structure, vocabulary, taboo phrases \u2014 and generates a personal voice skill that makes every email and Teams draft sound like you."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/own_voice_builder", "rar_sha256": "c2e8654e6ce1d06494448be2ef3a1e6552ca3951577c7b4b28220f5a51796065", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marcel", "tags": ["writing", "voice", "email", "teams", "productivity", "microsoft_365"]}
---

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
