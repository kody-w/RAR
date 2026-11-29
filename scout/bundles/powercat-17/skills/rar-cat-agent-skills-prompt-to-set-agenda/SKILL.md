---
name: "rar-cat-agent-skills-prompt-to-set-agenda"
description: "Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/prompt_to_set_agenda", "rar_sha256": "b0dc69f230e4795bec5dd26c6effa3eb45de5e4f36605176b832645506412a24", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Payal Awasthi", "tags": ["automation", "meetings", "agenda", "calendar", "outlook", "teams", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/prompt_to_set_agenda`. The original RAPP
agent is preserved byte-for-byte in `prompt_to_set_agenda_agent.py` and in the RCI capsule.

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

Prompt to Set Agenda — Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#prompt-to-set-agenda
  Upstream author: Payal Awasthi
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prompt_to_set_agenda_agent.py` and embedded as the fenced Python below (sha256 b0dc69f230e4795b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prompt_to_set_agenda_agent.py` first:

```bash
python3 prompt_to_set_agenda_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 prompt_to_set_agenda_agent.py   # or on stdin
python3 prompt_to_set_agenda_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/prompt_to_set_agenda_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/prompt_to_set_agenda_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/prompt_to_set_agenda/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Prompt to Set Agenda — Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#prompt-to-set-agenda
  Upstream author: Payal Awasthi
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/prompt_to_set_agenda',
    "version": '3.0.0',
    "display_name": 'Prompt to Set Agenda',
    "description": 'Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.',
    "author": 'Payal Awasthi',
    "tags": ['automation', 'meetings', 'agenda', 'calendar', 'outlook', 'teams', 'productivity'],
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
        "upstream_slug": 'prompt-to-set-agenda',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#prompt-to-set-agenda',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '9d0dd17530ef2ed7',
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 0.778, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'kind:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class PromptToSetAgenda(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PromptToSetAgenda'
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
    print(PromptToSetAgenda().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
