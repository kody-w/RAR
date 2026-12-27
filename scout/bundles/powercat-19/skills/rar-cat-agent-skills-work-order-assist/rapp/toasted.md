---
name: "rar-cat-agent-skills-work-order-assist"
description: "Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_order_assist", "rar_sha256": "1b547105680577d5e67c7219b9c0024fdc63737fce58f32baae64805950c7e38", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "6.0.2", "author": "Microsoft", "tags": ["maintenance", "work_order", "cmms", "sop", "parts", "storeroom"]}
---

Work Order Assistant — Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-order-assist/
  Upstream author: Microsoft
  Upstream version: 4.0.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_order_assist_agent.py` and embedded as the fenced Python below (sha256 1b547105680577d5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_order_assist_agent.py` first:

```bash
python3 work_order_assist_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 work_order_assist_agent.py   # or on stdin
python3 work_order_assist_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/work_order_assist_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/work_order_assist_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/work_order_assist/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Work Order Assistant — Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-order-assist/
  Upstream author: Microsoft
  Upstream version: 4.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_order_assist',
    "version": '6.0.2',
    "display_name": 'Work Order Assistant',
    "description": 'Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action.',
    "author": 'Microsoft',
    "tags": ['maintenance', 'work_order', 'cmms', 'sop', 'parts', 'storeroom'],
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
        "upstream_slug": 'work-order-assist',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/work-order-assist/',
        "upstream_version": '4.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4e631183008e87e1',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class WorkOrderAssist(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkOrderAssist'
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
    print(WorkOrderAssist().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
