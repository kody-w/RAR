---
name: "rar-cat-agent-skills-vacation-urgent-forwarder"
description: "Points to \"Vacation Urgent Forwarder\" in \"CAT Agent Skills\" and doesn't do it itself: A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/vacation_urgent_forwarder", "rar_sha256": "e6460a4169e2bfd586ece9ee0363a43386aaccd8e016bbd613c9648699c06250", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Giorgio Ughini", "tags": ["automation", "email", "teams", "out_of_office"]}
---

Vacation Urgent Forwarder — Points to "Vacation Urgent Forwarder" in "CAT Agent Skills" and doesn't do it itself: A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/vacation-urgent-forwarder/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `vacation_urgent_forwarder_agent.py` and embedded as the fenced Python below (sha256 e6460a4169e2bfd5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `vacation_urgent_forwarder_agent.py` first:

```bash
python3 vacation_urgent_forwarder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 vacation_urgent_forwarder_agent.py   # or on stdin
python3 vacation_urgent_forwarder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/vacation_urgent_forwarder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/vacation_urgent_forwarder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/vacation_urgent_forwarder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Vacation Urgent Forwarder — Points to "Vacation Urgent Forwarder" in "CAT Agent Skills" and doesn't do it itself: A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/vacation-urgent-forwarder/
  Upstream author: Giorgio Ughini
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/vacation_urgent_forwarder',
    "version": '3.0.4',
    "display_name": 'Vacation Urgent Forwarder',
    "description": 'Points to "Vacation Urgent Forwarder" in "CAT Agent Skills" and doesn\'t do it itself: A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email.',
    "author": 'Giorgio Ughini',
    "tags": ['automation', 'email', 'teams', 'out_of_office'],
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
        "upstream_slug": 'vacation-urgent-forwarder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/vacation-urgent-forwarder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '65f62ce4eb31f925',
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


class VacationUrgentForwarder(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'VacationUrgentForwarder'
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
    print(VacationUrgentForwarder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
