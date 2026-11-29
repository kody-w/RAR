---
name: "rar-aibast-library-portfolio-rebalancing"
description: "Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/portfolio_rebalancing", "rar_sha256": "525f0cd469c731cf1741ee3f5c846597a16a9a3a7de5ef7349874a4bb914f5e3", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["portfolio", "rebalancing", "allocation", "tax", "trading", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/portfolio_rebalancing`. The original RAPP
agent is preserved byte-for-byte in `portfolio_rebalancing_agent.py` and in the RCI capsule.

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
