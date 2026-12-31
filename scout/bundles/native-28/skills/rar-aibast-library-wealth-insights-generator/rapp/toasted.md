---
name: "rar-aibast-library-wealth-insights-generator"
description: "Points to \"Wealth Insights Generator Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/wealth_insights_generator", "rar_sha256": "9e0060403af2c4f0e5ecd40388182dc256274c947c526e143fb4828e2ea396da", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["wealth", "insights", "market", "performance", "analytics", "financial_services"]}
---

Wealth Insights Generator Agent — Points to "Wealth Insights Generator Agent" in "AIBAST Agents Library" and doesn't do it itself: Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/wealth_insights_generator_stack/wealth_insights_generator_agent.py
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
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wealth_insights_generator_agent.py` and embedded as the fenced Python below (sha256 9e0060403af2c4f0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wealth_insights_generator_agent.py` first:

```bash
python3 wealth_insights_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wealth_insights_generator_agent.py   # or on stdin
python3 wealth_insights_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/wealth_insights_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wealth_insights_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/wealth_insights_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Wealth Insights Generator Agent — Points to "Wealth Insights Generator Agent" in "AIBAST Agents Library" and doesn't do it itself: Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/wealth_insights_generator_stack/wealth_insights_generator_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/wealth_insights_generator',
    "version": '3.0.1',
    "display_name": 'Wealth Insights Generator Agent',
    "description": 'Points to "Wealth Insights Generator Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale.',
    "author": 'AIBAST',
    "tags": ['wealth', 'insights', 'market', 'performance', 'analytics', 'financial_services'],
    "category": 'analysis',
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
        "upstream_slug": 'wealth-insights-generator',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/wealth_insights_generator_stack/wealth_insights_generator_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '5ff09800cd437937',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/wealth_insights_generator_stack/wealth_insights_generator_agent.py'},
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:insights'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class WealthInsightsGenerator(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WealthInsightsGenerator'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(WealthInsightsGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
