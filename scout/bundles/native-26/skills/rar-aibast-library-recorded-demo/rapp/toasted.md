---
name: "rar-aibast-library-recorded-demo"
description: "Points to \"Recorded demo\" in \"AIBAST Agents Library\" and doesn't do it itself: Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/recorded_demo", "rar_sha256": "728b8ac48df019f4e03cb62e467d2d967aa0827c9c2c1ff9d52ec7b6db9c8a45", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.1", "author": "AIBAST", "tags": ["demo", "recorded", "walkthrough"]}
---

Recorded demo — Points to "Recorded demo" in "AIBAST Agents Library" and doesn't do it itself: Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `recorded_demo_agent.py` and embedded as the fenced Python below (sha256 728b8ac48df019f4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `recorded_demo_agent.py` first:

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
Recorded demo — Points to "Recorded demo" in "AIBAST Agents Library" and doesn't do it itself: Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '2.1.1',
    "display_name": 'Recorded demo',
    "description": 'Points to "Recorded demo" in "AIBAST Agents Library" and doesn\'t do it itself: Runs a step-by-step demo of an AIBAST library solution in the standard Brainstem chat page from its recorded answers. No AI call, no sign-in.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(RecordedDemo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
