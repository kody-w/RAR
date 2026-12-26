---
name: "rar-cat-agent-skills-missed-meeting-recovery"
description: "When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/missed_meeting_recovery", "rar_sha256": "409dbc8d3c523377ffa00ebc3ef521263b237fe024ce008a0c13d0a9147990a0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "transcripts", "action_items", "email", "teams"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/missed_meeting_recovery`. The original RAPP
agent is preserved byte-for-byte in `missed_meeting_recovery_agent.py` and in the RCI capsule.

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

Missed-Meeting Recovery — When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/missed-meeting-recovery/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `missed_meeting_recovery_agent.py` and embedded as the fenced Python below (sha256 409dbc8d3c523377…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `missed_meeting_recovery_agent.py` first:

```bash
python3 missed_meeting_recovery_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 missed_meeting_recovery_agent.py   # or on stdin
python3 missed_meeting_recovery_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/missed_meeting_recovery_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/missed_meeting_recovery_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/missed_meeting_recovery/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Missed-Meeting Recovery — When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/missed-meeting-recovery/
  Upstream author: Payal Awasthi
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/missed_meeting_recovery',
    "version": '3.1.1',
    "display_name": 'Missed-Meeting Recovery',
    "description": 'When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat.',
    "author": 'Payal Awasthi',
    "tags": ['automation', 'meetings', 'calendar', 'transcripts', 'action_items', 'email', 'teams'],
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
        "upstream_slug": 'missed-meeting-recovery',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/missed-meeting-recovery/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'b7e6aa417da8db29',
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 0.636, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'kind:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class MissedMeetingRecovery(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MissedMeetingRecovery'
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
    print(MissedMeetingRecovery().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
