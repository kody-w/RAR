---
name: "rar-cat-agent-skills-blog-post-structure-pass"
description: "Restructure draft or existing blog posts into a stronger narrative without inventing new claims."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/blog_post_structure_pass", "rar_sha256": "e17d06ea18c57d64abbb52e374c783619952cc47ec9d6a857b1c6cd763bbaec6", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["blog", "writing", "authoring", "content", "structure", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/blog_post_structure_pass`. The original RAPP
agent is preserved byte-for-byte in `blog_post_structure_pass_agent.py` and in the RCI capsule.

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

Blog Post Structure Pass — Restructure draft or existing blog posts into a stronger narrative without inventing new claims.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/blog-post-structure-pass/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `blog_post_structure_pass_agent.py` and embedded as the fenced Python below (sha256 e17d06ea18c57d64…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `blog_post_structure_pass_agent.py` first:

```bash
python3 blog_post_structure_pass_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 blog_post_structure_pass_agent.py   # or on stdin
python3 blog_post_structure_pass_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/blog_post_structure_pass_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/blog_post_structure_pass_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/blog_post_structure_pass/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Blog Post Structure Pass — Restructure draft or existing blog posts into a stronger narrative without inventing new claims.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/blog-post-structure-pass/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/blog_post_structure_pass',
    "version": '2.1.3',
    "display_name": 'Blog Post Structure Pass',
    "description": 'Restructure draft or existing blog posts into a stronger narrative without inventing new claims.',
    "author": 'Simon Owen',
    "tags": ['blog', 'writing', 'authoring', 'content', 'structure', 'productivity'],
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
        "upstream_slug": 'blog-post-structure-pass',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/blog-post-structure-pass/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1c1ad747aa4f5658',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.714, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing', 'word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class BlogPostStructurePass(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BlogPostStructurePass'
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
    print(BlogPostStructurePass().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
