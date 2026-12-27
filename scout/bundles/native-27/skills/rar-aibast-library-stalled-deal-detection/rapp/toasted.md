---
name: "rar-aibast-library-stalled-deal-detection"
description: "Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/stalled_deal_detection", "rar_sha256": "af45e1e00705c3dc7da480d9dd22217bc05468c4137f6637c28afe866b56d92b", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "stalled_deals", "deal_progression", "pipeline"]}
---

Stalled Deal Detection — Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `stalled_deal_detection_agent.py` and embedded as the fenced Python below (sha256 af45e1e00705c3dc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `stalled_deal_detection_agent.py` first:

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
Stalled Deal Detection — Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Stalled Deal Detection',
    "description": 'Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(StalledDealDetection().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
