---
name: "rar-aibast-library-recorded-demo"
description: "Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/recorded_demo", "rar_sha256": "9136da18cf038f82532ba455e3cfb467d31ab4620c1cee9a5d723caa0acb105d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "2.1.0", "author": "AIBAST", "tags": ["demo", "recorded", "walkthrough"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/recorded_demo`. The original RAPP
agent is preserved byte-for-byte in `recorded_demo_agent.py` and in the RCI capsule.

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
