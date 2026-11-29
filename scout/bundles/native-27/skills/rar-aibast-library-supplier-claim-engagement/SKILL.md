---
name: "rar-aibast-library-supplier-claim-engagement"
description: "Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supplier_claim_engagement", "rar_sha256": "93bca25dcd8f0f7a2f79ba30cea2d1234b2753f3b1d4cfad7fe633b8c357be4b", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["retail", "supplier", "claims", "returns", "service_levels", "retail_cpg"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/supplier_claim_engagement`. The original RAPP
agent is preserved byte-for-byte in `supplier_claim_engagement_agent.py` and in the RCI capsule.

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

Supplier Claim Engagement Agent — Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supplier_claim_engagement_stack/supplier_claim_engagement_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supplier_claim_engagement_agent.py` and embedded as the fenced Python below (sha256 93bca25dcd8f0f7a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supplier_claim_engagement_agent.py` first:

```bash
python3 supplier_claim_engagement_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 supplier_claim_engagement_agent.py   # or on stdin
python3 supplier_claim_engagement_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/supplier_claim_engagement_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/supplier_claim_engagement_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/supplier_claim_engagement/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Supplier Claim Engagement Agent — Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supplier_claim_engagement_stack/supplier_claim_engagement_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/supplier_claim_engagement',
    "version": '3.0.0',
    "display_name": 'Supplier Claim Engagement Agent',
    "description": 'Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator.',
    "author": 'AIBAST',
    "tags": ['retail', 'supplier', 'claims', 'returns', 'service_levels', 'retail_cpg'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'supplier-claim-engagement',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supplier_claim_engagement_stack/supplier_claim_engagement_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'e89efef4591acf07',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/supplier_claim_engagement_stack/supplier_claim_engagement_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class SupplierClaimEngagement(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SupplierClaimEngagement'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(SupplierClaimEngagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
