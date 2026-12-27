---
name: "rar-aibast-library-deal-progression"
description: "Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_progression", "rar_sha256": "77ffd6e9bb5faba5901d0760262734b7970c1f5be045496f3b0063f98a68b75c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "deal_progression", "pipeline", "forecasting"]}
---

Deal Progression Agent — Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_progression_agent.py` and embedded as the fenced Python below (sha256 77ffd6e9bb5faba5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_progression_agent.py` first:

```bash
python3 deal_progression_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_progression_agent.py   # or on stdin
python3 deal_progression_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_progression_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_progression_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_progression/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Progression Agent — Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_progression',
    "version": '3.0.0',
    "display_name": 'Deal Progression Agent',
    "description": 'Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'deal_progression', 'pipeline', 'forecasting'],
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
        "upstream_slug": 'deal-progression',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '3293c19fe46ed769',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline', 'word:automate', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealProgression(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealProgression'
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
    print(DealProgression().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
