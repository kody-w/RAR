---
name: "rar-cat-agent-skills-what-to-use-when"
description: "Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/what_to_use_when", "rar_sha256": "0681bcf815474bf1535938ca3741ef9ac89d53ad47207df51108022b2f8d3f0a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Gaurav Mahajan", "tags": ["productivity", "automation", "copilot", "routing"]}
---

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
