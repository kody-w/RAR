---
name: "rar-cat-agent-skills-quality-inspection"
description: "Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/quality_inspection", "rar_sha256": "03fc93e8ddb40eae8434a85b5e851f8ab672b7e89e41eff1bee14979cf9dfc54", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "5.1.1", "author": "Microsoft", "tags": ["quality", "inspection", "ncr", "nonconformance", "tolerance", "mrb"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#quality-inspection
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `quality_inspection_agent.py` and embedded as the fenced Python below (sha256 03fc93e8ddb40eae…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `quality_inspection_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#quality-inspection
  Upstream author: Microsoft
  Upstream version: 3.1.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/quality_inspection',
    "version": '5.1.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#quality-inspection',
        "upstream_version": '3.1.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4b8683ed632fcc72',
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
