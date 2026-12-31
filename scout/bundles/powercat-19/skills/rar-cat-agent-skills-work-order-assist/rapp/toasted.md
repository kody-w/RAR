---
name: "rar-cat-agent-skills-work-order-assist"
description: "Points to \"Work Order Assistant\" in \"CAT Agent Skills\" and doesn't do it itself: Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_order_assist", "rar_sha256": "42f1e5a651bd6e3f7d03f42913b2c65e8085ba3635558e07cf9427a95145236c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "6.0.3", "author": "Microsoft", "tags": ["maintenance", "work_order", "cmms", "sop", "parts", "storeroom"]}
---

Work Order Assistant — Points to "Work Order Assistant" in "CAT Agent Skills" and doesn't do it itself: Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_order_assist_agent.py` and embedded as the fenced Python below (sha256 42f1e5a651bd6e3f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_order_assist_agent.py` first:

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
Work Order Assistant — Points to "Work Order Assistant" in "CAT Agent Skills" and doesn't do it itself: Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '6.0.3',
    "display_name": 'Work Order Assistant',
    "description": 'Points to "Work Order Assistant" in "CAT Agent Skills" and doesn\'t do it itself: Everything a technician or planner needs for a work order in one place: asset context, the relevant SOPs and OEM manuals, the most similar past jobs ranked, a parts-readiness check against the storeroom and supersession table, and clean drafted notes with the next best action.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(WorkOrderAssist().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
