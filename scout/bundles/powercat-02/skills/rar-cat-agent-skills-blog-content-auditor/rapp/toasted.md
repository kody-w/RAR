---
name: "rar-cat-agent-skills-blog-content-auditor"
description: "Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/blog_content_auditor", "rar_sha256": "281734313fa07e0b505bb2af46119e6b30668442c131e7cbf3bd172255cfcbb0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["blog", "content", "audit", "writing", "seo", "productivity"]}
---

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
