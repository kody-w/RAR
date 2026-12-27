---
name: "rar-aibast-library-fs-customer-onboarding"
description: "Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fs_customer_onboarding", "rar_sha256": "53130186aafcb078937f3d6f7f922ee9db7c42628e7fdb74e523a6adc2df9d19", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["kyc", "onboarding", "account_setup", "compliance", "financial_services"]}
---

Customer Onboarding Agent — Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fs_customer_onboarding_agent.py` and embedded as the fenced Python below (sha256 53130186aafcb078…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fs_customer_onboarding_agent.py` first:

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
Customer Onboarding Agent — Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.1.0',
    "display_name": 'Customer Onboarding Agent',
    "description": 'Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(FsCustomerOnboarding().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
