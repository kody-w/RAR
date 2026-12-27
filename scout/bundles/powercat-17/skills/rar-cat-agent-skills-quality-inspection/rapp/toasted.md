---
name: "rar-cat-agent-skills-quality-inspection"
description: "Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/quality_inspection", "rar_sha256": "debcd68567e84bd57ada06ee1cd2478fa0ad64b09ace2640d035f1f9076de34f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "5.1.2", "author": "Microsoft", "tags": ["quality", "inspection", "ncr", "nonconformance", "tolerance", "mrb"]}
---

Quality Inspection & Nonconformance — Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/quality-inspection/
  Upstream author: Microsoft
  Upstream version: 3.1.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `quality_inspection_agent.py` and embedded as the fenced Python below (sha256 debcd68567e84bd5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `quality_inspection_agent.py` first:

```bash
python3 quality_inspection_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 quality_inspection_agent.py   # or on stdin
python3 quality_inspection_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/quality_inspection_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/quality_inspection_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/quality_inspection/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Quality Inspection & Nonconformance — Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/quality-inspection/
  Upstream author: Microsoft
  Upstream version: 3.1.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/quality_inspection',
    "version": '5.1.2',
    "display_name": 'Quality Inspection & Nonconformance',
    "description": 'Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec.',
    "author": 'Microsoft',
    "tags": ['quality', 'inspection', 'ncr', 'nonconformance', 'tolerance', 'mrb'],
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
        "upstream_slug": 'quality-inspection',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/quality-inspection/',
        "upstream_version": '3.1.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '97cf5b41972462ce',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.429, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:quality', 'word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class QualityInspection(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'QualityInspection'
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
    print(QualityInspection().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
