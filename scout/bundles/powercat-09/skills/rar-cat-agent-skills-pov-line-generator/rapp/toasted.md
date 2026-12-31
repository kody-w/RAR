---
name: "rar-cat-agent-skills-pov-line-generator"
description: "Points to \"POV Line Generator\" in \"CAT Agent Skills\" and doesn't do it itself: Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pov_line_generator", "rar_sha256": "4c468c4e6fd31d14a930479cd0846d63bf90b071f80949e57eaebaba7fb439f9", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["writing", "positioning", "marketing", "content", "social_media"]}
---

POV Line Generator — Points to "POV Line Generator" in "CAT Agent Skills" and doesn't do it itself: Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pov_line_generator_agent.py` and embedded as the fenced Python below (sha256 4c468c4e6fd31d14…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pov_line_generator_agent.py` first:

```bash
python3 pov_line_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pov_line_generator_agent.py   # or on stdin
python3 pov_line_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pov_line_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pov_line_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pov_line_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
POV Line Generator — Points to "POV Line Generator" in "CAT Agent Skills" and doesn't do it itself: Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pov_line_generator',
    "version": '2.1.4',
    "display_name": 'POV Line Generator',
    "description": 'Points to "POV Line Generator" in "CAT Agent Skills" and doesn\'t do it itself: Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.',
    "author": 'Simon Owen',
    "tags": ['writing', 'positioning', 'marketing', 'content', 'social_media'],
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
        "upstream_slug": 'pov-line-generator',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a5bb87c7c037065c',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing', 'word:generate'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PovLineGenerator(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PovLineGenerator'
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
    print(PovLineGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
