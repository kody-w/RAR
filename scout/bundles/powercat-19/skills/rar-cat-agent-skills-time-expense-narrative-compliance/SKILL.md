---
name: "rar-cat-agent-skills-time-expense-narrative-compliance"
description: "Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/time_expense_narrative_compliance", "rar_sha256": "23c97310ed9988dd0d0c08c0ae660531fc7b8a6282546755adbf7793ca875178", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.14", "author": "Microsoft", "tags": ["professional_services", "time_entry", "billing", "pre_bill", "billing_guidelines", "wip"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/time-expense-narrative-compliance/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `time_expense_narrative_compliance_agent.py` and embedded as the fenced Python below (sha256 23c97310ed9988dd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `time_expense_narrative_compliance_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/time-expense-narrative-compliance/
  Upstream author: Microsoft
  Upstream version: 1.0.13
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/time_expense_narrative_compliance',
    "version": '3.0.14',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/time-expense-narrative-compliance/',
        "upstream_version": '1.0.13',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'aa3f111f018ff181',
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
