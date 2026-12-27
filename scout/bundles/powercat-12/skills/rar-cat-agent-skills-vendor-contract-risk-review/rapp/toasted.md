---
name: "rar-cat-agent-skills-vendor-contract-risk-review"
description: "First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/vendor_contract_risk_review", "rar_sha256": "6ed753358caccedbfff3d12f1dd5b53ba2ec19e3b9ca6b6687fa1993a87d26ff", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Tim Karlsson", "tags": ["contracts", "legal", "procurement", "risk", "vendor_management", "review"]}
---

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
