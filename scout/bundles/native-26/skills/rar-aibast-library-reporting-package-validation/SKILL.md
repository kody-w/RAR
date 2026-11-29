---
name: "rar-aibast-library-reporting-package-validation"
description: "Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/reporting_package_validation", "rar_sha256": "a44deb6554e1a47d2e16cfd68bce5469435b60873a1fb7e857c477f1272f9b28", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["finance", "fp_and_a", "month_end_close", "variance_analysis", "reporting_validation"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/reporting_package_validation`. The original RAPP
agent is preserved byte-for-byte in `reporting_package_validation_agent.py` and in the RCI capsule.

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

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WbOj1pbmX1GferBdykwEElPeuBEFQgKEBIhBgJyONPM8gwC5/N97IylP2l2+t25F9EM/tBzhFLBY+1vTt9Y+W7+92X0Xlc3b5zeKpylVe/vw5vmt28RVF5cFuH2xs9izO39hL/Ky6KKPfuEtGr8qmy4uwkVlu6kd+gvHD8oGCBVTWYCrPs68dtFF/sIffbfv4pv/EP28COLMX8RFZ6f+Yoi7aNGWfeP6iywufKDow/zMD5u4mxZu5LvprMXuFq1f2c0MI4/bdl4YYLIXQVPmANgTju8t7n5Tflh48S1uAfrFzW5iuwDK7dCOi7YDuLzQ757r+mOV2YU9mwmWaPw2KgFm8HYDwDYLp4mBLFDtloUbZ/FD8AMwcFEOhd98bMp+XtEfXf/hqkXd+70/C3gAkdfYQfcH29s+z+1m+rTQohmNX3SLuAXKbe9jWWTT3xZxtyj8ed2qbLsWaEiAWwo7+7Dwvfhxo+0dYPuXHlkhGIiSP9p5lfnt2+eff/nwFoPvb59/e3MzuwW33pRvAZKf8XlFcQ7phzdgdghkqglEfr6u/AYELwe3PD9YvK5+bP0s+LD4939PB7sJ258+fykWr8+Xt/k/pS8eAe5Ku5094dqV7QBHdcBKKhvsabavA0Y8wHcNAPPp+eZ3TWW1+Pv87MfnIp9AcH788lYCCA+sX95+WpQNWK/p5++fZi3Vjz99ysrBb3786bse4JvEd7tZGUD96evr+qUWCH4XjYPFV1XebV9rgfjGlQ+U/8G++fOE/lL3csnXp/CPZfVh8deaZ3v+DvA+S8gBev9aLfABePPtU1LGxY+vNZry5hdztv740z9S+yiILG67f0nvz0/FEUgy4K2XS3768AjfL4vly7Z3nf942blO/ieWAPFvy7076h/pfkT2/1A9U0H7Hsu/VPdXLyz/vvj5H9r2z174sAi+vDF+Nte97WT+58VvjxT5+Qfv+80ffvkdqP5v1agPNps1fM3tIg78tvv69ecfniT3wy8//9BXIIt9O//aN9lf6fwrvz7W+ZMHX1I//vldsL5epAUgqMV7DS1+K6v/1fz+afGggO/328+LP1bi/FkuZiO+Lfp0wR+qsQVY/+DHn95+B7wDWLXp3cdjwB//9m+LU+w2ZVsC9lNdQJELEOAuzv0ZvBYBzoufbaGZya6NgWNfciD/5wjPiMtg8et/2LEDeOVjFjsNIE7oveN8fXWcr7d3Svv1SatlE4cxoMyFQsnyl+KdZSvA7X5zAxTlTJ3/EVTyx/kLaDSLX/+Z2q8PDZ+q6dcHqcdPulO2/Ex1bZ/5n2ajjMgvXia4oDk8KR+0s9IFSOZmB1oKAFBmoAt0swPaNM4y0KMAmXRlMz10Ayd9npX9+uuvwOroS/Hk5vXi2YlbCAi8w1l8/AhMCrI4jLovhe9G5eKH337/YfGfi3/21kP5vIYMOsQrBADhQZXEBSipPgdiIDognoAvHiH47feXY4Ea0PEWIGBxEPvPl0FKpr73zcsqR31EUOzbFAC60Ws8iLtPCz5YvON9teq5JUSg0S08vwLzhF+406PNfynePVmUoOmDOLTB9GHRt/5j1V9BMjwg5qC27e7XxWkrgwZUZuB/M8yHEHi5LGLg/vcceN4HSpof2gX9TcWnhfjsuGCwqKLGfq0R2M+4gMbz7XWg3AbtefhSzH3Wn131yJCne4AQ8Iz7CunHx4DjlqDfF177be2HjD23Se3RLpsvRfvKdrt5ThkAyrQIe5B8oAf87ZVSYCjpM+/hP4B01vSKgveKyiMH37v94tXuF9/7/YJ6GDHPDfBm8f+nuf8Hp7k5hBTLKjuW0nbMYidqivXUDdB2s/bnkD57EcTlSSPfx61vlPqts3wpXqT5t6fkM0ZPmSdb9w2wVaGUh37gSwB01vso1rn4mmYuc/tL8a2FAUcsHnwNPAOYDVT+XHDfFpyffkMaAfqar7+PMw+nN97sSlCQi6p3MlAsge97DkihR7AA4bzys5jzDZDPEMVu9CerFkA7KBCgfwFAzE4EkXtkv1gCM0EOPdLnXfwREIDC612ANvIb/9PCmHMP1E0LEhzMkLMM8MIPD1WL3Ac+BhDfPdxGdvUEUzbpN4Bzet5if/ij/1+Pvtf4A8kMHui059T+UgxzmXj++IzrO8pXpIDSfM7px0t/DvbL0sUfO+3fvhQPhO+pB8gum4eUP7hmAUgmbx8JPHN1C/g291/p47/K9NNzpFC/1ewTy+fFcyv4ZI52cXzd/zH/1tofU4D+58B8XkRdV7WfISgE9dg7nwAFQu9vQK92/kDcvnd1JysdaLYcej6A/uOv5YJ4TqXYzr7OnTx2/fZr24Hsaf/pXPCUgf6lHv8ni54R+OaHPz16VcHnBfxp9Wk1PzoCOHOavz6fFydee5Ly94QACsscLDjHaQJjyHuH/iYCcISNH87CT0jt3OgHMFs8aASE7EvxnjSvggIdsAjn8aIt/1Doj1EFRO1FxN86KXhUdGBtb6bD0P80bwNn4K3/9rnos+zDW2Hn/n+3c5xZG+Q08MG82QTVBWbDLvYfV8Ai8CC25+9//hOC9PhiZ8/cB0EpPLt5MMirll6E/mHeGBSAfebt3dwonr0TbErtPutmyN1UzRifu8l5/nwfTv/rqo9iB2t45ee55j8s5gbxYfG+JwC94bVLmzX7RQ82wD/P+5HZTiAK/nmXff+riOO//fIXMF7bk38AIp75Zmaop7m+951MHiGr7A5wpq4cAaTSfUxi8/TRTo8p5b+aDRZs/LoH44Y3Q/7ug+/Qyiee3x+mdM/d/W9v3+joFbzXvA3EQZF9bOeBAwJpDRYE1880BM/+J5P461XAnGAaBO/am43nOxiKbnzY3uAe4sOYG3gY4bg+usHIzRp1sBWBr204cHCfQHF3g+MBjOBIQDoIAfQ98/jrPFDFMxzctld4EKw3LkoSNor5ayJY2QQWIITvELiLYQFmky78/dUUEO/LxqdNswPfNwWzL16m/vbmYBsgyW1annp+ttASdqD1MVGK47JYEWMYEKGv+3SPb7AlcRQPnd17GnppDOTSMaiptkHMWGwk0RY/MBJ12F2VKSTHO0pxBCq78H3F7CiaVo1bIRRW1sTIjaZGzL81HAwT65ZeHjgIQigI44mldD/BXIntywtsX+LGhi1MPx+g7drbFnm2yvm8zdQDsjZYg/CLIcObA73DULsrEETwqmC0MEonl0YwpFrkxQZssNWusSB204luXcV9PO1UdbokpRUf0r42SSXLYSce4lxHSww5dBktIPox987e/agfh1Gv/U1Ls8neR0V+a6uTrrRXWYPHQPW0tscvy4NTuM61uSIHZ4L8RJdVK1vpS2PAUNds7rR912CSWBYCdkn4Co6PUkZfqktKaT7WnnBXgxT7chhFTgDSCTqtdiYbjGQfIjfxuO+ziZWqFrCQx1WH/WmXGzlUB+emvUBxbYBMSDCJVqCpLBOpJ3bIECftyaHWe8evBQvXszgzhJvHWoHhn61jG2vL82ktJQAR3hfVFT4weywOs5Vt455ayoy012rC6K2pb41o5MeTN60OBWYJwTaQOunU7ILVmrna5gk+1HyC3ywzOE7FZMpYsPHR1e1iqmzcqfcd8O1xuVRu+qW2Sioecc6PlvwVOutaLvTwep2eQ7PFlrcivFXxvZZLimpJujIjh9YoJWIpS27I2Ne30FVvzkkZHiyZINV6ONqYDZ+ijT5c1Tp2jpJiG/e9yldOZ2o1d11K0AomSp/NrpHCVPKFZq3yXjMkPoRpcJWJCuaqPLytA4g58WFOD2aWnpmcOsYJZO4jjdtzXDyO0PKSwfpwzMQschoeNdmysZeEaJkqbgrJlg/5enSypKL5PZPWTHvJzvqe2iIebKZ1M7C6exSGmO/4WFeLbcnz7VDBV1MdlfO2wg51yvNYO9V6JGqObXSlJaX5eOpSNk4yOORvUKkPyM5hl6vrVXLB3jWL8900dZK4DC/mwLH+hYSzyZ08183So0LhXhLbZzFLLqGdOPqZMy5VRcvidsgqxbQdoRDTtjogF85XpqxgSUyv9yrCl5d9iwpVWYiIMVHIndEyVLquqtyaVOLCGoeuM6e9looS4vD3vqq5gWuxM8DSGMGJNVT0Ts7+8u/UBuqFI4Gebkm3DIItKt2KCoJ6UjrS5049Uq1uJFbIbQ8U4fFoIRzOo+oOS9U4Ne6+64hTsBNIO3Jho+T314uq07W3Y5rDxqB3dZolVMKEe3qXJaJAB0zFYH54saJQ391bDqHJ8dyd+fxC3pS13siis/WClhS9WlTJSLwihJIOA9tnRLdTECG7HMcddtxqukSUwv4ktPm0V+s+AW2NoKqjmOVqglH1xInDhQmvwVULg6G0kirDT3LLLF0lo++4PgmndaA3IX2fxlhqs94+I5KMKPR5f7PECNej5tLkWieeClmss91qnUeA9c+oaQXy/nwZ8P05LNT9SY9C2YnTxCrMAtpHDQqvmFBpBXON5fhlhOSUozUX2658pKGMzqDH9Cyj+2PPXQoG3pUtvnPrNMQrMcSQKQyOYKNyYId83BmXfIUprM8Qd40DWbtrah8iSG/PKpN9R+zS2mD7G1Lj1tm5cZ6oHuxgTcGShAmbE3zbLjWHyTN9HTQOEnhqJof2IW31Y9Z7gtZS7UDV8n5z9nX4jk1ocj6hG9gzbBEfdxrB3Nalcmu3nkdu93zXQOIoBkWzCShOXFtnOkLOVzw1l4jVpBcx4bERZpvDhYmmOmyMflq1+hkUdyBQ54sr2hEDUkZScxSrznQs5rf0BOVXWVoq+3Si80OzbxyNghMuWiu6q2WXqN1Heu6MViwGcZAyNT1erdthv9tWYHjUKq1gDKuX+2q9TVzORPlcwbErvu4wmQvSwKgxnEXOUtKV1ZH0TmxdwJqUZXgNof5gwuWhHu/ZrqwIdC/UfYbzwqZvspVkrpFys3PFy62k4+0qhdqxNV3pFKvJ8dhNHWNd96cuuzp9Ex5vK8e6B6t8Z45jdk07xyenY10gEI7ptDgdz/HNYFJUwPygvmVckI0NEoXlupJ8gkmmM67EhwSteHgjy8IeyVUq9XplkCBRkMd95pHpcbzAhLbH9+wyukKKFUbJCu7F076tcQzVOGgvUVvNB4wz8cfEuJsufqJYaRw8Vx23HciJlEgjLddpwjlskSU1FcbpOjW3k4dgdXhOzPV4200S5hs4dPbYm7UljwzkXS7qzTdSFIcx8VL6lwuP9Y1i0zKGrUTtkpvbSF8LwngwFcJXos02kU26lslIATl0va9LGS6ZMBtWPJrqh4t2POIpL2J4xmjL/oKHvcRSA7fSHUUURqOE7JK3VE8ym/XV0NEo3TZbRE3P9yDcM5aOg4GqKEbY9Q9Hw+fslTo0ZlJIysHQ1d0mSpdTXWXqlmfnP11mJ5zWcsQDkaI2ARvVyG5DJtK+JqGdthduTQGDzAmgJbeGWm25cbfOvtquONDDyM0lODp2ekxbuFA30Fq/yfB5OCOxKGRs2OVwy8F6f+BLqOfNTXm/nkW9Tj3vfIZdGrTqQp0EfZvn+uEWQRpLbVeIfbhdiYQu4LZ2rWJyKWOzYs+ZPBAq5S1z1jUqlVWvSt7ekslFHFx0DxiV7lf6FVuNJ9fiUHKvuIoQKYN71gJvCdCndtJSTOspxxoM5P3qmtWqZhb2ZWeaASNxXl42pe7d7PIUIoeYtHwK6XD3DMdjdpIdISJkamCpTXwljMoc6BVkD1tyRd+mdB0x2ZiEdI2f4xhSnPgsMG4atHdB1DYDXRnK4X5TcRq5wvnpWh8U61gY9bmt9pfpXPaUpUhYEQY46agBfk4r+hK6smZC7QrTL/gNqRh64C/HVN3nG1/x6LtYdVsyrKslyruIrjnVMG0QWTZ3bSA43I736srbhZLdmXdDWBfdTrBOoco7g8KjAa4Y3KqtVYuLRZZns9E1nYlMDkCHjArT4W4WXM6hK7KPgWsRjI8y7kiX7NI+3/bRReg5Q4JiJj6WdLOOizjFEgqdTifaXrErfxuKWJ6PdzBcm6eOS04n5RZz+/u5kDrhInCVNKh0oB8w6T7SWFHcezWzDsFkJ+FWnTzRUvnNFq57db+toxzdlt4w0ufMW8ep5OeNDlFc2PaHHL/bakhcmJWc3uXtFqHjURdEI7bq8zZiRfzKmDyNSGiMVIoawCUNwxF/tY5MBylGRC3DSd5dQ6Euj7dsV9DVXk5EZotmlz5YHv3dYCqr0VvhGh+cqzIN4bTa0Q7Pdm2hZuoVUZgrvjPxabL9DSv0u2nbRMy+mHpGsMgrKOlkLJjuarPX80myVycRN5fNiTH6IUXI2G6dva0Y9cll9AN7sMx0g+gorV3hez/AnoyuMiuCcZ2YpisNVw4a10G4UiRrTZ7u5I72FWrfqJSD5kK80kZUjm531YhyNwxiPIy1CYvoy7QjM2giEBcV0vLq1Lvskt4BXd82DJjx09NBU08HuanW7UhsXNZIp+SkrNEJymFql439lj+pt7VyKHUXSTCe6Va7oe/G6Q72M9pV6G+lQOCyxsdFkYqYgkN43x+luyU7gIA3a6rcmE5XrcxltUWHce/v5GJIFKLudSlFiRjG9muXL9k6Dpzo7C9BDoEZnhYuMWWY9WqgNvecdFOKRweRySZou4pDYs3v9p154qpSiw7W+dL3tFKUlSyUKKWq24qVNK/ZlwFjLpnOt661KHGY5RxSbQev4FOyZ86VNFm7mucunn8GrdiO7i6eb80NE112N/eQmQ6caMp4kDdCWdI0erKpLvSRq8BT+ua0QgMhcaYNaNMww0CsVBwUorLrKNtELNatTAR3Yh0vQ/bW4LQtGIabV1RK50WSUBbtQ+sJbH2mbEVMg8WcS57VBM0f4nKo6165rdwUl4utTR8jt7hn+p6ZdsD6QK87SNX5dRBgKX497LPJ9y77zJnaw9SiZsxN6z5g3EiVCaT0eGvNWcnuqPmhL5Wib7DLCR33fOXWlobn5XB0Ri6KI9LTvY1FmBLVXMTMY22sYEzcag8tGCusC1IFHk8lUr1UjP3ucKFN06UYrGOxUFoOFYp2B2cTtdntUkjRxr2ww0bKggTfh2xZJQaM7Arcy4NhVQ286Vxv96aTu9C6FWfXIfFGPl2teODHTrzicGDXd5G7C4iwpq8csUe24bYtaNIbegXf+GIRLLmdU9fQZjOcTomB2srN3lxHB8T/NJajBnh5A5Fwet4jy/HIbCL9jJ8kQS/JbT81agNStVZLUrrjK+nky2A74MfemcXSK70hcs5UVdNgNnaErXV3xznJ7TgOsktD0Zo0YnPV3jiT3AoDddZ8+4o3JrmMFfwknrd07tcIAvO2SDWEkWzJoUE2hbjbJlWJQuc6P4UpCm2ODCo665jVCkBDtsxzhxMeIltXT5b3XZDAuczToPi63osvfKBWEt6XnDRGJt0czhwFZaNPbK4TI8ZpfuyYqZ62wSq9uz60CYbgig6Ezp+GBErMEm9awGuuhUquPFH0EhfYKmWhhIFTuwMsjxvdKPnL+60nBY52T2gj9b2RXDHSj8mOXaJGBBWAMLhlG3ib4VxQLXEdtOMZEFSIuhAtST3u3bGoSnm/q3zsvjMYl7lequna2UsyW4IeU5iNEHkb35JZ17sLZFG4xwbaiylH4QoPyedbvmmC2I103rUIrb1KpQLxMVqemGQjZ+Gu1pV0T93H2qhGEvgJ2sHE7bKDUCS0L+aBk9PzhgPVSYs3dnBzqjzczMOYJdGq4NYhLmSrerk9YXxqkkF5Q63W5NaEG9UcHlrNcVdrJ88eUU+zsePOPINpPEc3rgoIrDxJS3bb3wJNiGuJu1yTPQmxysiJVBB1Y92bBr7Bs+NpNNcprgyw3oIhV3Lu14wxeOhMjvk5jva+E8rJgSwGyKS8LiendRG1CHsmonsf5y1Br49NuMajuMEIpjhhRynEbiHuo/ApJYZrY3JedeIF2ltx0a3LexwLdStYZ1f0ijbeeKQ7xbKjsZhOGz+e9n4C36+boRmoUhKCNQapS4/zYoViMgsKvb6hlaNxJrhkUgS5z6Xb5W4Zx8ApPXykxK0PBRN1DgIQTHJdVIZMWi50hzBTvmAGp8UDDLgHVxtf3waGE0ddt8adUnbQHeLXFAIJ2D6fdARZU57tOAQnQycnbKgGR25YzE9+5RP7aD/m4maoyK2ltvXdDjwtvI14mdgVOQpJZeSgnMDWGkNbRevLiPf26bI805lIGYOAM/KpJJcXYN3pQtXx4XJyBJ/v9CNGIoIxwVv9mAd5Zq576x5nhHu88Sw9Hm5Eya3EUo/woGnlobcmd8/zm4EYImuDB+M1qg9pctevG+/EBQVpw5gUHriCDSEuBZwmtwWsOlwiX3GtYdYKbLFlIBxruNEkG0Ka2wZewvh1GRoDJ/uuavsCr+kH4oCQJMUlhhWMPWbyeCDcJjYkIhlLNmOuYYeuhvjmvDRpgwTkcr1CljRcY/mwLs6FFx3AfJwVI1TvrgZcSKaIcrZ2Y+sML45YtlbjLgzMaoOq8ZIKsTtcH/KJv3OB0jPh4JGluyJIS+APm6DZIfhRL/a3Y+ldYttka5bVQkhdD+baGUXX5Y8Ieb2xcYCWtJ1X6EQ1NAu5IrNeBRpKpBh2OB7VVrgvVY/Xg9E7HVUMTXPiFnuBgVU9OhV52bdHIdlzPcnYZy+TiwDapdvsBI2GMyxxb6UoiUwkzsUWowGz7lTW7CRQFSXruowdDtMkOPu9TYIVLwS7JvmdEAQVaDDFjfcvE3LYDsHynl/6Stp1l2vK3soumBIEQ7bW+tbV56EHhe549hnAMmStH+4c1wkcTGTbAD4y/ObuiAN/ys5ioBWrWnMSE62Ybp1fFGVc6sejTSJMetS745Js99lSK1gTPWZdGIri1rozSYlkgs+uRZKw1JVUjvR9Cq3s4ODbncoyZ+waguQ+FupYcmRKNCGdittuDESydZGNZIhWFXk0xTBrQT9wDcSdbO8q9jBKyaszlscS66dg824z2AhqoMHEpSmH9ZK7gxnbMT3NCZA7Ht02Qlhdoh2ROofDWkbvEJqUVUP2A91PfhIQW7qXQ3eAXClx8qVp1oHOiRfGXrMBGpDphumWuCPgSTI2Lgrn4rIVb1nr3jkX94bAxJOWDSK3ChKdsQmIk2kOvxsQYtMxycedt8ULyNfTMqlEZ1k5lG/toL1vmttgxBr6QFOi1gV0ddvBA6fItC6u9tG5Jns2NrvatvvYdDujTXYuYLClOewdRVbpSPfkIyjTaavc/cYVlpvzkaw1+L60HFV2nQI3b3Aqb+9IKhLLk0TKsVnlXEyUSRriiH+EC1YbjVO1ZFxZ5A6eImrHdtsX11ISoZuNomawJq5LRg09iaq1G5FTMhafl9WqDWhps1zqymZJnJQlt9cZ3cdHpNZKH6JXvAQ7tK21FEX9/e9vH97ms53Xodq/dAQ5n1j8Xzs4eZ5xfDuDf5xs+bb3+bHW538Nzi8f3ho3BmCeZ0Jt1offjlH+dCL08V3dx5e6j386EXqeY319/EJg7L4dN3Z2OP929e15tOvP/qq+2oX31QZfH79N+eqDKzcr2/nhtx9/ABE7m9q4nY+a3s34w3oA9euMFoBdz4e0b7//bwcnNArmLAAA -->
