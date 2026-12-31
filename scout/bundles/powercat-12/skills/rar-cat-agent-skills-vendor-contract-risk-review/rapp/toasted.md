---
name: "rar-cat-agent-skills-vendor-contract-risk-review"
description: "Points to \"Vendor Contract Risk Review\" in \"CAT Agent Skills\" and doesn't do it itself: First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/vendor_contract_risk_review", "rar_sha256": "85441ae0d6ad2d95b8297289cca148d5970c59fd18197cae3ef1f5ef9643784e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Tim Karlsson", "tags": ["contracts", "legal", "procurement", "risk", "vendor_management", "review"]}
---

Vendor Contract Risk Review — Points to "Vendor Contract Risk Review" in "CAT Agent Skills" and doesn't do it itself: First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `vendor_contract_risk_review_agent.py` and embedded as the fenced Python below (sha256 85441ae0d6ad2d95…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `vendor_contract_risk_review_agent.py` first:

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
Vendor Contract Risk Review — Points to "Vendor Contract Risk Review" in "CAT Agent Skills" and doesn't do it itself: First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Vendor Contract Risk Review',
    "description": 'Points to "Vendor Contract Risk Review" in "CAT Agent Skills" and doesn\'t do it itself: First-pass review of a vendor contract or SOW for the clauses that commonly cause problems (auto-renewal, liability caps, termination, IP ownership), flagged by risk level to prepare for legal review, not replace it.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(VendorContractRiskReview().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
