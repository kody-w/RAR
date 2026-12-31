---
name: "rar-aibast-library-account-risk-assessment"
description: "Points to \"Account Risk Assessment\" in \"AIBAST Agents Library\" and doesn't do it itself: Assesses deal risk, churn probability, and financial health with mitigation recommendations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_risk_assessment", "rar_sha256": "731e1d4aaee56858444c93d14c2c69d432da0d0230a4193857e5962f4cf580bb", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "risk_assessment", "churn_prediction", "deal_risk"]}
---

Account Risk Assessment — Points to "Account Risk Assessment" in "AIBAST Agents Library" and doesn't do it itself: Assesses deal risk, churn probability, and financial health with mitigation recommendations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/risk_assessment_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `account_risk_assessment_agent.py` and embedded as the fenced Python below (sha256 731e1d4aaee56858…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `account_risk_assessment_agent.py` first:

```bash
python3 account_risk_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 account_risk_assessment_agent.py   # or on stdin
python3 account_risk_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/account_risk_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/account_risk_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/account_risk_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Account Risk Assessment — Points to "Account Risk Assessment" in "AIBAST Agents Library" and doesn't do it itself: Assesses deal risk, churn probability, and financial health with mitigation recommendations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/risk_assessment_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/account_risk_assessment',
    "version": '3.0.1',
    "display_name": 'Account Risk Assessment',
    "description": 'Points to "Account Risk Assessment" in "AIBAST Agents Library" and doesn\'t do it itself: Assesses deal risk, churn probability, and financial health with mitigation recommendations.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'risk_assessment', 'churn_prediction', 'deal_risk'],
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
        "upstream_slug": 'account-risk-assessment',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/risk_assessment_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '375fe169ce14129a',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/risk_assessment_agent.py'},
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


class AccountRiskAssessment(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AccountRiskAssessment'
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
    print(AccountRiskAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
