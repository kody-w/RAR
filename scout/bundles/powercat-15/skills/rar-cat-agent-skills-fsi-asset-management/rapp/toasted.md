---
name: "rar-cat-agent-skills-fsi-asset-management"
description: "RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_asset_management", "rar_sha256": "6fa476c6b94ad76ea5039be8d7b45080feaf0c97ba8bae71fa421872523e815a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Microsoft", "tags": ["financial_services", "asset_management", "rfp", "ddq", "investment_commentary"]}
---

Asset Management — RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/fsi-asset-management/
  Upstream author: Microsoft
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_asset_management_agent.py` and embedded as the fenced Python below (sha256 6fa476c6b94ad76e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_asset_management_agent.py` first:

```bash
python3 fsi_asset_management_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fsi_asset_management_agent.py   # or on stdin
python3 fsi_asset_management_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/fsi_asset_management_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fsi_asset_management_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/fsi_asset_management/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Asset Management — RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/fsi-asset-management/
  Upstream author: Microsoft
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/fsi_asset_management',
    "version": '3.0.2',
    "display_name": 'Asset Management',
    "description": 'RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers.',
    "author": 'Microsoft',
    "tags": ['financial_services', 'asset_management', 'rfp', 'ddq', 'investment_commentary'],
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
        "upstream_slug": 'fsi-asset-management',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/fsi-asset-management/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '3e48e0a9af4f3175',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FsiAssetManagement(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FsiAssetManagement'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(FsiAssetManagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
