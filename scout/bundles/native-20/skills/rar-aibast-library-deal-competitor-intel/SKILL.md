---
name: "rar-aibast-library-deal-competitor-intel"
description: "Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_competitor_intel", "rar_sha256": "7f05c2326d3ef6dc63e504c868d949ad8d41266014c7b4a52945fd8329590904", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "competitive_intelligence", "deal_progression", "strategy"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/deal_competitor_intel`. The original RAPP
agent is preserved byte-for-byte in `deal_competitor_intel_agent.py` and in the RCI capsule.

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
