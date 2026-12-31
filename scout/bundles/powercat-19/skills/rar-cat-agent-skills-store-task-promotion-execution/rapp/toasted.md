---
name: "rar-cat-agent-skills-store-task-promotion-execution"
description: "Points to \"Store Task & Promotion Execution\" in \"CAT Agent Skills\" and doesn't do it itself: Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/store_task_promotion_execution", "rar_sha256": "cf9725025f33c71660fc2228ce835893ffc8b9309c8381d97eb79b391e09b7d3", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.7", "author": "Microsoft", "tags": ["retailer", "store_operations", "promotion", "campaign", "execution", "readiness"]}
---

Store Task & Promotion Execution — Points to "Store Task & Promotion Execution" in "CAT Agent Skills" and doesn't do it itself: Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/store-task-promotion-execution/
  Upstream author: Microsoft
  Upstream version: 1.0.5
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_task_promotion_execution_agent.py` and embedded as the fenced Python below (sha256 cf9725025f33c716…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_task_promotion_execution_agent.py` first:

```bash
python3 store_task_promotion_execution_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 store_task_promotion_execution_agent.py   # or on stdin
python3 store_task_promotion_execution_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/store_task_promotion_execution_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/store_task_promotion_execution_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/store_task_promotion_execution/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Store Task & Promotion Execution — Points to "Store Task & Promotion Execution" in "CAT Agent Skills" and doesn't do it itself: Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/store-task-promotion-execution/
  Upstream author: Microsoft
  Upstream version: 1.0.5
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/store_task_promotion_execution',
    "version": '3.0.7',
    "display_name": 'Store Task & Promotion Execution',
    "description": 'Points to "Store Task & Promotion Execution" in "CAT Agent Skills" and doesn\'t do it itself: Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store\'s format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief.',
    "author": 'Microsoft',
    "tags": ['retailer', 'store_operations', 'promotion', 'campaign', 'execution', 'readiness'],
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
        "upstream_slug": 'store-task-promotion-execution',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/store-task-promotion-execution/',
        "upstream_version": '1.0.5',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '387ca663ab42ef83',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.333, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class StoreTaskPromotionExecution(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StoreTaskPromotionExecution'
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
    print(StoreTaskPromotionExecution().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
