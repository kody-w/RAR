---
name: "rar-cat-agent-skills-own-voice-builder"
description: "Points to \"Own Voice Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Mines your sent emails to extract your real writing voice \u2014 languages, tone modes, structure, vocabulary, taboo phrases \u2014 and generates a personal voice skill that makes every email and Teams draft sound like you."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/own_voice_builder", "rar_sha256": "c92ad4194a89c0cb899595873c4cccebc79e3eb3bc69d70ffd82d211fee431f7", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Marcel", "tags": ["writing", "voice", "email", "teams", "productivity", "microsoft_365"]}
---

Own Voice Builder — Points to "Own Voice Builder" in "CAT Agent Skills" and doesn't do it itself: Mines your sent emails to extract your real writing voice — languages, tone modes, structure, vocabulary, taboo phrases — and generates a personal voice skill that makes every email and Teams draft sound like you.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `own_voice_builder_agent.py` and embedded as the fenced Python below (sha256 c92ad4194a89c0cb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `own_voice_builder_agent.py` first:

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
Own Voice Builder — Points to "Own Voice Builder" in "CAT Agent Skills" and doesn't do it itself: Mines your sent emails to extract your real writing voice — languages, tone modes, structure, vocabulary, taboo phrases — and generates a personal voice skill that makes every email and Teams draft sound like you.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Own Voice Builder',
    "description": 'Points to "Own Voice Builder" in "CAT Agent Skills" and doesn\'t do it itself: Mines your sent emails to extract your real writing voice — languages, tone modes, structure, vocabulary, taboo phrases — and generates a personal voice skill that makes every email and Teams draft sound like you.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(OwnVoiceBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
