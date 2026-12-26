---
name: "rar-cat-agent-skills-sharepoint-site-kit"
description: "Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_site_kit", "rar_sha256": "5a0654ef24aed3c87439ddb0da5004c27f5de95d941d05b99398de0cbb50e7e3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.3.1", "author": "Manuela Pichler", "tags": ["sharepoint", "html", "site_pages", "branding", "landing_page", "list_view", "program_management", "design"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-site-kit/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_site_kit_agent.py` and embedded as the fenced Python below (sha256 5a0654ef24aed3c8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_site_kit_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-site-kit/
  Upstream author: Manuela Pichler
  Upstream version: 1.3.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sharepoint_site_kit',
    "version": '3.3.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/sharepoint-site-kit/',
        "upstream_version": '1.3.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7817f1e60de44bf6',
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
