---
name: "rar-aibast-library-fs-customer-onboarding"
description: "Points to \"Customer Onboarding Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fs_customer_onboarding", "rar_sha256": "c2a2856ccf45a4cd96e4c0e88e684bd28333979b4830ae911e7f191bda7b7487", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["kyc", "onboarding", "account_setup", "compliance", "financial_services"]}
---

Customer Onboarding Agent — Points to "Customer Onboarding Agent" in "AIBAST Agents Library" and doesn't do it itself: Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/customer_onboarding_fs_stack/customer_onboarding_fs_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fs_customer_onboarding_agent.py` and embedded as the fenced Python below (sha256 c2a2856ccf45a4cd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fs_customer_onboarding_agent.py` first:

```bash
python3 fs_customer_onboarding_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fs_customer_onboarding_agent.py   # or on stdin
python3 fs_customer_onboarding_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/fs_customer_onboarding_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fs_customer_onboarding_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/fs_customer_onboarding/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Customer Onboarding Agent — Points to "Customer Onboarding Agent" in "AIBAST Agents Library" and doesn't do it itself: Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/customer_onboarding_fs_stack/customer_onboarding_fs_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/fs_customer_onboarding',
    "version": '3.1.1',
    "display_name": 'Customer Onboarding Agent',
    "description": 'Points to "Customer Onboarding Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk.',
    "author": 'AIBAST',
    "tags": ['kyc', 'onboarding', 'account_setup', 'compliance', 'financial_services'],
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
        "upstream_slug": 'fs-customer-onboarding',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/customer_onboarding_fs_stack/customer_onboarding_fs_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '07bc1697d6118674',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/customer_onboarding_fs_stack/customer_onboarding_fs_agent.py'},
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


class FsCustomerOnboarding(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FsCustomerOnboarding'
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
    print(FsCustomerOnboarding().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
