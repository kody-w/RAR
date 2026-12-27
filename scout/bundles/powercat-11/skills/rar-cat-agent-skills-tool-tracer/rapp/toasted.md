---
name: "rar-cat-agent-skills-tool-tracer"
description: "On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` \u2192 `tool_trace.json`)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/tool_tracer", "rar_sha256": "548ad93d258aa179bccb7d7b5e2f702c058ffdcecbdc6e569ebb11da8daf2107", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Rafael Lopez Alcaraz", "tags": ["transparency", "observability", "debugging", "workflow", "logging", "json", "productivity"]}
---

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
