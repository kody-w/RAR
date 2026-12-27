---
name: "rar-cat-agent-skills-whiteboard-to-infographic"
description: "Turn a photo of a hand-drawn whiteboard or process sketch into a polished, client-ready infographic slide (.pptx), generated natively in the agent's Python container."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/whiteboard_to_infographic", "rar_sha256": "1a876911c9a3f8b332dc9ec34aa40986dd658671e183162f80ff4e7d2d2de13a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Andy Zehr", "tags": ["infographic", "whiteboard", "powerpoint", "presentations", "diagrams", "design", "consulting"]}
---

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
