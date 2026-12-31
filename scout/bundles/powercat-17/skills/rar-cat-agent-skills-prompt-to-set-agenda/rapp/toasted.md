---
name: "rar-cat-agent-skills-prompt-to-set-agenda"
description: "Points to \"Prompt to Set Agenda\" in \"CAT Agent Skills\" and doesn't do it itself: Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/prompt_to_set_agenda", "rar_sha256": "272c4eb5a4723899a4fc72afd18e307e35448680d472bb47eb70638c5868cc5d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Payal Awasthi", "tags": ["automation", "meetings", "agenda", "calendar", "outlook", "teams", "productivity"]}
---

Prompt to Set Agenda — Points to "Prompt to Set Agenda" in "CAT Agent Skills" and doesn't do it itself: Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prompt_to_set_agenda_agent.py` and embedded as the fenced Python below (sha256 272c4eb5a4723899…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prompt_to_set_agenda_agent.py` first:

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
Prompt to Set Agenda — Points to "Prompt to Set Agenda" in "CAT Agent Skills" and doesn't do it itself: Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Prompt to Set Agenda',
    "description": 'Points to "Prompt to Set Agenda" in "CAT Agent Skills" and doesn\'t do it itself: Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PromptToSetAgenda().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
