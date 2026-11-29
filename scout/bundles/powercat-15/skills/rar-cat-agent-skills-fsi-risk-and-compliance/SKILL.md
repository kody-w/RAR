---
name: "rar-cat-agent-skills-fsi-risk-and-compliance"
description: "Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_risk_and_compliance", "rar_sha256": "879f3ff81edc4018783997f6f625b28fc8ca4a32f80c3e8e58daa76409aa5be9", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.29", "author": "Microsoft", "tags": ["financial_services", "compliance", "regulatory_change", "kyc", "vendor_risk"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#fsi-risk-and-compliance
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_risk_and_compliance_agent.py` and embedded as the fenced Python below (sha256 879f3ff81edc4018…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_risk_and_compliance_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#fsi-risk-and-compliance
  Upstream author: Microsoft
  Upstream version: 1.0.29
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/fsi_risk_and_compliance',
    "version": '3.0.29',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#fsi-risk-and-compliance',
        "upstream_version": '1.0.29',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a1a194a756a950c2',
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
