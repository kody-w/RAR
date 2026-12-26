---
name: "rar-cat-agent-skills-conditional-chat-reminder"
description: "Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/conditional_chat_reminder", "rar_sha256": "ea035a8fdc38d97baa3906df926e80a489089353840751871a7d6c2e44e1143d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Giorgio Ughini", "tags": ["automation", "teams", "reminders", "follow_up", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/conditional_chat_reminder`. The original RAPP
agent is preserved byte-for-byte in `conditional_chat_reminder_agent.py` and in the RCI capsule.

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
