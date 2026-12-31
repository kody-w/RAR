---
name: "rar-cat-agent-skills-awaiting-reply"
description: "Points to \"Awaiting Reply\" in \"CAT Agent Skills\" and doesn't do it itself: A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread's own language that it never sends."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/awaiting_reply", "rar_sha256": "c6e17cfb57864148d9e0521213526b277a86fdbb1fd2d3f993227843f1dc93ed", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Allan De Castro", "tags": ["email", "follow_up", "automation", "productivity", "inbox", "reminder", "multilingual"]}
---

Awaiting Reply — Points to "Awaiting Reply" in "CAT Agent Skills" and doesn't do it itself: A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread's own language that it never sends.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/awaiting-reply/
  Upstream author: Allan De Castro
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `awaiting_reply_agent.py` and embedded as the fenced Python below (sha256 c6e17cfb57864148…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `awaiting_reply_agent.py` first:

```bash
python3 awaiting_reply_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 awaiting_reply_agent.py   # or on stdin
python3 awaiting_reply_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/awaiting_reply_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/awaiting_reply_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/awaiting_reply/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Awaiting Reply — Points to "Awaiting Reply" in "CAT Agent Skills" and doesn't do it itself: A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread's own language that it never sends.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/awaiting-reply/
  Upstream author: Allan De Castro
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/awaiting_reply',
    "version": '3.0.4',
    "display_name": 'Awaiting Reply',
    "description": 'Points to "Awaiting Reply" in "CAT Agent Skills" and doesn\'t do it itself: A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread\'s own language that it never sends.',
    "author": 'Allan De Castro',
    "tags": ['email', 'follow_up', 'automation', 'productivity', 'inbox', 'reminder', 'multilingual'],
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
        "upstream_slug": 'awaiting-reply',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/awaiting-reply/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f5562deaf6832263',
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


class AwaitingReply(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AwaitingReply'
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
    print(AwaitingReply().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
