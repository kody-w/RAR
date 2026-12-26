---
name: "rar-cat-agent-skills-quality-inspection"
description: "Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/quality_inspection", "rar_sha256": "debcd68567e84bd57ada06ee1cd2478fa0ad64b09ace2640d035f1f9076de34f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "5.1.2", "author": "Microsoft", "tags": ["quality", "inspection", "ncr", "nonconformance", "tolerance", "mrb"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/quality_inspection`. The original RAPP
agent is preserved byte-for-byte in `quality_inspection_agent.py` and in the RCI capsule.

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
