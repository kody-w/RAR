---
name: "rar-aibast-library-reporting-package-validation"
description: "Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/reporting_package_validation", "rar_sha256": "a44deb6554e1a47d2e16cfd68bce5469435b60873a1fb7e857c477f1272f9b28", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["finance", "fp_and_a", "month_end_close", "variance_analysis", "reporting_validation"]}
---

Reporting Package Validation Agent — Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/reporting_package_validation_stack/reporting_package_validation_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reporting_package_validation_agent.py` and embedded as the fenced Python below (sha256 a44deb6554e1a47d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reporting_package_validation_agent.py` first:

```bash
python3 reporting_package_validation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 reporting_package_validation_agent.py   # or on stdin
python3 reporting_package_validation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/reporting_package_validation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/reporting_package_validation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/reporting_package_validation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Reporting Package Validation Agent — Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/reporting_package_validation_stack/reporting_package_validation_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/reporting_package_validation',
    "version": '3.0.0',
    "display_name": 'Reporting Package Validation Agent',
    "description": 'Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis…',
    "author": 'AIBAST',
    "tags": ['finance', 'fp_and_a', 'month_end_close', 'variance_analysis', 'reporting_validation'],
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
        "upstream_slug": 'reporting-package-validation',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/reporting_package_validation_stack/reporting_package_validation_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'acf16edec9f02585',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/reporting_package_validation_stack/reporting_package_validation_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.667, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:validate'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ReportingPackageValidation(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ReportingPackageValidation'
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
    print(ReportingPackageValidation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOjWJbmX1H7S2a2IgOBWKOszAaEBAjEjgTKSAtj3/ddafXf+8rdY8merOoas3mYh5E/uOAezvnO9t2DXf3x4o5DUncvn15ogaEN8+XDSxD2fpc2Q1pX4PbVLdLAHcKNuynrakh+Datg04VN3Q1pFW8a18/dONx4YVR3QKha6wpcjWkR9JshCTfhEvrjkE7hq+inTZQW4SatBjcPN3M6JJu+Hjs/3BRpFQJFH55rYdylw7rxk9DPn1rcYdOHjds9YZRp3z8NA0zuJurqEgB7gxMGm0fY1R82QTqlPUC/mdwudSug3I3dtOoHgCuIw+HNbrg0hVu5TzeBiS7skxpgBk93AGy38boUyALVfl35aZG+Cn4ADm7quQq7X7t6fFoMFz98DdWmHcMxfAoEAFHQudHwg+/9WJZut37cmMkTTVgNm7QHyt3g17oq1r9t0mFThU+7Td0PPdCQgbBUbvFhEwbp641+9IDvn0dkh+AgS+Hilk0R9i+ffvv9w0sKvr98+uPFL9we3HrRvyZIfcvPexafKf3wAtyOgUyzgsw/r5uwA8krwa0gjDbvVz/3YRF92Pznf+az28X9L58+V5v3z+eX558+Vq8JHmq3f0bCdxvXA4EagJd0Mbvr078BOPEKfugAmI9vT37XVDebvz/Xfn4z8hEk5+fPLzWA8Ir188svm7oD9rrx+f3jU0vz8y8fi3oOu59/+a4HxCYL/eGpDKD++OX9+l0tEPwumkabL4Z6PLzbAvlNmxAo/8G/5+cN+ru695B8eRP+uW4+bP5a89OfvwO8by3kAb1/rRbEADz58jGr0+rndxtdPYXVs1p//uWfqX1tiCLth39L729vihNQZCBa7yH55cNr+n7fbN99+6bzn5t99sn/iSdA/Ku5b4H6Z7pfM/vfVD+poP+Wy79U91cPbP+++e2f+vavHviwiT6/sGHx7HvXK8JPmz9eS+S3n4LvN3/6/R9A9f+oxnhls6eGL6VbpVHYD1++/PbTG8n99PtvP40NqOLQLb+MXfFXOv8qrq92/hTBd6mf//wssG9VeQUIavOthzZ/1M1/dP/4uHmlgO/3+0+bHzvx+dlunk58NfoWgh+6sQdYf4jjLy//ALwDWLUb/dflH2ln8847m+/Es6Ffae9JYDC6+f/byv+D28qzwmiO048cbR7ZzVE2dedNN0A7PLW/TQvPKIK8AP+Ate+8/7T9zM3XEv9cFanXAXx/e5N8y9GbzFvZjB3wVaf1V/0glgDoU286fNwIA9DcdSloMPdz9bWXQCA2wJ3XNBS1n4PHh/qbwefqV6SJ2yfP6++8+hr0LniG8nMFFkavSP1NFIaBB0roNVlu8LU+q2e91dFmTlI/+ZNXG6C9W5/6NwDEM4ggcx+foZNr4Caoodfy+Sb+mhCAIhh9gDYJu/Dj5vasPUB9PShwsJk9ZUAUfnpVtSlDEGMA8VuE+8Rt3sDUXf4V4LM8pzScf4z/+xKog2fLAmuvSJ7ggU73Wdqfq/nZJkG4vOX1G8r3TAGl5bOmXx/6c7LfPd382PJ/+1y9IvxWer5bFE+2/CE0myHsyv61gEEzgsZL6jJ8L5/wvU0/vnGb8bVn37B82rzNpG/M0W+k9/s/l6nf1X0dDa90ZP05MZ82yTA0/ScIikE/jt5Hvy6hb09AbuqBeeXXV8T9r++mIK+oPejpOfS2AP2vv5aL0mcppW7xpQ+7KfXD/ks/gOrpoW/c9eWdu75M36jvTeZfi7wa+tisf/LoLQNf4/Cnpfcu+LSBP+4+7p5LEoDzLPP3z6fNRTCfcdXD7wUBFNYlMPjM07rx1s3bqN9DX0UAjrgL46fwG6QeYAJdEL7RCEjZ5+pb0bw3lJ+AgTIEHNfXPzT6M+HPEngnYt+tqhoQLliqBmA7eNJhHH58zqNP4H348qkai+LDS+WW4f80wj5ZG9Q0iMFz6gXdBTapIQ1fr4BHYCF1n9///C6jvH5xi7faB0mpArd7ZZD3Xnon9A/PCaUC7POcM58bxdukC6ZjdyyGJ+RhbZ4Y38ba50b4bZf8362+NjuwEdSfnj3/YfPcID5svg0nYG94HxefmsNqBJP4b8/B6OknEAX/vsl+ez3zwpff/wLG+5z0T0CkT755MtSbu2HwnUxeU9a4A+BMS5cApNofy2dTgz7tVzDgl3/hNjDYhe2YAhZ/Qv4eg+/Q6jc8/3h1ZXh7zfjj5SsdvSfvKfIGEzTZr70P9kAIlDUwCK7fyhCsfW3Jr734r9rp/VHAnAiGg2ddFA1CD8cwNIRdlAiQEMb9KMBJzw8xFKfQPebhO5LYu3DkESGJET5KEBGMEEhEeQgJ9L3V8RfAJmX6hEO47o6Ioj3qYxTpYni4J6OdS+IRQoYeSfg4HuEu5cPfH80B8b77+ObTM4ANGBEAlTwj+MfLu6t/vHg4CiR5tBfot88B2sIetJcyvZK21Y5c4oiMQytkRgLFt6Qknwd3DEzs2t2Q68BittFHKetwicI4wswq9Pl419eYWh4YzZOY6sOPHXukGca4TZVYOUWXIhNDL3g4dTwMk/ue2Z55CEJoCBfIrfK4wHyNn+or7F7TzoUd3NLO0GEfHKqy2JVC2RfGGdnfuBsZVnNBdGfmiGPuUCGIGDTR4uC0RW1v0ZybSZDe4BvXHDsH4tBB9tsmHdP1aBjrNaud9JyPrU3pRQl76ZyWFlbjyHkoGBGxpDLQgodkSfNitSHaM1x2CjFZOLjGaun9XTXhJTICsx+J6/bsVb537+7I2VuhMLNUwyl21vY245hvdw/GfZgwRW4rEb9mQgOnklIw1+aa02aI9xfCNyHdvZ4XmReBdIatu6PNRQs1xsgkS6exWDml6QELBXxzPl2O5a2E2kjr+iuUtjdQCRmuMDq01nWmjOQRmdOsv3j0/uSFregQVpEWN3EKOCe6hZoj9am51S57JQOIiLFq7vCZPeFpXOxclwiMWmWVk9mSt9FZx/6WLMJyCdbducIdMTpEyqBcumO027N3177A51bIiMmxI2mtVlvFIzTEdtPVNrh0MB5HEFtpu9Un69o6NZ0uBB8mW+EOaZZZiiO83+dabPf4dqriqUkfrVrTdE8xjZ14jEnrCUc7akeloXWA7lanZXV8dlSSMtpZcnEXviSoNd+NNvUkRXdvj5MhNN5gmy1/3yrQDibrkCvuic426pXhnPrRshQxx3l0V8kG5psynvYRxF6EuGRmu8g1tqSlNIPsU2LyJ55PlwXaXgvYmqVCLhKvEzCbqzt3S8qObRC2mB2EWGgXr8gaRjixecv210KzTvQBCWA7b7uZs3xJnFNhEFLLqA61IPRzA99tY9G1Q4Of21wQ8H5trUQ2Pfc21I6Sl8tlyLk0K+BYmKDampGjx21397viG4pcpOVxXQdF3sZXe+a58ErBxeqvge8XuaTTRJClriYX2TV2M8/S+Nu1aRhVPsxFo9uuJ1Zy3jdn5MqH+lpUHIVb7clAhPp66jGxqSsZua008mDNAlPuu6Z0VoO8crfzMNjrycxlBfGEx9i0/Mz3uAawdLfowt0M7EE94xU+aBQaRYnELlM2bKPogClT1UDQSCkSow2GRPfWLXNi/nCmyUDAKvGsLYY/b43bpfNPw0BeoqNIuYkP32rhdL8aFtMGR7Y7ozfm2OZFRmdsfGKORSaLTMQ2LB7GVyeJreOj5xGGWrRBE8orNel7q1Nl7xBEPSUHrWxQiXxHSD2fZ24syOGoI2JxlZYjLh1MSyFr8XQR+3I9Ge2YgW2NpBtJLkojw+l25eX5ysb36G7G0Vw7WVMQF7Vnt75eMA/CWsXLPrK6mHmsS6r0xehqiKIiOqOdJkdOCCvprl1pDvKlUuW2OO72ZQJYX8NsJ1JP2nUmTlpcGaeLlcSql+aZU9kVdEo6DN6xsd6L9h4viesCqTnPmD5+2IVIR9+GG7PkmoqdpJG/Vix8rHvi6Ld5TDRyjCNrHEngReXMzeVyvF3LHa5zIUs+TB5U7bFrQ4ikghOnr+4DcWsHxU8T0hKO5k18IBtnN9rTsKLgInqBp8PW9NiysPZR5yFRYBRq7J7z3pKKMRDNnu5nulVPqBZa8ANfsUy7YCgc3FyZWI4myU77Wp/6QxBQh5MwdJC8yFHVoRHNy3tHYxJEuxO5vUWcLr/KmYAvMNedr2yytnF3G9ddb2mguSOR1q6+7CYsKBnFKDG80ZhULqf8ApV3Vdnqp3xlynN36jyThjM+2euWbxbXpD8lVuktTipHaZSzLbPcnel8Oh4aMDyajVmxN2dUx2Z/yHzexoRSJ/A7sR9wlY/y6NbiBIdoSjbUjUQFF66tYFMpCqKFsHC24frcLo/iWDckdhLbsSAEER27YqfYe6RGj758nWomPexyqF9621cuqZFJ0rAOrHM/XYbi7o1dLE07z3lEu/JoL0txzwcvpFaprRCIwC1GXiUtnW5sjol4GLVTwUfF0iFJXO8bJSTZbNUIPT1nWCPAqKqKJ6Q06DwY9VmBZFFdTkVA5dJyhUnzRJy4bXKHdCdOsh08ypdT3xI4ZvLQSaEPZggYZxWk7PawfeJCc8oyB76xHAZQEzmZJ2ZpMaR3PiBbeq1ul/vaTZcAwdtYy+z9Mh1XBQ9vBKQF3OQcKImFguvVmMJbjhEwLl/r8HoV8LHTXUbF8Z1sXkv7kFh7UVzOtk6GeoIeMtVmWpVKdFBD98e+VuGajYt5J2C5db6akkTkgowTBWtuxysRjwpHz/zO8nRZXG415NaCYwSK3e3vNwtL8kN3QIxce0TxiXUsAgxUVbXAfniWbiHv7oy5s7NK0c83yziiSb5d26YwDgKXp0VRXAjGLJEAZIpGIy5pkSNKZcqppaCjeRKnroJB5UTQlt9DvblF/YN3ag47HuxhFHqNJM/NpbyHKwOF9takwtqsIaksFlw8lHDPw9Z4FmpoFGy0ftw12WrzINA02GfAVl0Zq2gdytI6TwlkcvRhh7jn6U5mTAX3re9Uq0/f0B2nFepMGnSwLTn/1hiccdfLfspWH/EI2T/jdH7aWXd8t1x8h8eok+7rYqLPvmZGwRagz92sp9k+0KUWDOTj7l60hmlX7vVo2xGr8EFZd7UVTG59iZFzSjkhjQyEr8HpUlxUT0xIlZ45Gk3v5K2xZ2YHufOB2jHTmu8TtliymGkJLU0h3Us1kfXzqH+IsonOTHPTz4/JIBjkDpeXe3vWHam6tVrfnK6rVo+0oyt4FUcE5RkRoeUNc4191bShfodbV2JCGpaZhauUG6cSDfWAecjNcKDittligo9YptfMK4qoqn3sI9Hjj0LQNsExVtzBftzEfTUcRecSG4I36wIWEfqN3/Wt4fCpzAlcsfi2t1LZGehQMXE9P+yKL3lsR40pCC2CC0nBS0zNbV1tOiVXceRvCpSyqVQz3T6t0hzPaGy9XBh3x+3CQyzjZbk8wHBtXwY+u1z0KeVPD61SBvEq8o0yG0xknXHlsTB4VT1Go3DO0epm8cFYA9kxBPQAt6NxOrRJiR3qYF4YrQj2aa6EZWdBNB/347kkHq4Rk1d2p+YP9XBAmHSxRPmWOq12SDiZuLO2wCAKliKNbkRwzcBwItwdiR0g/ZbQ23hVj/dYbGtpKo4V05zUTGYPWHEdo60UHmdb3y3BjjCFSGvqPIbz5sh4Ajf0lVEYd0Rn78TRJtbVDVFOHI/roUvYU7WOrOhQd9DS2VKxw93l7tpFcXcXmbC33YW9jXOOUKnbeydXv7UXn7XO3NmxcxSxMMa8w49xhgMV2xVOAhMWua53Bm48LG2jeKcrzp66PKgjE+r0qTNoDyvFdGcumJpMD+OWlH4cpUScmiueMNf1SBXQSiI+Jub13WuPxTV/ALqeUBbM+PnlbBqXs9o1+34hUZ+75Wt20ffYCpUwfSyW8SBcjGmvn2vLRzJcYIfdcR6HZX2A9xnzLo5TLZKEagppVeUyrhMQMY6S8nBUDxAwuqdr1PaGZmdvmwM2L6fwqFZzppPtaCk5RqYwftr7Qs21aeQlWrgFNQRmeEa8pvTNbnczjT5Kys9pAZtltlihwy6Nyb1wPA32hW9qMzk72nUcGb2qG1WsMdowDg2nmEF3qiPW3rJD6NxbWeFxxzvn5hHewZfsxGqNsjrHVuCvQaiBrdhNHj5RHmyUTa7HyT8Xtgdnpr6cVVSsa4bBLi49xCFyFwXaQi87LBIzb0XBNg2zLMQp1VknG7dNCjTh8GFnI4SXWkQdc1NHMK54u/llQ+dMWWUZ7TAhtF/Bq89a7Mh1dlitFjhTNMM5ree2HfVp5+eEWh1cRkr86lFYJ3Y9Au8jqx0gwxL2UYTnxP18KtYwuJ4Kb+3Pa4/ZKb/ux4j1E0MlkToQnD3vZEfJDONQqeXwxm1XbDkJjd86JlHWs+QtfJImVGAFqEPaCt1d5SLgXLxibcLpzz0YK5wr0kSBQGdKu9Vvp+P5yti2T7P4wOGxsp0bDBvOHpr0xXStlAT1r9yMKkWUEaeYq5vsBiPHigjKaN41s2B79+nRDeoQO1Ol+R5FdOrl7qSzsAzynYAjt33I/ENExD1z58kTcogPfcVQwTzqBBrKVbTlj17bQig6Xy7ZDXP1yUXviwfyf1nqxQS8jEIUnGsnZLtILJpYGnFRRKumDuPaGR0o1daoKeVB7JRLqILXgTANNA7P7wxKlrxtGPaNRd0E31v+kfeySVpm1WegZE/dUnvXT7xNHcSZ1szQvROdTW1TnbjI2oEpwxZBYMGV6Y68ZQdq7hC0ko+HrKkxSGvLS5xjECqxmOztU86sAA25qsCfL0SMHHwr2z6OUQaXqsCA5hvGIL0KkdEoxFjzypLYTHfWeBoqlpBE7ysrp3kpDezarodolz/8EEKjObpjM2kJlzmDMrsmuh7wmu9giq+uNLMlRK7JOShj4dwdAMsTt2FRwu1jGimRZ/wL1injeMvuOBWm1MBtsVsCVYAw+G0fBeisVXRP3mdT0gBBxZgPMYoyEsEDT5pcCIcmxB/HG+uz92uz3gd3SxVbsMdUdicmARo6KucHD5GqKl/qoJOc8zShC5CqTSXaRamfWILvkGZ/V2odElKsvrAZqhbxsbX0/EQ/lvbWLBSIE3SEyel6hDAkdq/2mVdzDeVBdzLyxM1+SdfnyT4vRZbsKn4fE2Kxa7eHCy7kNhXVE+b0Nr8n/aTlidjppGNrXgJ3wQLTxaWjrYFpvMRQ3wAEVl+ULXcYp8gU01bhr/fsREGcvvAyHSXD0o72jUCJQros9j4n9Bm2ejDkKt7jXrA3AdKopdTS5BR6sZqdqWqGbDoYSmrdV0mPcBqZPMa07ElmL3XxnkjSDifZ6oJLSoxPMRFi8CUn53tn80FzEUQm2PHJNJQjgceWE+2LO3bHumCRmEF33GSp1gsapuspzODHHZ27ma4VMdrjkLEN+CDVabZwoDgYO0aXbhrJZ6suqmOpTNeHc5Mirw6IhZYPIRSttBZFIJnUvmpuKuX40APCbfWK33gznWHAPYTRhdYhunlpMgx7wqtVDzsiYUsjkIifytVCkD0duJ5H8ip08eKO7ghkwlNhDZuQPCWnpZTRuaEOjtG3DzcKzHhaiDpzG2oRs+ZWgnYCr9Y41uvmWCdCcMq3tcYUMn2bRYJVLzW1vQLvLle6Tc/XiyeGwmBJOIWItxU+WFIZlYW9H51HWpC+NAkcs5wnsuZ3cm0lRNT16jw6q38SBHQm58RBiWi5J+05zx7WHQ0ufFRRLowr8ZmvuBjic8Bpal/Bhsdn6p0wO3avww5XR6LUwp2puBDSTSi8hYn7Nr7NvBr6hhuKgmmdyTNCUTSf3ZxoGXFbICJxWrmYTFQ8Q5fSxM9DCwmdtrWZGwXI5X6HHGW+p+p5X2lVkJzBfFxUC9Qe7ze4UmwZ411z4tqCqCS82BvpEEd2g2JGuqVj/AG353IVHnykj2w8B1Tt70jKEYUzGnVHhJCs6jRJdXBNXZtrOc6MIWM/23tvkX1fkBDqPnFphNWMWzbYSncMB/kyu99FJkbmOH6WJKMXH1sjEKxoCS6SgWN5SU5pEN3wZsTWqqzHXhKzEz9SrKsFhVpF0DE/FBdouXnzlgh2up6pZOZdXTmZcedBF91RAV1Rc77PuvG8rqJ3OrkUsHgluT0lHMUoasAGU01CeF2R82GOto/yOjbKcbjec26qh2jNEBw5OPtpaLV5BI3uBa4GYN1Uc5wfPD+IPEwWhwiWWAF9ePIsXApNjsxq15peZmMNO+zLq64vW0uSXAphc8kapC3Vn4qtWXE2JhVDHMvywXmwWY0UYsjtZYp0jJ1SL8xjjZ3i7BGHo8GxGn6PQXFLlbHUPJWTXczk8mFYIpnqfQRVbrLTJAFDs+xetM58B/EXN7jLI4zR6k7Dy1Thwhy8vLssvoAe6HB5a6txu+UfYMb27MD0IuRBJBMqxs01OZK5dz7vVewBYVnddNQ4M+MaZhF5YEY19mfIVzKv3Np2G1m8fGXdPRdhEZWj7LAlPJHIsqXzMbiUt708Fb3/4H0imCObyHouSvwmyizWJSFeZXjicYMQl0kpIR2CA1FBoZXXWSN728ajQ+cInULbPkQL3jFnhpbNIWKa6QjPvK4ylrw7JVpLjVxqD63rjqntD7c+O/qAwbb2fPJ01WASK1Al0KbrQX+EnS9uUU2iWhN+bB3PUH2vIuwJztXDA8llcntRKDW1m5JPyTrLYwIJJbjizOV2abasr8r8OdBlU+oPY3WvFRmaXAyzoz1537JGHCh0a05kSat4qm2bXR8xCrrdWjq6JS/6lj9ZrBUSC9KadQgxO0GBPcY1e5qm//73lw8vz7Od90O1f+sI8nli8X/t4OTtjOPrGfzryVboBp9ebX369+D8/uGl81MA5u1MqC/G+Osxyp9OhH79pu7Xd3W//ulE6O0c68vrLwSW4etx4+DGzx/Rvbwd7YbPeDVf3Cr44oKvr79N+RKCK7+o++fi1x9/ABG3WPu0fx41fXPjB3sA9fsZLQC7fx7SvvzjvwDjurvtbykAAA== -->
