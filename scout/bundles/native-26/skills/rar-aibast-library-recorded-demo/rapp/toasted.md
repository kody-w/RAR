---
name: "rar-aibast-library-recorded-demo"
description: "Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/recorded_demo", "rar_sha256": "9136da18cf038f82532ba455e3cfb467d31ab4620c1cee9a5d723caa0acb105d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "2.1.0", "author": "AIBAST", "tags": ["demo", "recorded", "walkthrough"]}
---

Recorded demo — Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/recorded_demo_agent.py
  Upstream author: AIBAST
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `recorded_demo_agent.py` and embedded as the fenced Python below (sha256 9136da18cf038f82…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `recorded_demo_agent.py` first:

```bash
python3 recorded_demo_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 recorded_demo_agent.py   # or on stdin
python3 recorded_demo_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/recorded_demo_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/recorded_demo_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/recorded_demo/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Recorded demo — Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/recorded_demo_agent.py
  Upstream author: AIBAST
  Upstream version: 0.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/recorded_demo',
    "version": '2.1.0',
    "display_name": 'Recorded demo',
    "description": 'Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in.',
    "author": 'AIBAST',
    "tags": ['demo', 'recorded', 'walkthrough'],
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
        "upstream_slug": 'recorded-demo',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/recorded_demo_agent.py',
        "upstream_version": '0.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '3e0f17e7c25ba4d6',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/templates/recorded_demo_agent.py'},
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


class RecordedDemo(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RecordedDemo'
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
    print(RecordedDemo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
