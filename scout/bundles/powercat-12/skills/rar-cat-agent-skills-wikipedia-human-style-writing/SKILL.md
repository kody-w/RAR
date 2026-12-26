---
name: "rar-cat-agent-skills-wikipedia-human-style-writing"
description: "Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia's 'Signs of AI writing' field guide."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wikipedia_human_style_writing", "rar_sha256": "0c3a304fcdf181ec2ff4698e05899929cb6bbf8b8dbef8c63b93b56e0d21579c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Chris Garty", "tags": ["writing", "content", "editing", "style", "humanize", "ai_detection", "wikipedia"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/wikipedia_human_style_writing`. The original RAPP
agent is preserved byte-for-byte in `wikipedia_human_style_writing_agent.py` and in the RCI capsule.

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

Wikipedia Human Style Writing — Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia's 'Signs of AI writing' field guide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wikipedia-human-style-writing/
  Upstream author: Chris Garty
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wikipedia_human_style_writing_agent.py` and embedded as the fenced Python below (sha256 0c3a304fcdf181ec…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wikipedia_human_style_writing_agent.py` first:

```bash
python3 wikipedia_human_style_writing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wikipedia_human_style_writing_agent.py   # or on stdin
python3 wikipedia_human_style_writing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/wikipedia_human_style_writing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wikipedia_human_style_writing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/wikipedia_human_style_writing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Wikipedia Human Style Writing — Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia's 'Signs of AI writing' field guide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wikipedia-human-style-writing/
  Upstream author: Chris Garty
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/wikipedia_human_style_writing',
    "version": '2.1.3',
    "display_name": 'Wikipedia Human Style Writing',
    "description": "Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia's 'Signs of AI writing' field guide.",
    "author": 'Chris Garty',
    "tags": ['writing', 'content', 'editing', 'style', 'humanize', 'ai_detection', 'wikipedia'],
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
        "upstream_slug": 'wikipedia-human-style-writing',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/wikipedia-human-style-writing/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'db37a65a78421741',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing', 'word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WikipediaHumanStyleWriting(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WikipediaHumanStyleWriting'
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
    print(WikipediaHumanStyleWriting().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
