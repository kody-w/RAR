---
name: "rar-cat-agent-skills-reschedule-declined-1-1"
description: "When a one-on-one meeting is declined \u2014 by you or by the other person \u2014 finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reschedule_declined_1_1", "rar_sha256": "a25b2bf15e512c8dd01d1b38d2d411cb3ac91867b9530a1c377a4ea4be1a1474", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Payal Awasthi", "tags": ["automation", "meetings", "calendar", "scheduling", "one_on_one", "outlook", "teams", "email"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/reschedule_declined_1_1`. The original RAPP
agent is preserved byte-for-byte in `reschedule_declined_1_1_agent.py` and in the RCI capsule.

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

Reschedule Declined 1:1 — When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reschedule_declined_1_1_agent.py` and embedded as the fenced Python below (sha256 a25b2bf15e512c8d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reschedule_declined_1_1_agent.py` first:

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
Reschedule Declined 1:1 — When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.1.1',
    "display_name": 'Reschedule Declined 1:1',
    "description": 'When a one-on-one meeting is declined — by you or by the other person — finds the three best replacement slots in the next 7 business days, creates a real Outlook draft proposing them, and sends you a Teams and email summary. Never sends the draft automatically.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(RescheduleDeclined11().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
