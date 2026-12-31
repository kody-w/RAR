---
name: "rar-aibast-library-stalled-deal-detection"
description: "Points to \"Stalled Deal Detection\" in \"AIBAST Agents Library\" and doesn't do it itself: Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/stalled_deal_detection", "rar_sha256": "06fc026f5722d09c1d0b6a85e767343bce1a02f6b1ac2caaec57a99957b4f1a6", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "stalled_deals", "deal_progression", "pipeline"]}
---

Stalled Deal Detection — Points to "Stalled Deal Detection" in "AIBAST Agents Library" and doesn't do it itself: Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stalled_deal_detection_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `stalled_deal_detection_agent.py` and embedded as the fenced Python below (sha256 06fc026f5722d09c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `stalled_deal_detection_agent.py` first:

```bash
python3 stalled_deal_detection_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 stalled_deal_detection_agent.py   # or on stdin
python3 stalled_deal_detection_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/stalled_deal_detection_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/stalled_deal_detection_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/stalled_deal_detection/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Stalled Deal Detection — Points to "Stalled Deal Detection" in "AIBAST Agents Library" and doesn't do it itself: Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stalled_deal_detection_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/stalled_deal_detection',
    "version": '3.0.1',
    "display_name": 'Stalled Deal Detection',
    "description": 'Points to "Stalled Deal Detection" in "AIBAST Agents Library" and doesn\'t do it itself: Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'stalled_deals', 'deal_progression', 'pipeline'],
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
        "upstream_slug": 'stalled-deal-detection',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stalled_deal_detection_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'bbd7a1fce98243ab',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stalled_deal_detection_agent.py'},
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


class StalledDealDetection(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StalledDealDetection'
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
    print(StalledDealDetection().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
