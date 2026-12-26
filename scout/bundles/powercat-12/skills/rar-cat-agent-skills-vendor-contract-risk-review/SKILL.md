---
name: "rar-cat-agent-skills-vendor-contract-risk-review"
description: "First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/vendor_contract_risk_review", "rar_sha256": "6ed753358caccedbfff3d12f1dd5b53ba2ec19e3b9ca6b6687fa1993a87d26ff", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Tim Karlsson", "tags": ["contracts", "legal", "procurement", "risk", "vendor_management", "review"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/vendor_contract_risk_review`. The original RAPP
agent is preserved byte-for-byte in `vendor_contract_risk_review_agent.py` and in the RCI capsule.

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

Vendor Contract Risk Review — First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/vendor-contract-risk-review/
  Upstream author: Tim Karlsson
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `vendor_contract_risk_review_agent.py` and embedded as the fenced Python below (sha256 6ed753358caccedb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `vendor_contract_risk_review_agent.py` first:

```bash
python3 vendor_contract_risk_review_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 vendor_contract_risk_review_agent.py   # or on stdin
python3 vendor_contract_risk_review_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/vendor_contract_risk_review_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/vendor_contract_risk_review_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/vendor_contract_risk_review/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Vendor Contract Risk Review — First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/vendor-contract-risk-review/
  Upstream author: Tim Karlsson
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/vendor_contract_risk_review',
    "version": '3.0.3',
    "display_name": 'Vendor Contract Risk Review',
    "description": 'First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it.',
    "author": 'Tim Karlsson',
    "tags": ['contracts', 'legal', 'procurement', 'risk', 'vendor_management', 'review'],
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
        "upstream_slug": 'vendor-contract-risk-review',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/vendor-contract-risk-review/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c80425b80d144771',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:review', 'tag:risk', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class VendorContractRiskReview(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'VendorContractRiskReview'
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
    print(VendorContractRiskReview().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
