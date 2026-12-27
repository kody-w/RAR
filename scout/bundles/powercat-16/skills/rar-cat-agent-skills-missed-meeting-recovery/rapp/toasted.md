---
name: "rar-cat-agent-skills-missed-meeting-recovery"
description: "When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/missed_meeting_recovery", "rar_sha256": "409dbc8d3c523377ffa00ebc3ef521263b237fe024ce008a0c13d0a9147990a0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "transcripts", "action_items", "email", "teams"]}
---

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
