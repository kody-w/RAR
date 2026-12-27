---
name: "rar-cat-agent-skills-conditional-chat-reminder"
description: "Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/conditional_chat_reminder", "rar_sha256": "ea035a8fdc38d97baa3906df926e80a489089353840751871a7d6c2e44e1143d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Giorgio Ughini", "tags": ["automation", "teams", "reminders", "follow_up", "productivity"]}
---

Conditional Chat Reminder — Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conditional-chat-reminder/
  Upstream author: Giorgio Ughini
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `conditional_chat_reminder_agent.py` and embedded as the fenced Python below (sha256 ea035a8fdc38d97b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `conditional_chat_reminder_agent.py` first:

```bash
python3 conditional_chat_reminder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 conditional_chat_reminder_agent.py   # or on stdin
python3 conditional_chat_reminder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/conditional_chat_reminder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/conditional_chat_reminder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/conditional_chat_reminder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Conditional Chat Reminder — Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conditional-chat-reminder/
  Upstream author: Giorgio Ughini
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/conditional_chat_reminder',
    "version": '3.0.3',
    "display_name": 'Conditional Chat Reminder',
    "description": 'Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update.',
    "author": 'Giorgio Ughini',
    "tags": ['automation', 'teams', 'reminders', 'follow_up', 'productivity'],
    "category": 'integrations',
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
        "upstream_slug": 'conditional-chat-reminder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/conditional-chat-reminder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '168a1a1effb715e7',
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'word:schedule'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class ConditionalChatReminder(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ConditionalChatReminder'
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
    print(ConditionalChatReminder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
