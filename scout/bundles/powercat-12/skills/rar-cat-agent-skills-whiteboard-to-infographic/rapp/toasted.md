---
name: "rar-cat-agent-skills-whiteboard-to-infographic"
description: "Points to \"Whiteboard to Infographic\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent's Python container."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/whiteboard_to_infographic", "rar_sha256": "f3cd4c382487786c16c06fd5a91c0662bf0a2c5925f4d8eed698f28ca6728da1", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Andy Zehr", "tags": ["infographic", "whiteboard", "powerpoint", "presentations", "diagrams", "design", "consulting"]}
---

Whiteboard to Infographic — Points to "Whiteboard to Infographic" in "CAT Agent Skills" and doesn't do it itself: Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent's Python container.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/whiteboard-to-infographic/
  Upstream author: Andy Zehr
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `whiteboard_to_infographic_agent.py` and embedded as the fenced Python below (sha256 f3cd4c382487786c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `whiteboard_to_infographic_agent.py` first:

```bash
python3 whiteboard_to_infographic_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 whiteboard_to_infographic_agent.py   # or on stdin
python3 whiteboard_to_infographic_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/whiteboard_to_infographic_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/whiteboard_to_infographic_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/whiteboard_to_infographic/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Whiteboard to Infographic — Points to "Whiteboard to Infographic" in "CAT Agent Skills" and doesn't do it itself: Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent's Python container.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/whiteboard-to-infographic/
  Upstream author: Andy Zehr
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/whiteboard_to_infographic',
    "version": '3.0.4',
    "display_name": 'Whiteboard to Infographic',
    "description": 'Points to "Whiteboard to Infographic" in "CAT Agent Skills" and doesn\'t do it itself: Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent\'s Python container.',
    "author": 'Andy Zehr',
    "tags": ['infographic', 'whiteboard', 'powerpoint', 'presentations', 'diagrams', 'design', 'consulting'],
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
        "upstream_slug": 'whiteboard-to-infographic',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/whiteboard-to-infographic/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c26db1029ec52406',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.571, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint', 'tag:presentations'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WhiteboardToInfographic(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WhiteboardToInfographic'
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
    print(WhiteboardToInfographic().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
