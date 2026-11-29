---
name: "rar-aibast-library-stalled-deal-detection"
description: "Detects stalled deals, classifies root causes, generates intervention plans, and provides stall prevention."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/stalled_deal_detection", "rar_sha256": "af45e1e00705c3dc7da480d9dd22217bc05468c4137f6637c28afe866b56d92b", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "stalled_deals", "deal_progression", "pipeline"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/stalled_deal_detection`. The original RAPP
agent is preserved byte-for-byte in `stalled_deal_detection_agent.py` and in the RCI capsule.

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
