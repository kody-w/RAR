---
name: "rar-cat-agent-skills-engagement-closeout-knowledge-harvest"
description: "Reusable knowledge from a finished engagement without leaking client confidences: assemble the final deliverables, decision log and retrospective, score reusable assets, cluster lessons learned, hold anything that fails the confidentiality gate and draft a sanitised knowledge record for practice review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_closeout_knowledge_harvest", "rar_sha256": "f01d0cff72f477db065bf82d7d2bda53e4a47c1582272b60a47674483ddf5038", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.6", "author": "Microsoft", "tags": ["professional_services", "closeout", "knowledge_management", "lessons_learned", "reuse", "confidentiality"]}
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
