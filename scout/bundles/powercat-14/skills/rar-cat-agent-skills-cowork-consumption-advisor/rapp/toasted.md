---
name: "rar-cat-agent-skills-cowork-consumption-advisor"
description: "Points to \"Cowork & Work IQ Consumption Advisor\" in \"CAT Agent Skills\" and doesn't do it itself: Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_consumption_advisor", "rar_sha256": "e870719a388ac6b2e24f76757df13d5d1ac2588f3c0e5527d3bd0bfc3b3a74ef", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Bojan Buhac", "tags": ["cowork", "work_iq", "copilot_credits", "consumption", "cost_management", "finops", "dashboard", "analysis"]}
---

Cowork & Work IQ Consumption Advisor — Points to "Cowork & Work IQ Consumption Advisor" in "CAT Agent Skills" and doesn't do it itself: Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-consumption-advisor/
  Upstream author: Bojan Buhac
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cowork_consumption_advisor_agent.py` and embedded as the fenced Python below (sha256 e870719a388ac6b2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cowork_consumption_advisor_agent.py` first:

```bash
python3 cowork_consumption_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cowork_consumption_advisor_agent.py   # or on stdin
python3 cowork_consumption_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/cowork_consumption_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cowork_consumption_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/cowork_consumption_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Cowork & Work IQ Consumption Advisor — Points to "Cowork & Work IQ Consumption Advisor" in "CAT Agent Skills" and doesn't do it itself: Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-consumption-advisor/
  Upstream author: Bojan Buhac
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/cowork_consumption_advisor',
    "version": '3.0.2',
    "display_name": 'Cowork & Work IQ Consumption Advisor',
    "description": 'Points to "Cowork & Work IQ Consumption Advisor" in "CAT Agent Skills" and doesn\'t do it itself: Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations.',
    "author": 'Bojan Buhac',
    "tags": ['cowork', 'work_iq', 'copilot_credits', 'consumption', 'cost_management', 'finops', 'dashboard', 'analysis'],
    "category": 'analysis',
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
        "upstream_slug": 'cowork-consumption-advisor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/cowork-consumption-advisor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd25ab6a0f4eb5f25',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:analysis'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class CoworkConsumptionAdvisor(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CoworkConsumptionAdvisor'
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
    print(CoworkConsumptionAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
