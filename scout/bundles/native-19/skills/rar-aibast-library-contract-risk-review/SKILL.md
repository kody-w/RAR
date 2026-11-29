---
name: "rar-aibast-library-contract-risk-review"
description: "Automate contract review processes to enable faster, lower-risk, and more successful negotiations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/contract_risk_review", "rar_sha256": "5acb3eefbf84a597fe43c89c0d4bc51b56ffed83b27dbcc527151d43a00faf3a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["contract", "risk", "legal", "compliance", "professional_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/contract_risk_review`. The original RAPP
agent is preserved byte-for-byte in `contract_risk_review_agent.py` and in the RCI capsule.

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
