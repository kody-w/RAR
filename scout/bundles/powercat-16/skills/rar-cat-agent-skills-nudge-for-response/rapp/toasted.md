---
name: "rar-cat-agent-skills-nudge-for-response"
description: "Points to \"Nudge for Response\" in \"CAT Agent Skills\" and doesn't do it itself: Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/nudge_for_response", "rar_sha256": "1d1a53f0d071eae2005eec47dba2ddb2e10e34f399241679b59236c787eae829", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.2", "author": "Payal Awasthi", "tags": ["automation", "email", "follow_up", "drafts", "teams", "workiq", "productivity"]}
---

Nudge for Response — Points to "Nudge for Response" in "CAT Agent Skills" and doesn't do it itself: Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/nudge-for-response/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `nudge_for_response_agent.py` and embedded as the fenced Python below (sha256 1d1a53f0d071eae2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `nudge_for_response_agent.py` first:

```bash
python3 nudge_for_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 nudge_for_response_agent.py   # or on stdin
python3 nudge_for_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/nudge_for_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/nudge_for_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/nudge_for_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Nudge for Response — Points to "Nudge for Response" in "CAT Agent Skills" and doesn't do it itself: Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/nudge-for-response/
  Upstream author: Payal Awasthi
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/nudge_for_response',
    "version": '3.1.2',
    "display_name": 'Nudge for Response',
    "description": 'Points to "Nudge for Response" in "CAT Agent Skills" and doesn\'t do it itself: Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail.',
    "author": 'Payal Awasthi',
    "tags": ['automation', 'email', 'follow_up', 'drafts', 'teams', 'workiq', 'productivity'],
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
        "upstream_slug": 'nudge-for-response',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/nudge-for-response/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fffe4615e6d6de8c',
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


class NudgeForResponse(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'NudgeForResponse'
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
    print(NudgeForResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
