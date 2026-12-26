---
name: "rar-cat-agent-skills-blog-content-auditor"
description: "Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/blog_content_auditor", "rar_sha256": "281734313fa07e0b505bb2af46119e6b30668442c131e7cbf3bd172255cfcbb0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["blog", "content", "audit", "writing", "seo", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/blog_content_auditor`. The original RAPP
agent is preserved byte-for-byte in `blog_content_auditor_agent.py` and in the RCI capsule.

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

Blog Content Auditor — Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/blog-content-auditor/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `blog_content_auditor_agent.py` and embedded as the fenced Python below (sha256 281734313fa07e0b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `blog_content_auditor_agent.py` first:

```bash
python3 blog_content_auditor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 blog_content_auditor_agent.py   # or on stdin
python3 blog_content_auditor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/blog_content_auditor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/blog_content_auditor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/blog_content_auditor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Blog Content Auditor — Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/blog-content-auditor/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/blog_content_auditor',
    "version": '2.1.3',
    "display_name": 'Blog Content Auditor',
    "description": 'Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority.',
    "author": 'Simon Owen',
    "tags": ['blog', 'content', 'audit', 'writing', 'seo', 'productivity'],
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
        "upstream_slug": 'blog-content-auditor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/blog-content-auditor/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '11303ca8769f1a1f',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class BlogContentAuditor(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BlogContentAuditor'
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
    print(BlogContentAuditor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
