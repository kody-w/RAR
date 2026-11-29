---
name: "rar-aibast-library-campaign-delivery-optimizer"
description: "Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign's delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/campaign_delivery_optimizer", "rar_sha256": "ab8b364d4c3f667699b10559d4ac18f666987ede8946991b8ddf2ffb980146ab", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["media", "advertising", "ad_sales", "ad_operations", "campaign_delivery"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/campaign_delivery_optimizer`. The original RAPP
agent is preserved byte-for-byte in `campaign_delivery_optimizer_agent.py` and in the RCI capsule.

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
