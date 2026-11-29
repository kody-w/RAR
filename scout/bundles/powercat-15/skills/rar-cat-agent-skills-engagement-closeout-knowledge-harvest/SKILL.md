---
name: "rar-cat-agent-skills-engagement-closeout-knowledge-harvest"
description: "Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_closeout_knowledge_harvest", "rar_sha256": "7672d9f5d72f69b82ee44ad6d64b156058b08902d4588f4c0ffaab23dc143938", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.5", "author": "Microsoft", "tags": ["professional_services", "closeout", "knowledge_management", "lessons_learned", "reuse", "confidentiality"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/engagement_closeout_knowledge_harvest`. The original RAPP
agent is preserved byte-for-byte in `engagement_closeout_knowledge_harvest_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#engagement-closeout-knowledge-harvest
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_closeout_knowledge_harvest_agent.py` and embedded as the fenced Python below (sha256 7672d9f5d72f69b8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_closeout_knowledge_harvest_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#engagement-closeout-knowledge-harvest
  Upstream author: Microsoft
  Upstream version: 1.0.5
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/engagement_closeout_knowledge_harvest',
    "version": '3.0.5',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#engagement-closeout-knowledge-harvest',
        "upstream_version": '1.0.5',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a42387aeddf6e9e6',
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
