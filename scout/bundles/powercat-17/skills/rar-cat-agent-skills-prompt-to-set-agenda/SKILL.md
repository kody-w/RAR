---
name: "rar-cat-agent-skills-prompt-to-set-agenda"
description: "Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/prompt_to_set_agenda", "rar_sha256": "716fbe10c0d2fa32c1aea069fae09f7cee58884a07b9550605038fdc0bff09e2", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Payal Awasthi", "tags": ["automation", "meetings", "agenda", "calendar", "outlook", "teams", "productivity"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/prompt-to-set-agenda/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prompt_to_set_agenda_agent.py` and embedded as the fenced Python below (sha256 716fbe10c0d2fa32…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prompt_to_set_agenda_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/prompt-to-set-agenda/
  Upstream author: Payal Awasthi
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/prompt_to_set_agenda',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/prompt-to-set-agenda/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8f78b60570e2aaa4',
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
