---
name: "rar-aibast-library-care-gap-closure"
description: "Points to \"Care Gap Closure Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/care_gap_closure", "rar_sha256": "f9fe1fea3851427bdea8b230db33319cee75ba0d060bbee0f10d1b86458df1ab", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["care_gaps", "quality_measures", "outreach_draft", "healthcare", "human_review"]}
---

Care Gap Closure Agent — Points to "Care Gap Closure Agent" in "AIBAST Agents Library" and doesn't do it itself: Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `care_gap_closure_agent.py` and embedded as the fenced Python below (sha256 f9fe1fea3851427b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `care_gap_closure_agent.py` first:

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
Care Gap Closure Agent — Points to "Care Gap Closure Agent" in "AIBAST Agents Library" and doesn't do it itself: Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Care Gap Closure Agent',
    "description": 'Points to "Care Gap Closure Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CareGapClosure().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
