---
name: "rar-cat-agent-skills-time-expense-narrative-compliance"
description: "Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/time_expense_narrative_compliance", "rar_sha256": "2fcfdd99d6c67c1207ab2bb5cc2679a20d6c617de57d1df463ebd2f18a1f920e", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.13", "author": "Microsoft", "tags": ["professional_services", "time_entry", "billing", "pre_bill", "billing_guidelines", "wip"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/time_expense_narrative_compliance`. The original RAPP
agent is preserved byte-for-byte in `time_expense_narrative_compliance_agent.py` and in the RCI capsule.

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

Time & Expense Narrative Check — Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#time-expense-narrative-compliance
  Upstream author: Microsoft
  Upstream version: 1.0.13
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `time_expense_narrative_compliance_agent.py` and embedded as the fenced Python below (sha256 2fcfdd99d6c67c12…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `time_expense_narrative_compliance_agent.py` first:

```bash
python3 time_expense_narrative_compliance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 time_expense_narrative_compliance_agent.py   # or on stdin
python3 time_expense_narrative_compliance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/time_expense_narrative_compliance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/time_expense_narrative_compliance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/time_expense_narrative_compliance/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Time & Expense Narrative Check — Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#time-expense-narrative-compliance
  Upstream author: Microsoft
  Upstream version: 1.0.13
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/time_expense_narrative_compliance',
    "version": '3.0.13',
    "display_name": 'Time & Expense Narrative Check',
    "description": 'Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.',
    "author": 'Microsoft',
    "tags": ['professional_services', 'time_entry', 'billing', 'pre_bill', 'billing_guidelines', 'wip'],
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
        "upstream_slug": 'time-expense-narrative-compliance',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#time-expense-narrative-compliance',
        "upstream_version": '1.0.13',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '25b9699d3f17b1cf',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class TimeExpenseNarrativeCompliance(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'TimeExpenseNarrativeCompliance'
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
    print(TimeExpenseNarrativeCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
