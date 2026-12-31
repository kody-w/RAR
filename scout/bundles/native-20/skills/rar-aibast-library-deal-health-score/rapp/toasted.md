---
name: "rar-aibast-library-deal-health-score"
description: "Points to \"Deal Health Score\" in \"AIBAST Agents Library\" and doesn't do it itself: Calculates deal health scores, trend analysis, benchmark comparison, and health alerts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_health_score", "rar_sha256": "008fe8c44b74b336e202967fcb2564fe6d850097294af9efbb205824c58b5fdf", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "deal_health", "scoring", "pipeline"]}
---

Deal Health Score — Points to "Deal Health Score" in "AIBAST Agents Library" and doesn't do it itself: Calculates deal health scores, trend analysis, benchmark comparison, and health alerts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_health_score_agent.py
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_health_score_agent.py` and embedded as the fenced Python below (sha256 008fe8c44b74b336…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_health_score_agent.py` first:

```bash
python3 deal_health_score_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_health_score_agent.py   # or on stdin
python3 deal_health_score_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_health_score_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_health_score_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_health_score/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Health Score — Points to "Deal Health Score" in "AIBAST Agents Library" and doesn't do it itself: Calculates deal health scores, trend analysis, benchmark comparison, and health alerts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_health_score_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_health_score',
    "version": '3.0.1',
    "display_name": 'Deal Health Score',
    "description": 'Points to "Deal Health Score" in "AIBAST Agents Library" and doesn\'t do it itself: Calculates deal health scores, trend analysis, benchmark comparison, and health alerts.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'deal_health', 'scoring', 'pipeline'],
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
        "upstream_slug": 'deal-health-score',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_health_score_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '1221992be67da0bf',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_health_score_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealHealthScore(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealHealthScore'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(DealHealthScore().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
