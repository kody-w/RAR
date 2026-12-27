---
name: "rar-cat-agent-skills-brand-template-enforcer"
description: "Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/brand_template_enforcer", "rar_sha256": "72355cd9bc44d3f4177bd1cb8523a8b129e9f6330140a2bf102b3791a20b70bc", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.2.3", "author": "Doug Bellingeri", "tags": ["branding", "powerpoint", "word", "templates", "documents", "presentations"]}
---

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
