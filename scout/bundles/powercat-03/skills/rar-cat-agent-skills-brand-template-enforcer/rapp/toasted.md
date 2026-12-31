---
name: "rar-cat-agent-skills-brand-template-enforcer"
description: "Points to \"Brand Template Enforcer\" in \"CAT Agent Skills\" and doesn't do it itself: Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/brand_template_enforcer", "rar_sha256": "314af61aa7bc910510dcc272dac9edc2404fcbd33cad9a80a039560ded500136", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.4", "author": "Doug Bellingeri", "tags": ["branding", "powerpoint", "word", "templates", "documents", "presentations"]}
---

Brand Template Enforcer — Points to "Brand Template Enforcer" in "CAT Agent Skills" and doesn't do it itself: Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `brand_template_enforcer_agent.py` and embedded as the fenced Python below (sha256 314af61aa7bc9105…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `brand_template_enforcer_agent.py` first:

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
Brand Template Enforcer — Points to "Brand Template Enforcer" in "CAT Agent Skills" and doesn't do it itself: Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.2.4',
    "display_name": 'Brand Template Enforcer',
    "description": 'Points to "Brand Template Enforcer" in "CAT Agent Skills" and doesn\'t do it itself: Ensure every generated PowerPoint deck or Word document starts from the correct bundled or SharePoint-hosted brand template.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
