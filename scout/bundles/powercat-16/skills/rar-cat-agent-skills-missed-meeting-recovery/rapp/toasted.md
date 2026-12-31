---
name: "rar-cat-agent-skills-missed-meeting-recovery"
description: "Points to \"Missed-Meeting Recovery\" in \"CAT Agent Skills\" and doesn't do it itself: When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/missed_meeting_recovery", "rar_sha256": "5a3a008f70bce8b44d72daab442c19829dc9bf85300803bf8f067ae2b21834d1", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.2", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "transcripts", "action_items", "email", "teams"]}
---

Missed-Meeting Recovery — Points to "Missed-Meeting Recovery" in "CAT Agent Skills" and doesn't do it itself: When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `missed_meeting_recovery_agent.py` and embedded as the fenced Python below (sha256 5a3a008f70bce8b4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `missed_meeting_recovery_agent.py` first:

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
Missed-Meeting Recovery — Points to "Missed-Meeting Recovery" in "CAT Agent Skills" and doesn't do it itself: When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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
    "version": '3.1.2',
    "display_name": 'Missed-Meeting Recovery',
    "description": 'Points to "Missed-Meeting Recovery" in "CAT Agent Skills" and doesn\'t do it itself: When you miss or decline a calendar meeting, pulls the transcript, meeting chat, or event details and produces a recap with the decisions made and the action items assigned to you, then sends it to you by email and Teams chat.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
