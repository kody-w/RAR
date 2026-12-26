---
name: "rar-cat-agent-skills-awaiting-reply"
description: "A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread's own language that it never sends."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/awaiting_reply", "rar_sha256": "11c0fc3ba05490b33f76a4e7ae9067891a205e01f972d321c142e60116f0f220", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Allan De Castro", "tags": ["email", "follow_up", "automation", "productivity", "inbox", "reminder", "multilingual"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/awaiting_reply`. The original RAPP
agent is preserved byte-for-byte in `awaiting_reply_agent.py` and in the RCI capsule.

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

Awaiting Reply — A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread's own language that it never sends.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `awaiting_reply_agent.py` and embedded as the fenced Python below (sha256 11c0fc3ba05490b3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `awaiting_reply_agent.py` first:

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
Awaiting Reply — A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread's own language that it never sends.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Awaiting Reply',
    "description": "A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread's own language that it never sends.",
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(AwaitingReply().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
