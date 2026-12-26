---
name: "rar-cat-agent-skills-global-greenwashing-claim-auditor"
description: "Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/global_greenwashing_claim_auditor", "rar_sha256": "1478e29d985a4c020a992e226c3897a298c5b591c0a2477f12532308d43ab58a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Chris Garty", "tags": ["greenwashing", "environmental_claims", "sustainability", "compliance", "canada", "european_union", "united_kingdom", "documents"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/global_greenwashing_claim_auditor`. The original RAPP
agent is preserved byte-for-byte in `global_greenwashing_claim_auditor_agent.py` and in the RCI capsule.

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
