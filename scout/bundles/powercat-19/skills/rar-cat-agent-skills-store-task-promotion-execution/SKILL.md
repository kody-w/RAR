---
name: "rar-cat-agent-skills-store-task-promotion-execution"
description: "Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/store_task_promotion_execution", "rar_sha256": "73cb9ffc8f3bfb09d23ee6d00e82f85be36781d028d3b5ecaaf4ea1027a41335", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.5", "author": "Microsoft", "tags": ["retailer", "store_operations", "promotion", "campaign", "execution", "readiness"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#store-task-promotion-execution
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_task_promotion_execution_agent.py` and embedded as the fenced Python below (sha256 73cb9ffc8f3bfb09…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_task_promotion_execution_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#store-task-promotion-execution
  Upstream author: Microsoft
  Upstream version: 1.0.5
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/store_task_promotion_execution',
    "version": '3.0.5',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#store-task-promotion-execution',
        "upstream_version": '1.0.5',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '64379dca3e8a5833',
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
