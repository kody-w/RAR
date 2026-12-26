---
name: "rar-cat-agent-skills-store-task-promotion-execution"
description: "Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/store_task_promotion_execution", "rar_sha256": "03bce191acb234aa39d215bf002f59aefeb80d62f3bff630a3fdd1c85e1727bb", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.6", "author": "Microsoft", "tags": ["retailer", "store_operations", "promotion", "campaign", "execution", "readiness"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/store_task_promotion_execution`. The original RAPP
agent is preserved byte-for-byte in `store_task_promotion_execution_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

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
