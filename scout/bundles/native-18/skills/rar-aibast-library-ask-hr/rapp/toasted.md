---
name: "rar-aibast-library-ask-hr"
description: "Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ask_hr", "rar_sha256": "50cbf58c92cfb74156df9cac3ea91281173ea2d0c1ed7084b9d6d86e8bb04403", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["hr", "human_resources", "benefits", "time_off", "employee_self_service"]}
---

Ask HR Agent — Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/ask_hr_stack/ask_hr_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ask_hr_agent.py` and embedded as the fenced Python below (sha256 50cbf58c92cfb741…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ask_hr_agent.py` first:

```bash
python3 ask_hr_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ask_hr_agent.py   # or on stdin
python3 ask_hr_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/ask_hr_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ask_hr_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/ask_hr/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Ask HR Agent — Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/ask_hr_stack/ask_hr_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/ask_hr',
    "version": '3.0.0',
    "display_name": 'Ask HR Agent',
    "description": 'Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.',
    "author": 'AIBAST',
    "tags": ['hr', 'human_resources', 'benefits', 'time_off', 'employee_self_service'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'ask-hr',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/ask_hr_stack/ask_hr_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '5f08675231ffd5af',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/human_resources_stacks/ask_hr_stack/ask_hr_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class AskHr(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AskHr'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(AskHr().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
