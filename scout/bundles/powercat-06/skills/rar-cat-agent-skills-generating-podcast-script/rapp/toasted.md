---
name: "rar-cat-agent-skills-generating-podcast-script"
description: "Turn a topic or a pile of source material \u2014 a newsletter, news digest, or set of articles \u2014 into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/generating_podcast_script", "rar_sha256": "cff2750f901c300399a635eded262076a53d362e5158e3b205d386850349e558", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.3", "author": "Remi Dyon", "tags": ["content", "podcast", "audio", "text_to_speech", "ssml", "news"]}
---

Podcast Script Generator — Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/generating-podcast-script/
  Upstream author: Remi Dyon
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `generating_podcast_script_agent.py` and embedded as the fenced Python below (sha256 cff2750f901c3003…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `generating_podcast_script_agent.py` first:

```bash
python3 generating_podcast_script_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 generating_podcast_script_agent.py   # or on stdin
python3 generating_podcast_script_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/generating_podcast_script_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/generating_podcast_script_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/generating_podcast_script/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Podcast Script Generator — Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/generating-podcast-script/
  Upstream author: Remi Dyon
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/generating_podcast_script',
    "version": '3.1.3',
    "display_name": 'Podcast Script Generator',
    "description": 'Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.',
    "author": 'Remi Dyon',
    "tags": ['content', 'podcast', 'audio', 'text_to_speech', 'ssml', 'news'],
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
        "upstream_slug": 'generating-podcast-script',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/generating-podcast-script/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'df5bcd321fd51546',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class GeneratingPodcastScript(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GeneratingPodcastScript'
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
    print(GeneratingPodcastScript().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
