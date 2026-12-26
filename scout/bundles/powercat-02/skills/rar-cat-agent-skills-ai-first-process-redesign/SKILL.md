---
name: "rar-cat-agent-skills-ai-first-process-redesign"
description: "Redesign your existing processes with AI-first thinking"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_first_process_redesign", "rar_sha256": "f6803abe77da2f745ce2c346acc40250b9a6ea6fb09afcc62c3f89c20fe8d218", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.1.4", "author": "Tim Sparks", "tags": ["productivity", "process_improvement", "agentic_workflow"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/ai_first_process_redesign`. The original RAPP
agent is preserved byte-for-byte in `ai_first_process_redesign_agent.py` and in the RCI capsule.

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

AI-First Process Redesign — Redesign your existing processes with AI-first thinking

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_first_process_redesign_agent.py` and embedded as the fenced Python below (sha256 f6803abe77da2f74…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_first_process_redesign_agent.py` first:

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
AI-First Process Redesign — Redesign your existing processes with AI-first thinking

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '4.1.4',
    "display_name": 'AI-First Process Redesign',
    "description": 'Redesign your existing processes with AI-first thinking',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(AiFirstProcessRedesign().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
