---
name: "rar-cat-agent-skills-pov-line-generator"
description: "Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pov_line_generator", "rar_sha256": "8ea95f0160c6c084b113da7b1c893c09332c2b5479e8b63edc63bac461c60965", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["writing", "positioning", "marketing", "content", "social_media"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/pov_line_generator`. The original RAPP
agent is preserved byte-for-byte in `pov_line_generator_agent.py` and in the RCI capsule.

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

POV Line Generator — Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/
  Upstream author: Simon Owen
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pov_line_generator_agent.py` and embedded as the fenced Python below (sha256 8ea95f0160c6c084…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pov_line_generator_agent.py` first:

```bash
python3 pov_line_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pov_line_generator_agent.py   # or on stdin
python3 pov_line_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pov_line_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pov_line_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pov_line_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
POV Line Generator — Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pov_line_generator',
    "version": '2.1.3',
    "display_name": 'POV Line Generator',
    "description": 'Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.',
    "author": 'Simon Owen',
    "tags": ['writing', 'positioning', 'marketing', 'content', 'social_media'],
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
        "upstream_slug": 'pov-line-generator',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a5bb87c7c037065c',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing', 'word:generate'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PovLineGenerator(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PovLineGenerator'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(PovLineGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
