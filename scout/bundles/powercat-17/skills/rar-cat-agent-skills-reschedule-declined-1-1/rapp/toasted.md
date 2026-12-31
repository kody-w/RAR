---
name: "rar-cat-agent-skills-reschedule-declined-1-1"
description: "Points to \"Reschedule Declined 1:1\" in \"CAT Agent Skills\" and doesn't do it itself: When a one-on-one meeting is declined \u2014 by you or by the other person \u2014 finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reschedule_declined_1_1", "rar_sha256": "45c7b0299535c9c2b1c40a6928e4e91210cf6043e40c18e6ac98e1f0fa9ecdf7", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.2", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "scheduling", "one_on_one", "outlook", "teams", "email"]}
---

Reschedule Declined 1:1 — Points to "Reschedule Declined 1:1" in "CAT Agent Skills" and doesn't do it itself: When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reschedule_declined_1_1_agent.py` and embedded as the fenced Python below (sha256 45c7b0299535c9c2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reschedule_declined_1_1_agent.py` first:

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
Reschedule Declined 1:1 — Points to "Reschedule Declined 1:1" in "CAT Agent Skills" and doesn't do it itself: When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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
    "version": '3.1.2',
    "display_name": 'Reschedule Declined 1:1',
    "description": 'Points to "Reschedule Declined 1:1" in "CAT Agent Skills" and doesn\'t do it itself: When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(RescheduleDeclined11().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
