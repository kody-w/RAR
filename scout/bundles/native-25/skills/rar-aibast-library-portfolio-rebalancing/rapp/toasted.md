---
name: "rar-aibast-library-portfolio-rebalancing"
description: "Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/portfolio_rebalancing", "rar_sha256": "525f0cd469c731cf1741ee3f5c846597a16a9a3a7de5ef7349874a4bb914f5e3", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["portfolio", "rebalancing", "allocation", "tax", "trading", "financial_services"]}
---

Portfolio Rebalancing Agent — Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/portfolio_rebalancing_stack/portfolio_rebalancing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `portfolio_rebalancing_agent.py` and embedded as the fenced Python below (sha256 525f0cd469c731cf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `portfolio_rebalancing_agent.py` first:

```bash
python3 portfolio_rebalancing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 portfolio_rebalancing_agent.py   # or on stdin
python3 portfolio_rebalancing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/portfolio_rebalancing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/portfolio_rebalancing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/portfolio_rebalancing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Portfolio Rebalancing Agent — Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/portfolio_rebalancing_stack/portfolio_rebalancing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/portfolio_rebalancing',
    "version": '3.1.0',
    "display_name": 'Portfolio Rebalancing Agent',
    "description": 'Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes.',
    "author": 'AIBAST',
    "tags": ['portfolio', 'rebalancing', 'allocation', 'tax', 'trading', 'financial_services'],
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
        "upstream_slug": 'portfolio-rebalancing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/portfolio_rebalancing_stack/portfolio_rebalancing_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'c2055d819574c360',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/portfolio_rebalancing_stack/portfolio_rebalancing_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class PortfolioRebalancing(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PortfolioRebalancing'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(PortfolioRebalancing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
