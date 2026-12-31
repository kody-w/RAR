---
name: "rar-aibast-library-deal-tracking"
description: "Points to \"Deal Tracking\" in \"AIBAST Agents Library\" and doesn't do it itself: Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_tracking", "rar_sha256": "7b4053d83ac7ede85beb90bb88d5032c4c0eb1a260d621227ef3292c24214c9f", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "deal_tracking", "pipeline", "forecasting"]}
---

Deal Tracking — Points to "Deal Tracking" in "AIBAST Agents Library" and doesn't do it itself: Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_tracking_agent.py` and embedded as the fenced Python below (sha256 7b4053d83ac7ede8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_tracking_agent.py` first:

```bash
python3 deal_tracking_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_tracking_agent.py   # or on stdin
python3 deal_tracking_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_tracking_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_tracking_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_tracking/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Tracking — Points to "Deal Tracking" in "AIBAST Agents Library" and doesn't do it itself: Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_tracking',
    "version": '3.0.1',
    "display_name": 'Deal Tracking',
    "description": 'Points to "Deal Tracking" in "AIBAST Agents Library" and doesn\'t do it itself: Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'deal_tracking', 'pipeline', 'forecasting'],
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
        "upstream_slug": 'deal-tracking',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '48e3978f77966507',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealTracking(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealTracking'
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
    print(DealTracking().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
