---
name: "rar-cat-agent-skills-store-task-promotion-execution"
description: "Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/store_task_promotion_execution", "rar_sha256": "03bce191acb234aa39d215bf002f59aefeb80d62f3bff630a3fdd1c85e1727bb", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.6", "author": "Microsoft", "tags": ["retailer", "store_operations", "promotion", "campaign", "execution", "readiness"]}
---

Store Task & Promotion Execution — Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_task_promotion_execution_agent.py` and embedded as the fenced Python below (sha256 03bce191acb234aa…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_task_promotion_execution_agent.py` first:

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
Store Task & Promotion Execution — Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.6',
    "display_name": 'Store Task & Promotion Execution',
    "description": "Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief.",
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(StoreTaskPromotionExecution().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
