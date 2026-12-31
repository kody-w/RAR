---
name: "rar-cat-agent-skills-classic-text-adventure"
description: "Points to \"Classic Text Adventure\" in \"CAT Agent Skills\" and doesn't do it itself: Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/classic_text_adventure", "rar_sha256": "467cc8beafb963dcb2d7d3d4c715401ce0bde4e06dc474eb98f5b883ccf30b6e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Andreas Adner", "tags": ["adventure", "game", "python"]}
---

Classic Text Adventure — Points to "Classic Text Adventure" in "CAT Agent Skills" and doesn't do it itself: Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `classic_text_adventure_agent.py` and embedded as the fenced Python below (sha256 467cc8beafb963dc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `classic_text_adventure_agent.py` first:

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
Classic Text Adventure — Points to "Classic Text Adventure" in "CAT Agent Skills" and doesn't do it itself: Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '2.1.4',
    "display_name": 'Classic Text Adventure',
    "description": 'Points to "Classic Text Adventure" in "CAT Agent Skills" and doesn\'t do it itself: Play a deterministic, resumable Colossal Cave adventure with exact game output and built-in diagnostics.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ClassicTextAdventure().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
