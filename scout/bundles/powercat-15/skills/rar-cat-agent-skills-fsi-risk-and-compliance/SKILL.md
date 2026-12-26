---
name: "rar-cat-agent-skills-fsi-risk-and-compliance"
description: "Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_risk_and_compliance", "rar_sha256": "f58d082fe3a38b6b3a821fd490448ce7aafbf9482efa8c61bd75b1c0acd17d03", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.30", "author": "Microsoft", "tags": ["financial_services", "compliance", "regulatory_change", "kyc", "vendor_risk"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/fsi_risk_and_compliance`. The original RAPP
agent is preserved byte-for-byte in `fsi_risk_and_compliance_agent.py` and in the RCI capsule.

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
