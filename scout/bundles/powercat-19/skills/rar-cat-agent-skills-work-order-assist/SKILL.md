---
name: "rar-cat-agent-skills-work-order-assist"
description: "Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_order_assist", "rar_sha256": "1b547105680577d5e67c7219b9c0024fdc63737fce58f32baae64805950c7e38", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "6.0.2", "author": "Microsoft", "tags": ["maintenance", "work_order", "cmms", "sop", "parts", "storeroom"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/work_order_assist`. The original RAPP
agent is preserved byte-for-byte in `work_order_assist_agent.py` and in the RCI capsule.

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
