---
name: "rar-cat-agent-skills-nudge-for-response"
description: "Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/nudge_for_response", "rar_sha256": "f78269f2edbec3b41e3765bd8554fdabf33ed058cce93b524dc5e8614d77d16e", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.1.0", "author": "Payal Awasthi", "tags": ["automation", "email", "follow_up", "drafts", "teams", "workiq", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/nudge_for_response`. The original RAPP
agent is preserved byte-for-byte in `nudge_for_response_agent.py` and in the RCI capsule.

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

Nudge for Response — Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#nudge-for-response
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `nudge_for_response_agent.py` and embedded as the fenced Python below (sha256 f78269f2edbec3b4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `nudge_for_response_agent.py` first:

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
Nudge for Response — Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#nudge-for-response
  Upstream author: Payal Awasthi
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/nudge_for_response',
    "version": '3.1.0',
    "display_name": 'Nudge for Response',
    "description": 'Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail.',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#nudge-for-response',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '272dec701ecccba8',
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
    print(NudgeForResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
