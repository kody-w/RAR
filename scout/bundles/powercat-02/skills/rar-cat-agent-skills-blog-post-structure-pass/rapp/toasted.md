---
name: "rar-cat-agent-skills-blog-post-structure-pass"
description: "Restructure draft or existing blog posts into a stronger narrative without inventing new claims."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/blog_post_structure_pass", "rar_sha256": "e17d06ea18c57d64abbb52e374c783619952cc47ec9d6a857b1c6cd763bbaec6", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["blog", "writing", "authoring", "content", "structure", "productivity"]}
---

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
