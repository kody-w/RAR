---
name: "rar-aibast-library-permit-license-management"
description: "Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/permit_license_management", "rar_sha256": "ebd029e9bb53144719df01f62ec15f7b431125872f38b21ad228e96a05042e7d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["permits", "licenses", "compliance", "regulatory", "energy", "renewals"]}
---

Permit Management Agent — Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/permit_license_management_stack/permit_license_management_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `permit_license_management_agent.py` and embedded as the fenced Python below (sha256 ebd029e9bb531447…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `permit_license_management_agent.py` first:

```bash
python3 permit_license_management_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 permit_license_management_agent.py   # or on stdin
python3 permit_license_management_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/permit_license_management_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/permit_license_management_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/permit_license_management/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Permit Management Agent — Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/permit_license_management_stack/permit_license_management_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/permit_license_management',
    "version": '3.2.0',
    "display_name": 'Permit Management Agent',
    "description": 'Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili…',
    "author": 'AIBAST',
    "tags": ['permits', 'licenses', 'compliance', 'regulatory', 'energy', 'renewals'],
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
        "upstream_slug": 'permit-license-management',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/permit_license_management_stack/permit_license_management_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'eefbf452f7f6dd94',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/permit_license_management_stack/permit_license_management_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:audit', 'word:compliance', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PermitLicenseManagement(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PermitLicenseManagement'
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
    print(PermitLicenseManagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
