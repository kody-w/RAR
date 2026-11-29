---
name: "rar-aibast-library-first-time-fix"
description: "Help contact center and field service agents resolve a customer's connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/first_time_fix", "rar_sha256": "4a0cff1f5cc2e790a0a6309bfafd6110c654d8ba4710d2cc9b5c34a51e37bf6e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["telecommunications", "broadband", "contact_center", "field_service", "first_call_resolution"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/first_time_fix`. The original RAPP
agent is preserved byte-for-byte in `first_time_fix_agent.py` and in the RCI capsule.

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

First-Time Fix Agent — Help contact center and field service agents resolve a customer's connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/first_time_fix_stack/first_time_fix_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `first_time_fix_agent.py` and embedded as the fenced Python below (sha256 4a0cff1f5cc2e790…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `first_time_fix_agent.py` first:

```bash
python3 first_time_fix_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 first_time_fix_agent.py   # or on stdin
python3 first_time_fix_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/first_time_fix_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/first_time_fix_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/first_time_fix/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
First-Time Fix Agent — Help contact center and field service agents resolve a customer's connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/first_time_fix_stack/first_time_fix_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/first_time_fix',
    "version": '3.0.0',
    "display_name": 'First-Time Fix Agent',
    "description": "Help contact center and field service agents resolve a customer's connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan…",
    "author": 'AIBAST',
    "tags": ['telecommunications', 'broadband', 'contact_center', 'field_service', 'first_call_resolution'],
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
        "upstream_slug": 'first-time-fix',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/first_time_fix_stack/first_time_fix_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'fd28e7bbf86e50eb',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/telecom_media_gaming_stacks/first_time_fix_stack/first_time_fix_agent.py'},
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
_SPEC = {'archetype': 'diagnose', 'checks': ['The symptom is recorded separately from any theory about it.', 'A reliable reproduction exists.', 'Causation was demonstrated by toggling it, not inferred from correlation.', 'A regression check now covers the failure.'], 'confidence': 1.0, 'deliverable': 'A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'environment': 'Optional. Where it happens, and where it does not.', 'subject': 'The symptom — what was observed, not what you think caused it.'}, 'refined_by': 'rules', 'signals': ['word:fix'], 'steps': ['Separate the symptom from the theory. Write down only what was observed, with timestamps.', 'Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.', 'Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.', 'Bisect that gap, changing one variable at a time.', 'Confirm the cause by making the failure appear and disappear on demand.', 'Fix the cause, then add the check that would have caught it — otherwise it returns under a different symptom.'], 'subject_label': 'symptom to diagnose', 'verb': 'Diagnose'}


class FirstTimeFix(BasicAgent):
    """Diagnose agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FirstTimeFix'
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
    print(FirstTimeFix().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
