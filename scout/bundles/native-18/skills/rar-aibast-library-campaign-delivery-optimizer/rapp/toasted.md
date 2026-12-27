---
name: "rar-aibast-library-campaign-delivery-optimizer"
description: "Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign's delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/campaign_delivery_optimizer", "rar_sha256": "ab8b364d4c3f667699b10559d4ac18f666987ede8946991b8ddf2ffb980146ab", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["media", "advertising", "ad_sales", "ad_operations", "campaign_delivery"]}
---

Campaign Delivery Optimizer Agent — Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign's delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/campaign_delivery_optimizer_stack/campaign_delivery_optimizer_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `campaign_delivery_optimizer_agent.py` and embedded as the fenced Python below (sha256 ab8b364d4c3f6676…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `campaign_delivery_optimizer_agent.py` first:

```bash
python3 campaign_delivery_optimizer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 campaign_delivery_optimizer_agent.py   # or on stdin
python3 campaign_delivery_optimizer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/campaign_delivery_optimizer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/campaign_delivery_optimizer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/campaign_delivery_optimizer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Campaign Delivery Optimizer Agent — Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign's delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/campaign_delivery_optimizer_stack/campaign_delivery_optimizer_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/campaign_delivery_optimizer',
    "version": '3.0.0',
    "display_name": 'Campaign Delivery Optimizer Agent',
    "description": "Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign's delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti…",
    "author": 'AIBAST',
    "tags": ['media', 'advertising', 'ad_sales', 'ad_operations', 'campaign_delivery'],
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
        "upstream_slug": 'campaign-delivery-optimizer',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/campaign_delivery_optimizer_stack/campaign_delivery_optimizer_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '3a73a0001dbc53ca',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/telecom_media_gaming_stacks/campaign_delivery_optimizer_stack/campaign_delivery_optimizer_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CampaignDeliveryOptimizer(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CampaignDeliveryOptimizer'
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
    print(CampaignDeliveryOptimizer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
