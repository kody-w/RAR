---
name: "rar-aibast-library-supplier-claim-engagement"
description: "Points to \"Supplier Claim Engagement Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supplier_claim_engagement", "rar_sha256": "229e19e027b2c41ad7462145b3e592636ae5d2e50e41ccfaed46f87535a95f1a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["retail", "supplier", "claims", "returns", "service_levels", "retail_cpg"]}
---

Supplier Claim Engagement Agent — Points to "Supplier Claim Engagement Agent" in "AIBAST Agents Library" and doesn't do it itself: Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supplier_claim_engagement_agent.py` and embedded as the fenced Python below (sha256 229e19e027b2c41a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supplier_claim_engagement_agent.py` first:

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
Supplier Claim Engagement Agent — Points to "Supplier Claim Engagement Agent" in "AIBAST Agents Library" and doesn't do it itself: Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Supplier Claim Engagement Agent',
    "description": 'Points to "Supplier Claim Engagement Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Help retail claims teams recover more from suppliers by triaging damage, shortage, quality, and pricing claims, assembling evidence packs, drafting supplier claim notices, tracking response deadlines, and evaluating supplier responses, while every send, credit acceptance, and escalation stays with an authorized coordinator.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(SupplierClaimEngagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
