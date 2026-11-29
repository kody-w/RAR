---
name: "rar-aibast-library-permit-license-management"
description: "Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/permit_license_management", "rar_sha256": "ebd029e9bb53144719df01f62ec15f7b431125872f38b21ad228e96a05042e7d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["permits", "licenses", "compliance", "regulatory", "energy", "renewals"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/permit_license_management`. The original RAPP
agent is preserved byte-for-byte in `permit_license_management_agent.py` and in the RCI capsule.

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
