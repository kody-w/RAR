---
name: "rar-aibast-library-first-time-fix"
description: "Help contact center and field service agents resolve a customer's connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/first_time_fix", "rar_sha256": "4a0cff1f5cc2e790a0a6309bfafd6110c654d8ba4710d2cc9b5c34a51e37bf6e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["telecommunications", "broadband", "contact_center", "field_service", "first_call_resolution"]}
---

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
