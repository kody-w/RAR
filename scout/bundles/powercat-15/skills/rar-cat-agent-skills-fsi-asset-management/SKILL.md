---
name: "rar-cat-agent-skills-fsi-asset-management"
description: "RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_asset_management", "rar_sha256": "b12274990e3ecbaa522cd4cfd2a2e0f4ab7b72826b41e66600f63f5671110308", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.1", "author": "Microsoft", "tags": ["financial_services", "asset_management", "rfp", "ddq", "investment_commentary"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#fsi-asset-management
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_asset_management_agent.py` and embedded as the fenced Python below (sha256 b12274990e3ecbaa…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_asset_management_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#fsi-asset-management
  Upstream author: Microsoft
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/fsi_asset_management',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#fsi-asset-management',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '0c9956c018340e5a',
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
