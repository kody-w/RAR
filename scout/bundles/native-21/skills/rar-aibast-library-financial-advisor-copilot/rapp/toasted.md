---
name: "rar-aibast-library-financial-advisor-copilot"
description: "Points to \"Financial Advisor Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/financial_advisor_copilot", "rar_sha256": "c6c578ca57166675cc1e8cd9ae236247cdb41cd9837273dc97a91b97ce438867", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["advisor", "portfolio", "investment", "compliance", "financial_services"]}
---

Financial Advisor Agent — Points to "Financial Advisor Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/financial_advisor_copilot_stack/financial_advisor_copilot_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `financial_advisor_copilot_agent.py` and embedded as the fenced Python below (sha256 c6c578ca57166675…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `financial_advisor_copilot_agent.py` first:

```bash
python3 financial_advisor_copilot_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 financial_advisor_copilot_agent.py   # or on stdin
python3 financial_advisor_copilot_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/financial_advisor_copilot_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/financial_advisor_copilot_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/financial_advisor_copilot/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Financial Advisor Agent — Points to "Financial Advisor Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/financial_advisor_copilot_stack/financial_advisor_copilot_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/financial_advisor_copilot',
    "version": '3.0.1',
    "display_name": 'Financial Advisor Agent',
    "description": 'Points to "Financial Advisor Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate branch banking and advisory workflows to streamline customer interactions, strengthen compliance, and improve financial guidance.',
    "author": 'AIBAST',
    "tags": ['advisor', 'portfolio', 'investment', 'compliance', 'financial_services'],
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
        "upstream_slug": 'financial-advisor-copilot',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/financial_advisor_copilot_stack/financial_advisor_copilot_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4fc653fd82c81c94',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/financial_advisor_copilot_stack/financial_advisor_copilot_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.75, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FinancialAdvisorCopilot(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FinancialAdvisorCopilot'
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
    print(FinancialAdvisorCopilot().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
