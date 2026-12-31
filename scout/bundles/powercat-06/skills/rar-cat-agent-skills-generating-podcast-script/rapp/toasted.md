---
name: "rar-cat-agent-skills-generating-podcast-script"
description: "Points to \"Podcast Script Generator\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a topic or a pile of source material \u2014 a newsletter, news digest, or set of articles \u2014 into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/generating_podcast_script", "rar_sha256": "a7a4130e3750b58d30d1a296defa50c387046c5e81d797d8a7f617e7827e5395", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.4", "author": "Remi Dyon", "tags": ["content", "podcast", "audio", "text_to_speech", "ssml", "news"]}
---

Podcast Script Generator — Points to "Podcast Script Generator" in "CAT Agent Skills" and doesn't do it itself: Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `generating_podcast_script_agent.py` and embedded as the fenced Python below (sha256 a7a4130e3750b58d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `generating_podcast_script_agent.py` first:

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
Podcast Script Generator — Points to "Podcast Script Generator" in "CAT Agent Skills" and doesn't do it itself: Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.1.4',
    "display_name": 'Podcast Script Generator',
    "description": 'Points to "Podcast Script Generator" in "CAT Agent Skills" and doesn\'t do it itself: Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(GeneratingPodcastScript().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
