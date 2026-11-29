---
name: "rar-cat-agent-skills-work-order-assist"
description: "Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_order_assist", "rar_sha256": "2958936c1579ed3672e0dbd00ef3791d17f6ba027ff6453069f3b9c888b11843", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "6.0.1", "author": "Microsoft", "tags": ["maintenance", "work_order", "cmms", "sop", "parts", "storeroom"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#work-order-assist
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_order_assist_agent.py` and embedded as the fenced Python below (sha256 2958936c1579ed36…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_order_assist_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#work-order-assist
  Upstream author: Microsoft
  Upstream version: 4.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_order_assist',
    "version": '6.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#work-order-assist',
        "upstream_version": '4.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2392558b55dbbe03',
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
