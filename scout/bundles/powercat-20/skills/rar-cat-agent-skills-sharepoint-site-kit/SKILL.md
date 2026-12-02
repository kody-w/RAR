---
name: "rar-cat-agent-skills-sharepoint-site-kit"
description: "Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_site_kit", "rar_sha256": "2bf5842773e984109d376ae54e49fe78dc007e6284205a9b0b8b83fb11b3d8af", "source_kind": "rar-agent", "source_commit": "060b4f6fb65a5f7efa0ea8ab78b05bb9c6f6cabf", "version": "3.3.0", "author": "Manuela Pichler", "tags": ["sharepoint", "html", "site_pages", "branding", "landing_page", "list_view", "program_management", "design"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/sharepoint_site_kit`. The original RAPP
agent is preserved byte-for-byte in `sharepoint_site_kit_agent.py` and in the RCI capsule.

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

SharePoint Site Kit — Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#sharepoint-site-kit
  Upstream author: Manuela Pichler
  Upstream version: 1.3.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_site_kit_agent.py` and embedded as the fenced Python below (sha256 2bf5842773e98410…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_site_kit_agent.py` first:

```bash
python3 sharepoint_site_kit_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sharepoint_site_kit_agent.py   # or on stdin
python3 sharepoint_site_kit_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sharepoint_site_kit_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sharepoint_site_kit_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sharepoint_site_kit/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
SharePoint Site Kit — Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#sharepoint-site-kit
  Upstream author: Manuela Pichler
  Upstream version: 1.3.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sharepoint_site_kit',
    "version": '3.3.0',
    "display_name": 'SharePoint Site Kit',
    "description": 'Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep.',
    "author": 'Manuela Pichler',
    "tags": ['sharepoint', 'html', 'site_pages', 'branding', 'landing_page', 'list_view', 'program_management', 'design'],
    "category": 'integrations',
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
        "upstream_slug": 'sharepoint-site-kit',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#sharepoint-site-kit',
        "upstream_version": '1.3.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8d034a4c4b1b60db',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.75, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design', 'word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class SharepointSiteKit(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SharepointSiteKit'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(SharepointSiteKit().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
