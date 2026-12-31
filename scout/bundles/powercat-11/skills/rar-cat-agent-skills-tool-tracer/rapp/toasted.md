---
name: "rar-cat-agent-skills-tool-tracer"
description: "Points to \"Tool Tracer\" in \"CAT Agent Skills\" and doesn't do it itself: On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` \u2192 `tool_trace.json`)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/tool_tracer", "rar_sha256": "7f4aee1da143e949f42261afa7448fa92ac16102a0cb3b3486c10ef149601ea8", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Rafael Lopez Alcaraz", "tags": ["transparency", "observability", "debugging", "workflow", "logging", "json", "productivity"]}
---

Tool Tracer — Points to "Tool Tracer" in "CAT Agent Skills" and doesn't do it itself: On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` → `tool_trace.json`).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `tool_tracer_agent.py` and embedded as the fenced Python below (sha256 7f4aee1da143e949…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `tool_tracer_agent.py` first:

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
Tool Tracer — Points to "Tool Tracer" in "CAT Agent Skills" and doesn't do it itself: On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` → `tool_trace.json`).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Tool Tracer',
    "description": 'Points to "Tool Tracer" in "CAT Agent Skills" and doesn\'t do it itself: On-demand tool/action trace for Copilot Studio runs (`/special-debug tool-trace` → `tool_trace.json`).',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
