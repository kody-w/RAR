---
name: "rar-cat-agent-skills-wikipedia-human-style-writing"
description: "Points to \"Wikipedia Human Style Writing\" in \"CAT Agent Skills\" and doesn't do it itself: Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia's 'Signs of AI writing' field guide."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wikipedia_human_style_writing", "rar_sha256": "1b18f7b75120bf94ea1950e4c3be30f9be7aa113820db6c32fb53a164f883c3b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Chris Garty", "tags": ["writing", "content", "editing", "style", "humanize", "ai_detection", "wikipedia"]}
---

Wikipedia Human Style Writing — Points to "Wikipedia Human Style Writing" in "CAT Agent Skills" and doesn't do it itself: Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia's 'Signs of AI writing' field guide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wikipedia-human-style-writing/
  Upstream author: Chris Garty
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wikipedia_human_style_writing_agent.py` and embedded as the fenced Python below (sha256 1b18f7b75120bf94…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wikipedia_human_style_writing_agent.py` first:

```bash
python3 wikipedia_human_style_writing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wikipedia_human_style_writing_agent.py   # or on stdin
python3 wikipedia_human_style_writing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/wikipedia_human_style_writing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wikipedia_human_style_writing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/wikipedia_human_style_writing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Wikipedia Human Style Writing — Points to "Wikipedia Human Style Writing" in "CAT Agent Skills" and doesn't do it itself: Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia's 'Signs of AI writing' field guide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wikipedia-human-style-writing/
  Upstream author: Chris Garty
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/wikipedia_human_style_writing',
    "version": '2.1.4',
    "display_name": 'Wikipedia Human Style Writing',
    "description": 'Points to "Wikipedia Human Style Writing" in "CAT Agent Skills" and doesn\'t do it itself: Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia\'s \'Signs of AI writing\' field guide.',
    "author": 'Chris Garty',
    "tags": ['writing', 'content', 'editing', 'style', 'humanize', 'ai_detection', 'wikipedia'],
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
        "upstream_slug": 'wikipedia-human-style-writing',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/wikipedia-human-style-writing/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'db37a65a78421741',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing', 'word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WikipediaHumanStyleWriting(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WikipediaHumanStyleWriting'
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
    print(WikipediaHumanStyleWriting().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
