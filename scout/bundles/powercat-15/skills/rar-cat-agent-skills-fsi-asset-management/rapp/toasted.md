---
name: "rar-cat-agent-skills-fsi-asset-management"
description: "Points to \"Asset Management\" in \"CAT Agent Skills\" and doesn't do it itself: RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_asset_management", "rar_sha256": "3645237bb4bb11921707d20488fc752c8e6e22d5b8ce967b199a0f54081d4a6e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.3", "author": "Microsoft", "tags": ["financial_services", "asset_management", "rfp", "ddq", "investment_commentary"]}
---

Asset Management — Points to "Asset Management" in "CAT Agent Skills" and doesn't do it itself: RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_asset_management_agent.py` and embedded as the fenced Python below (sha256 3645237bb4bb1192…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_asset_management_agent.py` first:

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
Asset Management — Points to "Asset Management" in "CAT Agent Skills" and doesn't do it itself: RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.3',
    "display_name": 'Asset Management',
    "description": 'Points to "Asset Management" in "CAT Agent Skills" and doesn\'t do it itself: RFP and DDQ drafting, investment commentary, research briefs, peer product comparisons, client review prep, and consultant database refreshes for institutional asset managers.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(FsiAssetManagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
