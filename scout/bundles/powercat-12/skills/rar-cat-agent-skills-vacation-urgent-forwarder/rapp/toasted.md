---
name: "rar-cat-agent-skills-vacation-urgent-forwarder"
description: "A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/vacation_urgent_forwarder", "rar_sha256": "ba1ce24cd4c2a8a9a44e1afb578b1816d389bb987b676a8131537c43a9d33f74", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Giorgio Ughini", "tags": ["automation", "email", "teams", "out_of_office"]}
---

Vacation Urgent Forwarder — A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/vacation-urgent-forwarder/
  Upstream author: Giorgio Ughini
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `vacation_urgent_forwarder_agent.py` and embedded as the fenced Python below (sha256 ba1ce24cd4c2a8a9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `vacation_urgent_forwarder_agent.py` first:

```bash
python3 vacation_urgent_forwarder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 vacation_urgent_forwarder_agent.py   # or on stdin
python3 vacation_urgent_forwarder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/vacation_urgent_forwarder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/vacation_urgent_forwarder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/vacation_urgent_forwarder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Vacation Urgent Forwarder — A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/vacation-urgent-forwarder/
  Upstream author: Giorgio Ughini
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/vacation_urgent_forwarder',
    "version": '3.0.3',
    "display_name": 'Vacation Urgent Forwarder',
    "description": 'A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email.',
    "author": 'Giorgio Ughini',
    "tags": ['automation', 'email', 'teams', 'out_of_office'],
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
        "upstream_slug": 'vacation-urgent-forwarder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/vacation-urgent-forwarder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '65f62ce4eb31f925',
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


class VacationUrgentForwarder(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'VacationUrgentForwarder'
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
    print(VacationUrgentForwarder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
