---
name: "rar-cat-agent-skills-time-expense-narrative-compliance"
description: "Points to \"Time & Expense Narrative Check\" in \"CAT Agent Skills\" and doesn't do it itself: Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/time_expense_narrative_compliance", "rar_sha256": "4be01c0fe569aa9a6b086d05930ef292eca4e4883285409f2144b229db22f589", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.15", "author": "Microsoft", "tags": ["professional_services", "time_entry", "billing", "pre_bill", "billing_guidelines", "wip"]}
---

Time & Expense Narrative Check — Points to "Time & Expense Narrative Check" in "CAT Agent Skills" and doesn't do it itself: Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `time_expense_narrative_compliance_agent.py` and embedded as the fenced Python below (sha256 4be01c0fe569aa9a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `time_expense_narrative_compliance_agent.py` first:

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
Time & Expense Narrative Check — Points to "Time & Expense Narrative Check" in "CAT Agent Skills" and doesn't do it itself: Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.15',
    "display_name": 'Time & Expense Narrative Check',
    "description": 'Points to "Time & Expense Narrative Check" in "CAT Agent Skills" and doesn\'t do it itself: Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(TimeExpenseNarrativeCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
