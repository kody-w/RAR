---
name: "rar-cat-agent-skills-fsi-asset-management"
description: "RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_asset_management", "rar_sha256": "6fa476c6b94ad76ea5039be8d7b45080feaf0c97ba8bae71fa421872523e815a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Microsoft", "tags": ["financial_services", "asset_management", "rfp", "ddq", "investment_commentary"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/fsi_asset_management`. The original RAPP
agent is preserved byte-for-byte in `fsi_asset_management_agent.py` and in the RCI capsule.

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
