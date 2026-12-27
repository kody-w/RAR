---
name: "rar-aibast-library-supplier-claim-engagement"
description: "Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supplier_claim_engagement", "rar_sha256": "93bca25dcd8f0f7a2f79ba30cea2d1234b2753f3b1d4cfad7fe633b8c357be4b", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["retail", "supplier", "claims", "returns", "service_levels", "retail_cpg"]}
---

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
