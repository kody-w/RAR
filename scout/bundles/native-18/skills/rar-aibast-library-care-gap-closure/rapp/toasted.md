---
name: "rar-aibast-library-care-gap-closure"
description: "Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/care_gap_closure", "rar_sha256": "d42368077529d810412b4d87844a0f057456266e74dc79ebd4819ee03cff591f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["care_gaps", "quality_measures", "outreach_draft", "healthcare", "human_review"]}
---

Care Gap Closure Agent — Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/care_gap_closure_stack/care_gap_closure_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `care_gap_closure_agent.py` and embedded as the fenced Python below (sha256 d42368077529d810…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `care_gap_closure_agent.py` first:

```bash
python3 care_gap_closure_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 care_gap_closure_agent.py   # or on stdin
python3 care_gap_closure_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/care_gap_closure_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/care_gap_closure_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/care_gap_closure/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Care Gap Closure Agent — Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/care_gap_closure_stack/care_gap_closure_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/care_gap_closure',
    "version": '3.1.0',
    "display_name": 'Care Gap Closure Agent',
    "description": 'Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete…',
    "author": 'AIBAST',
    "tags": ['care_gaps', 'quality_measures', 'outreach_draft', 'healthcare', 'human_review'],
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
        "upstream_slug": 'care-gap-closure',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/care_gap_closure_stack/care_gap_closure_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '0c5f6400fb2f1307',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/healthcare_stacks/care_gap_closure_stack/care_gap_closure_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CareGapClosure(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CareGapClosure'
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
    print(CareGapClosure().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
