---
name: "rar-aibast-library-contract-risk-review"
description: "Points to \"Contract Risk Review Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate contract review processes to enable faster, lower-risk, and more successful negotiations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/contract_risk_review", "rar_sha256": "5590f69f9f83705e42e33bc6e4682412436193f850970d7b89788d13fe8098fd", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["contract", "risk", "legal", "compliance", "professional_services"]}
---

Contract Risk Review Agent — Points to "Contract Risk Review Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate contract review processes to enable faster, lower-risk, and more successful negotiations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `contract_risk_review_agent.py` and embedded as the fenced Python below (sha256 5590f69f9f83705e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `contract_risk_review_agent.py` first:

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
Contract Risk Review Agent — Points to "Contract Risk Review Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate contract review processes to enable faster, lower-risk, and more successful negotiations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.2.1',
    "display_name": 'Contract Risk Review Agent',
    "description": 'Points to "Contract Risk Review Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate contract review processes to enable faster, lower-risk, and more successful negotiations.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ContractRiskReview().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
