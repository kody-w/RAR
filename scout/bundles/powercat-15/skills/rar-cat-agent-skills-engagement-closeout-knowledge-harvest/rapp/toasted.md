---
name: "rar-cat-agent-skills-engagement-closeout-knowledge-harvest"
description: "Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_closeout_knowledge_harvest", "rar_sha256": "f01d0cff72f477db065bf82d7d2bda53e4a47c1582272b60a47674483ddf5038", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.6", "author": "Microsoft", "tags": ["professional_services", "closeout", "knowledge_management", "lessons_learned", "reuse", "confidentiality"]}
---

Closeout Knowledge Harvest — Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-closeout-knowledge-harvest/
  Upstream author: Microsoft
  Upstream version: 1.0.5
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_closeout_knowledge_harvest_agent.py` and embedded as the fenced Python below (sha256 f01d0cff72f477db…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_closeout_knowledge_harvest_agent.py` first:

```bash
python3 engagement_closeout_knowledge_harvest_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 engagement_closeout_knowledge_harvest_agent.py   # or on stdin
python3 engagement_closeout_knowledge_harvest_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/engagement_closeout_knowledge_harvest_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/engagement_closeout_knowledge_harvest_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/engagement_closeout_knowledge_harvest/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Closeout Knowledge Harvest — Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-closeout-knowledge-harvest/
  Upstream author: Microsoft
  Upstream version: 1.0.5
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/engagement_closeout_knowledge_harvest',
    "version": '3.0.6',
    "display_name": 'Closeout Knowledge Harvest',
    "description": 'Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review.',
    "author": 'Microsoft',
    "tags": ['professional_services', 'closeout', 'knowledge_management', 'lessons_learned', 'reuse', 'confidentiality'],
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
        "upstream_slug": 'engagement-closeout-knowledge-harvest',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/engagement-closeout-knowledge-harvest/',
        "upstream_version": '1.0.5',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'ecd447acf0906c64',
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


class EngagementCloseoutKnowledgeHarvest(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EngagementCloseoutKnowledgeHarvest'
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
    print(EngagementCloseoutKnowledgeHarvest().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
