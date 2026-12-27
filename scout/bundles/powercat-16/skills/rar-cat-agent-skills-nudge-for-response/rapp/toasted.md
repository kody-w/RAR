---
name: "rar-cat-agent-skills-nudge-for-response"
description: "Every weekday at 9:00 AM, finds sent emails with an ask that has gone unanswered for 3+ business days, saves brief polite nudge replies as drafts for manual review, and posts a Teams summary. Never sends mail."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/nudge_for_response", "rar_sha256": "e427b4b346de94d91120598c87e97f1b7307aea5fdbe779247cab893a8749ca8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Payal Awasthi", "tags": ["automation", "email", "follow_up", "drafts", "teams", "workiq", "productivity"]}
---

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
