---
name: "rar-cat-agent-skills-fsi-risk-and-compliance"
description: "Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_risk_and_compliance", "rar_sha256": "f58d082fe3a38b6b3a821fd490448ce7aafbf9482efa8c61bd75b1c0acd17d03", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.30", "author": "Microsoft", "tags": ["financial_services", "compliance", "regulatory_change", "kyc", "vendor_risk"]}
---

Risk and Compliance — Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/fsi-risk-and-compliance/
  Upstream author: Microsoft
  Upstream version: 1.0.29
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_risk_and_compliance_agent.py` and embedded as the fenced Python below (sha256 f58d082fe3a38b6b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_risk_and_compliance_agent.py` first:

```bash
python3 fsi_risk_and_compliance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fsi_risk_and_compliance_agent.py   # or on stdin
python3 fsi_risk_and_compliance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/fsi_risk_and_compliance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fsi_risk_and_compliance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/fsi_risk_and_compliance/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Risk and Compliance — Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/fsi-risk-and-compliance/
  Upstream author: Microsoft
  Upstream version: 1.0.29
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/fsi_risk_and_compliance',
    "version": '3.0.30',
    "display_name": 'Risk and Compliance',
    "description": 'Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records.',
    "author": 'Microsoft',
    "tags": ['financial_services', 'compliance', 'regulatory_change', 'kyc', 'vendor_risk'],
    "category": 'general',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'fsi-risk-and-compliance',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/fsi-risk-and-compliance/',
        "upstream_version": '1.0.29',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '3f5b1c8096dc1b90',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.8, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:audit', 'word:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FsiRiskAndCompliance(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FsiRiskAndCompliance'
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
    print(FsiRiskAndCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
