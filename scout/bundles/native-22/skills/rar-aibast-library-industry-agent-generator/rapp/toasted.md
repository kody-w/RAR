---
name: "rar-aibast-library-industry-agent-generator"
description: "Points to \"Industry Agent Generator\" in \"AIBAST Agents Library\" and doesn't do it itself: Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/industry_agent_generator", "rar_sha256": "8b5dbd18209cbbdab35569a371d2ce73581c2a8f8bcfb89f220f8db7ff035bfe", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["meta", "generator", "scaffolding", "constitution", "agent_authoring"]}
---

Industry Agent Generator — Points to "Industry Agent Generator" in "AIBAST Agents Library" and doesn't do it itself: Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/industry_agent_generator_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `industry_agent_generator_agent.py` and embedded as the fenced Python below (sha256 8b5dbd18209cbbda…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `industry_agent_generator_agent.py` first:

```bash
python3 industry_agent_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 industry_agent_generator_agent.py   # or on stdin
python3 industry_agent_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/industry_agent_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/industry_agent_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/industry_agent_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Industry Agent Generator — Points to "Industry Agent Generator" in "AIBAST Agents Library" and doesn't do it itself: Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/industry_agent_generator_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/industry_agent_generator',
    "version": '3.0.1',
    "display_name": 'Industry Agent Generator',
    "description": 'Points to "Industry Agent Generator" in "AIBAST Agents Library" and doesn\'t do it itself: Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases.',
    "author": 'AIBAST',
    "tags": ['meta', 'generator', 'scaffolding', 'constitution', 'agent_authoring'],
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
        "upstream_slug": 'industry-agent-generator',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/industry_agent_generator_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '82c7ccbdd4ad4655',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/templates/industry_agent_generator_agent.py'},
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


class IndustryAgentGenerator(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'IndustryAgentGenerator'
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
    print(IndustryAgentGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
