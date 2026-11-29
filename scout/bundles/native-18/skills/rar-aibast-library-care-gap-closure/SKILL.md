---
name: "rar-aibast-library-care-gap-closure"
description: "Prioritizes synthetic Medicare Advantage care gaps before the HEDIS deadline: panel status, top gaps by revenue and reachability, diabetes risk tiers and barriers, a barrier-specific outreach strategy, campaign projection, and monitoring alerts, plus source-evidence views (gap_analysis, cohort_review, outreach_draft, quality_dashboard). Human clinical and quality review is required; it never dete\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/care_gap_closure", "rar_sha256": "d42368077529d810412b4d87844a0f057456266e74dc79ebd4819ee03cff591f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["care_gaps", "quality_measures", "outreach_draft", "healthcare", "human_review"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/care_gap_closure`. The original RAPP
agent is preserved byte-for-byte in `care_gap_closure_agent.py` and in the RCI capsule.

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
