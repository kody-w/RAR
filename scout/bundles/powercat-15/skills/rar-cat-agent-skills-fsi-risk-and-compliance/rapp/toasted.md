---
name: "rar-cat-agent-skills-fsi-risk-and-compliance"
description: "Points to \"Risk and Compliance\" in \"CAT Agent Skills\" and doesn't do it itself: Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_risk_and_compliance", "rar_sha256": "51fc77e125016fedff1a523fc1b5d631a0f9a4a3570c2857460c62b9f0d7e49c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.31", "author": "Microsoft", "tags": ["financial_services", "compliance", "regulatory_change", "kyc", "vendor_risk"]}
---

Risk and Compliance — Points to "Risk and Compliance" in "CAT Agent Skills" and doesn't do it itself: Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_risk_and_compliance_agent.py` and embedded as the fenced Python below (sha256 51fc77e125016fed…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_risk_and_compliance_agent.py` first:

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
Risk and Compliance — Points to "Risk and Compliance" in "CAT Agent Skills" and doesn't do it itself: Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.31',
    "display_name": 'Risk and Compliance',
    "description": 'Points to "Risk and Compliance" in "CAT Agent Skills" and doesn\'t do it itself: Cited working papers for compliance, risk, and audit teams: regulatory change triage, policy gap tables, exam request trackers, enforcement read-across, vendor SOC 2 reviews, and KYC research records.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(FsiRiskAndCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
