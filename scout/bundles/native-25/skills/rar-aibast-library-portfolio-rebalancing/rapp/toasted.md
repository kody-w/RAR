---
name: "rar-aibast-library-portfolio-rebalancing"
description: "Points to \"Portfolio Rebalancing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/portfolio_rebalancing", "rar_sha256": "c91f47693b9c5217f52b3af9446c3962393a80e747cbc7916fa4b6e6e2f308ce", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["portfolio", "rebalancing", "allocation", "tax", "trading", "financial_services"]}
---

Portfolio Rebalancing Agent — Points to "Portfolio Rebalancing Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `portfolio_rebalancing_agent.py` and embedded as the fenced Python below (sha256 c91f47693b9c5217…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `portfolio_rebalancing_agent.py` first:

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
Portfolio Rebalancing Agent — Points to "Portfolio Rebalancing Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Portfolio Rebalancing Agent',
    "description": 'Points to "Portfolio Rebalancing Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Provide intelligent, automated portfolio rebalancing that streamlines manual reviews and improves wealth management outcomes.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PortfolioRebalancing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
