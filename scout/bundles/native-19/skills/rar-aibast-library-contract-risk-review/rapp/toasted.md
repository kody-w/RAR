---
name: "rar-aibast-library-contract-risk-review"
description: "Automate contract review processes to enable faster, lower-risk, and more successful negotiations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/contract_risk_review", "rar_sha256": "5acb3eefbf84a597fe43c89c0d4bc51b56ffed83b27dbcc527151d43a00faf3a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["contract", "risk", "legal", "compliance", "professional_services"]}
---

Contract Risk Review Agent — Automate contract review processes to enable faster, lower-risk, and more successful negotiations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/contract_risk_review_stack/contract_risk_review_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `contract_risk_review_agent.py` and embedded as the fenced Python below (sha256 5acb3eefbf84a597…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `contract_risk_review_agent.py` first:

```bash
python3 contract_risk_review_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 contract_risk_review_agent.py   # or on stdin
python3 contract_risk_review_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/contract_risk_review_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/contract_risk_review_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/contract_risk_review/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Contract Risk Review Agent — Automate contract review processes to enable faster, lower-risk, and more successful negotiations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/contract_risk_review_stack/contract_risk_review_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/contract_risk_review',
    "version": '3.2.0',
    "display_name": 'Contract Risk Review Agent',
    "description": 'Automate contract review processes to enable faster, lower-risk, and more successful negotiations.',
    "author": 'AIBAST',
    "tags": ['contract', 'risk', 'legal', 'compliance', 'professional_services'],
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
        "upstream_slug": 'contract-risk-review',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/contract_risk_review_stack/contract_risk_review_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '9fc501e9d0af626d',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/professional_services_stacks/contract_risk_review_stack/contract_risk_review_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.833, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'tag:risk', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ContractRiskReview(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ContractRiskReview'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(ContractRiskReview().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
