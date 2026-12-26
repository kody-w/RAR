---
name: "rar-cat-agent-skills-classic-text-adventure"
description: "Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/classic_text_adventure", "rar_sha256": "9e8792b3313d99ee79212b7b14212b5a54b3718ae70dfbbf33662f6ac3bf1fc1", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Andreas Adner", "tags": ["adventure", "game", "python"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/classic_text_adventure`. The original RAPP
agent is preserved byte-for-byte in `classic_text_adventure_agent.py` and in the RCI capsule.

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

Classic Text Adventure — Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/classic-text-adventure/
  Upstream author: Andreas Adner
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `classic_text_adventure_agent.py` and embedded as the fenced Python below (sha256 9e8792b3313d99ee…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `classic_text_adventure_agent.py` first:

```bash
python3 classic_text_adventure_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 classic_text_adventure_agent.py   # or on stdin
python3 classic_text_adventure_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/classic_text_adventure_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/classic_text_adventure_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/classic_text_adventure/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Classic Text Adventure — Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/classic-text-adventure/
  Upstream author: Andreas Adner
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/classic_text_adventure',
    "version": '2.1.3',
    "display_name": 'Classic Text Adventure',
    "description": 'Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics.',
    "author": 'Andreas Adner',
    "tags": ['adventure', 'game', 'python'],
    "category": 'devtools',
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
        "upstream_slug": 'classic-text-adventure',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/classic-text-adventure/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '0f97f635693452ff',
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class ClassicTextAdventure(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClassicTextAdventure'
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
    print(ClassicTextAdventure().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
