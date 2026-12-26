---
name: "rar-cat-agent-skills-tool-tracer"
description: "On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` \u2192 `tool_trace.json`)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/tool_tracer", "rar_sha256": "548ad93d258aa179bccb7d7b5e2f702c058ffdcecbdc6e569ebb11da8daf2107", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Rafael Lopez Alcaraz", "tags": ["transparency", "observability", "debugging", "workflow", "logging", "json", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/tool_tracer`. The original RAPP
agent is preserved byte-for-byte in `tool_tracer_agent.py` and in the RCI capsule.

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

Tool Tracer — On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` → `tool_trace.json`).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/tool-tracer/
  Upstream author: Rafael Lopez Alcaraz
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
    "environment": {
      "description": "Optional. Where it happens, and where it does not.",
      "type": "string"
    },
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
      "description": "The symptom \u2014 what was observed, not what you think caused it.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `tool_tracer_agent.py` and embedded as the fenced Python below (sha256 548ad93d258aa179…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `tool_tracer_agent.py` first:

```bash
python3 tool_tracer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 tool_tracer_agent.py   # or on stdin
python3 tool_tracer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/tool_tracer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/tool_tracer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/tool_tracer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Tool Tracer — On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` → `tool_trace.json`).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/tool-tracer/
  Upstream author: Rafael Lopez Alcaraz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/tool_tracer',
    "version": '3.0.3',
    "display_name": 'Tool Tracer',
    "description": 'On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` → `tool_trace.json`).',
    "author": 'Rafael Lopez Alcaraz',
    "tags": ['transparency', 'observability', 'debugging', 'workflow', 'logging', 'json', 'productivity'],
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
        "upstream_slug": 'tool-tracer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/tool-tracer/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'b0ad1e53dd3c6ba7',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'diagnose', 'checks': ['The symptom is recorded separately from any theory about it.', 'A reliable reproduction exists.', 'Causation was demonstrated by toggling it, not inferred from correlation.', 'A regression check now covers the failure.'], 'confidence': 0.6, 'deliverable': 'A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'environment': 'Optional. Where it happens, and where it does not.', 'subject': 'The symptom — what was observed, not what you think caused it.'}, 'refined_by': 'rules', 'signals': ['tag:observability', 'word:debug'], 'steps': ['Separate the symptom from the theory. Write down only what was observed, with timestamps.', 'Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.', 'Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.', 'Bisect that gap, changing one variable at a time.', 'Confirm the cause by making the failure appear and disappear on demand.', 'Fix the cause, then add the check that would have caught it — otherwise it returns under a different symptom.'], 'subject_label': 'symptom to diagnose', 'verb': 'Diagnose'}


class ToolTracer(BasicAgent):
    """Diagnose agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ToolTracer'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'environment': {'description': 'Optional. Where it happens, and where it does not.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The symptom — what was observed, not what you think caused it.', 'type': 'string'}},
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
    print(ToolTracer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
