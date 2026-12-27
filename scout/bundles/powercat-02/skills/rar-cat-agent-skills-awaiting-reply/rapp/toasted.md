---
name: "rar-cat-agent-skills-awaiting-reply"
description: "A weekday-morning Scout automation that finds emails you sent that asked for something and never got an answer, reports how many are waiting, and prepares follow-up drafts in each thread's own language that it never sends."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/awaiting_reply", "rar_sha256": "11c0fc3ba05490b33f76a4e7ae9067891a205e01f972d321c142e60116f0f220", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Allan De Castro", "tags": ["email", "follow_up", "automation", "productivity", "inbox", "reminder", "multilingual"]}
---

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
