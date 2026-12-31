---
name: "rar-cat-agent-skills-ai-first-process-redesign"
description: "Points to \"AI-First Process Redesign\" in \"CAT Agent Skills\" and doesn't do it itself: Redesign your existing processes with AI-first thinking"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_first_process_redesign", "rar_sha256": "2fc67bb2e7e00ba255465be5053097a6a92a9c79c85e9f46178c9c2c22ddba77", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "4.1.5", "author": "Tim Sparks", "tags": ["productivity", "process_improvement", "agentic_workflow"]}
---

AI-First Process Redesign — Points to "AI-First Process Redesign" in "CAT Agent Skills" and doesn't do it itself: Redesign your existing processes with AI-first thinking

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-first-process-redesign/
  Upstream author: Tim Sparks
  Upstream version: 2.1.1
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_first_process_redesign_agent.py` and embedded as the fenced Python below (sha256 2fc67bb2e7e00ba2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_first_process_redesign_agent.py` first:

```bash
python3 ai_first_process_redesign_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ai_first_process_redesign_agent.py   # or on stdin
python3 ai_first_process_redesign_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/ai_first_process_redesign_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ai_first_process_redesign_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/ai_first_process_redesign/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
AI-First Process Redesign — Points to "AI-First Process Redesign" in "CAT Agent Skills" and doesn't do it itself: Redesign your existing processes with AI-first thinking

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-first-process-redesign/
  Upstream author: Tim Sparks
  Upstream version: 2.1.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/ai_first_process_redesign',
    "version": '4.1.5',
    "display_name": 'AI-First Process Redesign',
    "description": 'Points to "AI-First Process Redesign" in "CAT Agent Skills" and doesn\'t do it itself: Redesign your existing processes with AI-first thinking',
    "author": 'Tim Sparks',
    "tags": ['productivity', 'process_improvement', 'agentic_workflow'],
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
        "upstream_slug": 'ai-first-process-redesign',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/ai-first-process-redesign/',
        "upstream_version": '2.1.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'dddd1163a16c0ce7',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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


class AiFirstProcessRedesign(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AiFirstProcessRedesign'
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
    print(AiFirstProcessRedesign().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
