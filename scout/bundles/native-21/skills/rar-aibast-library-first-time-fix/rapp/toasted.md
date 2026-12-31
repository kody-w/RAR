---
name: "rar-aibast-library-first-time-fix"
description: "Points to \"First-Time Fix Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Help contact center and field service agents resolve a customer's connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/first_time_fix", "rar_sha256": "f52949de194db0abff388e34cb14a7de6d65624dd33fa0e4e5a99acb9df286b0", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["telecommunications", "broadband", "contact_center", "field_service", "first_call_resolution"]}
---

First-Time Fix Agent — Points to "First-Time Fix Agent" in "AIBAST Agents Library" and doesn't do it itself: Help contact center and field service agents resolve a customer's connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `first_time_fix_agent.py` and embedded as the fenced Python below (sha256 f52949de194db0ab…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `first_time_fix_agent.py` first:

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
First-Time Fix Agent — Points to "First-Time Fix Agent" in "AIBAST Agents Library" and doesn't do it itself: Help contact center and field service agents resolve a customer's connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'First-Time Fix Agent',
    "description": 'Points to "First-Time Fix Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Help contact center and field service agents resolve a customer\'s connection issue on the first call from a synthetic broadband snapshot: the service status with the guided connection fix, local network work that could be affecting the service, previous visit outcomes with technician notes, and the recommended technician with the job preparation when a visit is needed. The agent never books, chan…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(FirstTimeFix().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
