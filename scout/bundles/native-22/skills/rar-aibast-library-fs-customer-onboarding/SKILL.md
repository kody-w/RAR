---
name: "rar-aibast-library-fs-customer-onboarding"
description: "Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fs_customer_onboarding", "rar_sha256": "53130186aafcb078937f3d6f7f922ee9db7c42628e7fdb74e523a6adc2df9d19", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["kyc", "onboarding", "account_setup", "compliance", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/fs_customer_onboarding`. The original RAPP
agent is preserved byte-for-byte in `fs_customer_onboarding_agent.py` and in the RCI capsule.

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
