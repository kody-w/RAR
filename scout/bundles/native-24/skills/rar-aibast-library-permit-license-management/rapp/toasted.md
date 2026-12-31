---
name: "rar-aibast-library-permit-license-management"
description: "Points to \"Permit Management Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/permit_license_management", "rar_sha256": "218f4b9a2aab6c9caef68c85105799f03504d11ac8313e3929dcaba8512fb86c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["permits", "licenses", "compliance", "regulatory", "energy", "renewals"]}
---

Permit Management Agent — Points to "Permit Management Agent" in "AIBAST Agents Library" and doesn't do it itself: Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `permit_license_management_agent.py` and embedded as the fenced Python below (sha256 218f4b9a2aab6c9c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `permit_license_management_agent.py` first:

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
Permit Management Agent — Points to "Permit Management Agent" in "AIBAST Agents Library" and doesn't do it itself: Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.2.1',
    "display_name": 'Permit Management Agent',
    "description": 'Points to "Permit Management Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Review a synthetic renewables permit portfolio: status, permits expiring soon, renewal calendar, the emergency renewal package, compliance gaps, and application status. Use for permit and license tracking or audit-readiness questions. The agent never submits, renews, amends, or represents approval of a permit, and never sends notices; authorized staff must review and use future authenticated fili…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PermitLicenseManagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
