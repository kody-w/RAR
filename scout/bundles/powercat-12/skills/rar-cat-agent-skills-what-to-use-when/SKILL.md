---
name: "rar-cat-agent-skills-what-to-use-when"
description: "Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/what_to_use_when", "rar_sha256": "0681bcf815474bf1535938ca3741ef9ac89d53ad47207df51108022b2f8d3f0a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Gaurav Mahajan", "tags": ["productivity", "automation", "copilot", "routing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/what_to_use_when`. The original RAPP
agent is preserved byte-for-byte in `what_to_use_when_agent.py` and in the RCI capsule.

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

What to Use When — Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/what-to-use-when/
  Upstream author: Gaurav Mahajan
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `what_to_use_when_agent.py` and embedded as the fenced Python below (sha256 0681bcf815474bf1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `what_to_use_when_agent.py` first:

```bash
python3 what_to_use_when_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 what_to_use_when_agent.py   # or on stdin
python3 what_to_use_when_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/what_to_use_when_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/what_to_use_when_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/what_to_use_when/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
What to Use When — Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/what-to-use-when/
  Upstream author: Gaurav Mahajan
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/what_to_use_when',
    "version": '3.0.3',
    "display_name": 'What to Use When',
    "description": 'Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work.',
    "author": 'Gaurav Mahajan',
    "tags": ['productivity', 'automation', 'copilot', 'routing'],
    "category": 'general',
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
        "upstream_slug": 'what-to-use-when',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/what-to-use-when/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'ea8a0c69c5b5c80d',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class WhatToUseWhen(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WhatToUseWhen'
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
    print(WhatToUseWhen().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
