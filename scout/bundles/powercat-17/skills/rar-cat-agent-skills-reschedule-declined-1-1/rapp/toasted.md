---
name: "rar-cat-agent-skills-reschedule-declined-1-1"
description: "When a one-on-one meeting is declined \u2014 by you or by the other person \u2014 finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reschedule_declined_1_1", "rar_sha256": "a25b2bf15e512c8dd01d1b38d2d411cb3ac91867b9530a1c377a4ea4be1a1474", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "scheduling", "one_on_one", "outlook", "teams", "email"]}
---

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/reschedule-declined-1-1/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reschedule_declined_1_1_agent.py` and embedded as the fenced Python below (sha256 a25b2bf15e512c8d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reschedule_declined_1_1_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/reschedule-declined-1-1/
  Upstream author: Payal Awasthi
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/reschedule_declined_1_1',
    "version": '3.1.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/reschedule-declined-1-1/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '50c98430d5503104',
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
