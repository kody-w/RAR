---
name: "rar-cat-agent-skills-travel-cost-estimator"
description: "Price a business trip from live fares in your corporate booking tool, benchmark the non-bookable lines against your own approved expense reports, and produce an estimate a manager can approve \u2014 with a hard guardrail that never enters the booking funnel."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/travel_cost_estimator", "rar_sha256": "fe9a7d9a1de7f28f54cd7eb29460cee7669b548e5b2197a3b60aa92abbc30c6d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Al Macey", "tags": ["travel", "expenses", "browser_automation", "playwright", "finance", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/travel_cost_estimator`. The original RAPP
agent is preserved byte-for-byte in `travel_cost_estimator_agent.py` and in the RCI capsule.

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
