---
name: "rar-cat-agent-skills-travel-cost-estimator"
description: "Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve \u2014 with a hard guardrail that never enters the booking funnel."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/travel_cost_estimator", "rar_sha256": "fe9a7d9a1de7f28f54cd7eb29460cee7669b548e5b2197a3b60aa92abbc30c6d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Al Macey", "tags": ["travel", "expenses", "browser_automation", "playwright", "finance", "productivity"]}
---

Travel Cost Estimator — Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve — with a hard guardrail that never enters the booking funnel.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `travel_cost_estimator_agent.py` and embedded as the fenced Python below (sha256 fe9a7d9a1de7f28f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `travel_cost_estimator_agent.py` first:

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
Travel Cost Estimator — Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve — with a hard guardrail that never enters the booking funnel.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Travel Cost Estimator',
    "description": 'Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve — with a hard guardrail that never enters the booking funnel.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(TravelCostEstimator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
