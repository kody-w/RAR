---
name: "rar-cat-agent-skills-reschedule-declined-1-1"
description: "When a one-on-one meeting is declined \u2014 by you or by the other person \u2014 finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reschedule_declined_1_1", "rar_sha256": "e7588d05e100211470d8c7263502d86c3d7db716e7e46d8a012181b83dd9b470", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.1.0", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "scheduling", "one_on_one", "outlook", "teams", "email"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/reschedule_declined_1_1`. The original RAPP
agent is preserved byte-for-byte in `reschedule_declined_1_1_agent.py` and in the RCI capsule.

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

Reschedule Declined 1:1 — When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#reschedule-declined-1-1
  Upstream author: Payal Awasthi
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reschedule_declined_1_1_agent.py` and embedded as the fenced Python below (sha256 e7588d05e1002114…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reschedule_declined_1_1_agent.py` first:

```bash
python3 reschedule_declined_1_1_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 reschedule_declined_1_1_agent.py   # or on stdin
python3 reschedule_declined_1_1_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/reschedule_declined_1_1_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/reschedule_declined_1_1_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/reschedule_declined_1_1/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Reschedule Declined 1:1 — When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#reschedule-declined-1-1
  Upstream author: Payal Awasthi
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/reschedule_declined_1_1',
    "version": '3.1.0',
    "display_name": 'Reschedule Declined 1:1',
    "description": 'When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.',
    "author": 'Payal Awasthi',
    "tags": ['automation', 'meetings', 'calendar', 'scheduling', 'one_on_one', 'outlook', 'teams', 'email'],
    "category": 'productivity',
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
        "upstream_slug": 'reschedule-declined-1-1',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#reschedule-declined-1-1',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f87053fa1b047967',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 0.538, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'kind:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class RescheduleDeclined11(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RescheduleDeclined11'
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
    print(RescheduleDeclined11().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
