---
name: "rar-aibast-library-ask-hr"
description: "Points to \"Ask HR Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ask_hr", "rar_sha256": "bbe78a7552e829a24071e48aed3924d4d4a1f1640037e253811b08fc3866b38e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["hr", "human_resources", "benefits", "time_off", "employee_self_service"]}
---

Ask HR Agent — Points to "Ask HR Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ask_hr_agent.py` and embedded as the fenced Python below (sha256 bbe78a7552e829a2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ask_hr_agent.py` first:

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
Ask HR Agent — Points to "Ask HR Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Ask HR Agent',
    "description": 'Points to "Ask HR Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AskHr().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
