---
name: "rar-cat-agent-skills-spend-more-time-with-friends-and-family"
description: "While you're out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can't answer for later, and pings you on Teams if its setup is incomplete."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/spend_more_time_with_friends_and_family", "rar_sha256": "b2db0472d14698a58182887a8548f7c112a281a94db591c986d978b2c0b4e1af", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Adi Leibowitz", "tags": ["automation", "teams", "out_of_office", "knowledge"]}
---

Spend More Time With Friends & Family — While you're out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can't answer for later, and pings you on Teams if its setup is incomplete.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `spend_more_time_with_friends_and_family_agent.py` and embedded as the fenced Python below (sha256 b2db0472d14698a5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `spend_more_time_with_friends_and_family_agent.py` first:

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
Spend More Time With Friends & Family — While you're out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can't answer for later, and pings you on Teams if its setup is incomplete.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Spend More Time With Friends & Family',
    "description": "While you're out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can't answer for later, and pings you on Teams if its setup is incomplete.",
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(SpendMoreTimeWithFriendsAndFamily().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
