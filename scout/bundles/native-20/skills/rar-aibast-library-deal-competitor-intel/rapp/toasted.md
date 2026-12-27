---
name: "rar-aibast-library-deal-competitor-intel"
description: "Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_competitor_intel", "rar_sha256": "7f05c2326d3ef6dc63e504c868d949ad8d41266014c7b4a52945fd8329590904", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "competitive_intelligence", "deal_progression", "strategy"]}
---

Deal Competitor Intelligence — Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/competitor_intelligence_agent.py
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_competitor_intel_agent.py` and embedded as the fenced Python below (sha256 7f05c2326d3ef6dc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_competitor_intel_agent.py` first:

```bash
python3 deal_competitor_intel_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_competitor_intel_agent.py   # or on stdin
python3 deal_competitor_intel_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_competitor_intel_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_competitor_intel_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_competitor_intel/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Competitor Intelligence — Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/competitor_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_competitor_intel',
    "version": '3.0.0',
    "display_name": 'Deal Competitor Intelligence',
    "description": 'Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'competitive_intelligence', 'deal_progression', 'strategy'],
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
        "upstream_slug": 'deal-competitor-intel',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/competitor_intelligence_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4a3e6e8e3a325504',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/competitor_intelligence_agent.py'},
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:strategy'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class DealCompetitorIntel(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealCompetitorIntel'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(DealCompetitorIntel().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
