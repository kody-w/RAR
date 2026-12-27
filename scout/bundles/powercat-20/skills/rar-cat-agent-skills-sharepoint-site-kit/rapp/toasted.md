---
name: "rar-cat-agent-skills-sharepoint-site-kit"
description: "Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_site_kit", "rar_sha256": "5a0654ef24aed3c87439ddb0da5004c27f5de95d941d05b99398de0cbb50e7e3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.3.1", "author": "Manuela Pichler", "tags": ["sharepoint", "html", "site_pages", "branding", "landing_page", "list_view", "program_management", "design"]}
---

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
