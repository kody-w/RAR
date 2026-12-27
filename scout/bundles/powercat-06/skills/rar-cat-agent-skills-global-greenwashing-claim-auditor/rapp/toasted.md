---
name: "rar-cat-agent-skills-global-greenwashing-claim-auditor"
description: "Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/global_greenwashing_claim_auditor", "rar_sha256": "1478e29d985a4c020a992e226c3897a298c5b591c0a2477f12532308d43ab58a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Chris Garty", "tags": ["greenwashing", "environmental_claims", "sustainability", "compliance", "canada", "european_union", "united_kingdom", "documents"]}
---

Global Greenwashing Claim Auditor — Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/global-greenwashing-claim-auditor/
  Upstream author: Chris Garty
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `global_greenwashing_claim_auditor_agent.py` and embedded as the fenced Python below (sha256 1478e29d985a4c02…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `global_greenwashing_claim_auditor_agent.py` first:

```bash
python3 global_greenwashing_claim_auditor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 global_greenwashing_claim_auditor_agent.py   # or on stdin
python3 global_greenwashing_claim_auditor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/global_greenwashing_claim_auditor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/global_greenwashing_claim_auditor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/global_greenwashing_claim_auditor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Global Greenwashing Claim Auditor — Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/global-greenwashing-claim-auditor/
  Upstream author: Chris Garty
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/global_greenwashing_claim_auditor',
    "version": '3.0.3',
    "display_name": 'Global Greenwashing Claim Auditor',
    "description": 'Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings.',
    "author": 'Chris Garty',
    "tags": ['greenwashing', 'environmental_claims', 'sustainability', 'compliance', 'canada', 'european_union', 'united_kingdom', 'documents'],
    "category": 'productivity',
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
        "upstream_slug": 'global-greenwashing-claim-auditor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/global-greenwashing-claim-auditor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1c3ff6e802935603',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.6, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:audit'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class GlobalGreenwashingClaimAuditor(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GlobalGreenwashingClaimAuditor'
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
    print(GlobalGreenwashingClaimAuditor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
