---
name: "rar-cat-agent-skills-engagement-closeout-knowledge-harvest"
description: "Points to \"Closeout Knowledge Harvest\" in \"CAT Agent Skills\" and doesn't do it itself: Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_closeout_knowledge_harvest", "rar_sha256": "123c088b97cfdc38d8cdf3b14d7a0350b71e1dd649890be361dab2a7b437af58", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.7", "author": "Microsoft", "tags": ["professional_services", "closeout", "knowledge_management", "lessons_learned", "reuse", "confidentiality"]}
---

Closeout Knowledge Harvest — Points to "Closeout Knowledge Harvest" in "CAT Agent Skills" and doesn't do it itself: Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_closeout_knowledge_harvest_agent.py` and embedded as the fenced Python below (sha256 123c088b97cfdc38…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_closeout_knowledge_harvest_agent.py` first:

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
Closeout Knowledge Harvest — Points to "Closeout Knowledge Harvest" in "CAT Agent Skills" and doesn't do it itself: Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.7',
    "display_name": 'Closeout Knowledge Harvest',
    "description": 'Points to "Closeout Knowledge Harvest" in "CAT Agent Skills" and doesn\'t do it itself: Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(EngagementCloseoutKnowledgeHarvest().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
