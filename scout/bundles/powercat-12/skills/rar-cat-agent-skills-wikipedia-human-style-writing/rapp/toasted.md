---
name: "rar-cat-agent-skills-wikipedia-human-style-writing"
description: "Rewrite or draft prose so it avoids the tell-tale signs of AI writing, using Wikipedia's 'Signs of AI writing' field guide."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wikipedia_human_style_writing", "rar_sha256": "0c3a304fcdf181ec2ff4698e05899929cb6bbf8b8dbef8c63b93b56e0d21579c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Chris Garty", "tags": ["writing", "content", "editing", "style", "humanize", "ai_detection", "wikipedia"]}
---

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
