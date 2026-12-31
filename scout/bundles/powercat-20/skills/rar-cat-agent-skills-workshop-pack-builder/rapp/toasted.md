---
name: "rar-cat-agent-skills-workshop-pack-builder"
description: "Points to \"Workshop Pack Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/workshop_pack_builder", "rar_sha256": "e3d73d8b9f3e8f811f1e7bd76e823dedf02fbef993c796296aee74908cbbcad6", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Manuela Pichler", "tags": ["workshop", "training", "facilitation", "learning_design", "slide_deck", "exercises", "branding"]}
---

Workshop Pack Builder — Points to "Workshop Pack Builder" in "CAT Agent Skills" and doesn't do it itself: Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/workshop-pack-builder/
  Upstream author: Manuela Pichler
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `workshop_pack_builder_agent.py` and embedded as the fenced Python below (sha256 e3d73d8b9f3e8f81…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `workshop_pack_builder_agent.py` first:

```bash
python3 workshop_pack_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 workshop_pack_builder_agent.py   # or on stdin
python3 workshop_pack_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/workshop_pack_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/workshop_pack_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/workshop_pack_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Workshop Pack Builder — Points to "Workshop Pack Builder" in "CAT Agent Skills" and doesn't do it itself: Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/workshop-pack-builder/
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/workshop_pack_builder',
    "version": '3.0.2',
    "display_name": 'Workshop Pack Builder',
    "description": 'Points to "Workshop Pack Builder" in "CAT Agent Skills" and doesn\'t do it itself: Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources.',
    "author": 'Manuela Pichler',
    "tags": ['workshop', 'training', 'facilitation', 'learning_design', 'slide_deck', 'exercises', 'branding'],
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
        "upstream_slug": 'workshop-pack-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/workshop-pack-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '5a8724fd295873f3',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:deck'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WorkshopPackBuilder(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkshopPackBuilder'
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
    print(WorkshopPackBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
