---
name: "rar-cat-agent-skills-brand-template-enforcer"
description: "Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/brand_template_enforcer", "rar_sha256": "72355cd9bc44d3f4177bd1cb8523a8b129e9f6330140a2bf102b3791a20b70bc", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.2.3", "author": "Doug Bellingeri", "tags": ["branding", "powerpoint", "word", "templates", "documents", "presentations"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/brand_template_enforcer`. The original RAPP
agent is preserved byte-for-byte in `brand_template_enforcer_agent.py` and in the RCI capsule.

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

Brand Template Enforcer — Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/brand-template-enforcer/
  Upstream author: Doug Bellingeri
  Upstream version: 1.2.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `brand_template_enforcer_agent.py` and embedded as the fenced Python below (sha256 72355cd9bc44d3f4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `brand_template_enforcer_agent.py` first:

```bash
python3 brand_template_enforcer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 brand_template_enforcer_agent.py   # or on stdin
python3 brand_template_enforcer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/brand_template_enforcer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/brand_template_enforcer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/brand_template_enforcer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Brand Template Enforcer — Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/brand-template-enforcer/
  Upstream author: Doug Bellingeri
  Upstream version: 1.2.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/brand_template_enforcer',
    "version": '3.2.3',
    "display_name": 'Brand Template Enforcer',
    "description": 'Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template.',
    "author": 'Doug Bellingeri',
    "tags": ['branding', 'powerpoint', 'word', 'templates', 'documents', 'presentations'],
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
        "upstream_slug": 'brand-template-enforcer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/brand-template-enforcer/',
        "upstream_version": '1.2.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c4ae5ed5f0803bfd',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'tag:powerpoint', 'tag:presentations', 'tag:word', 'word:deck', 'word:document'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class BrandTemplateEnforcer(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BrandTemplateEnforcer'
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
    print(BrandTemplateEnforcer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
