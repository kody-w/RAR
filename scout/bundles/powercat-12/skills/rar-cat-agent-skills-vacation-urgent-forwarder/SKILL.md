---
name: "rar-cat-agent-skills-vacation-urgent-forwarder"
description: "A Scout automation installer that, only during a configured vacation window, scans work email and Teams and forwards genuinely urgent items to your personal email."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/vacation_urgent_forwarder", "rar_sha256": "ba1ce24cd4c2a8a9a44e1afb578b1816d389bb987b676a8131537c43a9d33f74", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Giorgio Ughini", "tags": ["automation", "email", "teams", "out_of_office"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/vacation_urgent_forwarder`. The original RAPP
agent is preserved byte-for-byte in `vacation_urgent_forwarder_agent.py` and in the RCI capsule.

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
