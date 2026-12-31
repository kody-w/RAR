---
name: "rar-cat-agent-skills-spend-more-time-with-friends-and-family"
description: "Points to \"Spend More Time With Friends & Family\" in \"CAT Agent Skills\" and doesn't do it itself: While you're out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can't answer for later, and pings you on Teams if its setup is incomplete."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/spend_more_time_with_friends_and_family", "rar_sha256": "8096c84be526aaaf9cc5385d4910d4f7b019751cd472441eb4702bb2e50d8380", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Adi Leibowitz", "tags": ["automation", "teams", "out_of_office", "knowledge"]}
---

Spend More Time With Friends & Family — Points to "Spend More Time With Friends & Family" in "CAT Agent Skills" and doesn't do it itself: While you're out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can't answer for later, and pings you on Teams if its setup is incomplete.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/spend-more-time-with-friends-and-family/
  Upstream author: Adi Leibowitz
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `spend_more_time_with_friends_and_family_agent.py` and embedded as the fenced Python below (sha256 8096c84be526aaaf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `spend_more_time_with_friends_and_family_agent.py` first:

```bash
python3 spend_more_time_with_friends_and_family_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 spend_more_time_with_friends_and_family_agent.py   # or on stdin
python3 spend_more_time_with_friends_and_family_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/spend_more_time_with_friends_and_family_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/spend_more_time_with_friends_and_family_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/spend_more_time_with_friends_and_family/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Spend More Time With Friends & Family — Points to "Spend More Time With Friends & Family" in "CAT Agent Skills" and doesn't do it itself: While you're out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can't answer for later, and pings you on Teams if its setup is incomplete.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/spend-more-time-with-friends-and-family/
  Upstream author: Adi Leibowitz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/spend_more_time_with_friends_and_family',
    "version": '3.0.4',
    "display_name": 'Spend More Time With Friends & Family',
    "description": 'Points to "Spend More Time With Friends & Family" in "CAT Agent Skills" and doesn\'t do it itself: While you\'re out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can\'t answer for later, and pings you on Teams if its setup is incomplete.',
    "author": 'Adi Leibowitz',
    "tags": ['automation', 'teams', 'out_of_office', 'knowledge'],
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
        "upstream_slug": 'spend-more-time-with-friends-and-family',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/spend-more-time-with-friends-and-family/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e854169486cf20fc',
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'kind:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class SpendMoreTimeWithFriendsAndFamily(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SpendMoreTimeWithFriendsAndFamily'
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
    print(SpendMoreTimeWithFriendsAndFamily().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
