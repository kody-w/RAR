---
name: "rar-cat-agent-skills-missed-meeting-recovery"
description: "When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/missed_meeting_recovery", "rar_sha256": "7907051e160e11af4f40300a8a1e0d152a6a9c51535ca1521fa0398ad778f848", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.1.0", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "transcripts", "action_items", "email", "teams"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#missed-meeting-recovery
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `missed_meeting_recovery_agent.py` and embedded as the fenced Python below (sha256 7907051e160e11af…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `missed_meeting_recovery_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#missed-meeting-recovery
  Upstream author: Payal Awasthi
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/missed_meeting_recovery',
    "version": '3.1.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#missed-meeting-recovery',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e82998f28ecc37b7',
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
