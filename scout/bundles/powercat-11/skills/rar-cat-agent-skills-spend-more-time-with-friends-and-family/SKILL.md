---
name: "rar-cat-agent-skills-spend-more-time-with-friends-and-family"
description: "While you're out of office, watches a group chat and answers questions from your local knowledge docs (clearly marked AI-generated), logs anything it can't answer for later, and pings you on Teams if its setup is incomplete."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/spend_more_time_with_friends_and_family", "rar_sha256": "b2db0472d14698a58182887a8548f7c112a281a94db591c986d978b2c0b4e1af", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Adi Leibowitz", "tags": ["automation", "teams", "out_of_office", "knowledge"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/spend_more_time_with_friends_and_family`. The original RAPP
agent is preserved byte-for-byte in `spend_more_time_with_friends_and_family_agent.py` and in the RCI capsule.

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
