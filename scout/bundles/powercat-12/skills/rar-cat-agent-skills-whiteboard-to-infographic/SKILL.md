---
name: "rar-cat-agent-skills-whiteboard-to-infographic"
description: "Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent's Python container."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/whiteboard_to_infographic", "rar_sha256": "1a876911c9a3f8b332dc9ec34aa40986dd658671e183162f80ff4e7d2d2de13a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Andy Zehr", "tags": ["infographic", "whiteboard", "powerpoint", "presentations", "diagrams", "design", "consulting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/whiteboard_to_infographic`. The original RAPP
agent is preserved byte-for-byte in `whiteboard_to_infographic_agent.py` and in the RCI capsule.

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

Whiteboard to Infographic — Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent's Python container.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/whiteboard-to-infographic/
  Upstream author: Andy Zehr
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `whiteboard_to_infographic_agent.py` and embedded as the fenced Python below (sha256 1a876911c9a3f8b3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `whiteboard_to_infographic_agent.py` first:

```bash
python3 whiteboard_to_infographic_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 whiteboard_to_infographic_agent.py   # or on stdin
python3 whiteboard_to_infographic_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/whiteboard_to_infographic_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/whiteboard_to_infographic_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/whiteboard_to_infographic/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Whiteboard to Infographic — Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent's Python container.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/whiteboard-to-infographic/
  Upstream author: Andy Zehr
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/whiteboard_to_infographic',
    "version": '3.0.3',
    "display_name": 'Whiteboard to Infographic',
    "description": "Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent's Python container.",
    "author": 'Andy Zehr',
    "tags": ['infographic', 'whiteboard', 'powerpoint', 'presentations', 'diagrams', 'design', 'consulting'],
    "category": 'productivity',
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
        "upstream_slug": 'whiteboard-to-infographic',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/whiteboard-to-infographic/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c26db1029ec52406',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.571, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint', 'tag:presentations'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WhiteboardToInfographic(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WhiteboardToInfographic'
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
    print(WhiteboardToInfographic().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
