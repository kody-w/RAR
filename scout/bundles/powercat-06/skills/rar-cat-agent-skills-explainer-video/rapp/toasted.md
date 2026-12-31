---
name: "rar-cat-agent-skills-explainer-video"
description: "Points to \"Explainer Video\" in \"CAT Agent Skills\" and doesn't do it itself: Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/explainer_video", "rar_sha256": "39cc0a37d93699eb081a6b357c4d5c16321ec37a71981c55f703c5ebb8b75e87", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Damien Bird", "tags": ["video", "education", "training", "communication"]}
---

Explainer Video — Points to "Explainer Video" in "CAT Agent Skills" and doesn't do it itself: Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/explainer-video/
  Upstream author: Damien Bird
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `explainer_video_agent.py` and embedded as the fenced Python below (sha256 39cc0a37d93699eb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `explainer_video_agent.py` first:

```bash
python3 explainer_video_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 explainer_video_agent.py   # or on stdin
python3 explainer_video_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/explainer_video_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/explainer_video_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/explainer_video/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Explainer Video — Points to "Explainer Video" in "CAT Agent Skills" and doesn't do it itself: Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/explainer-video/
  Upstream author: Damien Bird
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/explainer_video',
    "version": '3.0.4',
    "display_name": 'Explainer Video',
    "description": 'Points to "Explainer Video" in "CAT Agent Skills" and doesn\'t do it itself: Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots.',
    "author": 'Damien Bird',
    "tags": ['video', 'education', 'training', 'communication'],
    "category": 'creative',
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
        "upstream_slug": 'explainer-video',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/explainer-video/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e1b7b2fae05c523e',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:communication'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ExplainerVideo(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ExplainerVideo'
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
    print(ExplainerVideo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
