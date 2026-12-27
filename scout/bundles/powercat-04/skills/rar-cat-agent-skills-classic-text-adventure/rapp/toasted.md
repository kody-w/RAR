---
name: "rar-cat-agent-skills-classic-text-adventure"
description: "Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/classic_text_adventure", "rar_sha256": "9e8792b3313d99ee79212b7b14212b5a54b3718ae70dfbbf33662f6ac3bf1fc1", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Andreas Adner", "tags": ["adventure", "game", "python"]}
---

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
