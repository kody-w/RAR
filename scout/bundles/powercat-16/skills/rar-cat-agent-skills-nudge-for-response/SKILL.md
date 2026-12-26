---
name: "rar-cat-agent-skills-nudge-for-response"
description: "Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/nudge_for_response", "rar_sha256": "e427b4b346de94d91120598c87e97f1b7307aea5fdbe779247cab893a8749ca8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Payal Awasthi", "tags": ["automation", "email", "follow_up", "drafts", "teams", "workiq", "productivity"]}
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `nudge_for_response_agent.py` and embedded as the fenced Python below (sha256 e427b4b346de94d9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `nudge_for_response_agent.py` first:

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
    "version": '3.1.1',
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
