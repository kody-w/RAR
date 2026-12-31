---
name: "rar-cat-agent-skills-travel-cost-estimator"
description: "Points to \"Travel Cost Estimator\" in \"CAT Agent Skills\" and doesn't do it itself: Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve \u2014 with a hard guardrail that never enters the booking funnel."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/travel_cost_estimator", "rar_sha256": "92f6605f0f758c49f029abe68caa3ed4410808635d2cbbbe6de37a6b97f19138", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Al Macey", "tags": ["travel", "expenses", "browser_automation", "playwright", "finance", "productivity"]}
---

Travel Cost Estimator — Points to "Travel Cost Estimator" in "CAT Agent Skills" and doesn't do it itself: Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve — with a hard guardrail that never enters the booking funnel.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/travel-cost-estimator/
  Upstream author: Al Macey
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `travel_cost_estimator_agent.py` and embedded as the fenced Python below (sha256 92f6605f0f758c49…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `travel_cost_estimator_agent.py` first:

```bash
python3 travel_cost_estimator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 travel_cost_estimator_agent.py   # or on stdin
python3 travel_cost_estimator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/travel_cost_estimator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/travel_cost_estimator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/travel_cost_estimator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Travel Cost Estimator — Points to "Travel Cost Estimator" in "CAT Agent Skills" and doesn't do it itself: Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve — with a hard guardrail that never enters the booking funnel.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/travel-cost-estimator/
  Upstream author: Al Macey
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/travel_cost_estimator',
    "version": '3.0.4',
    "display_name": 'Travel Cost Estimator',
    "description": 'Points to "Travel Cost Estimator" in "CAT Agent Skills" and doesn\'t do it itself: Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve — with a hard guardrail that never enters the booking funnel.',
    "author": 'Al Macey',
    "tags": ['travel', 'expenses', 'browser_automation', 'playwright', 'finance', 'productivity'],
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
        "upstream_slug": 'travel-cost-estimator',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/travel-cost-estimator/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '0e7207ebaa030429',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class TravelCostEstimator(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'TravelCostEstimator'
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
    print(TravelCostEstimator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
