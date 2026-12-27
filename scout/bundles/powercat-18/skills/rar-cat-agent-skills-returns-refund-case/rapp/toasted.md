---
name: "rar-cat-agent-skills-returns-refund-case"
description: "Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/returns_refund_case", "rar_sha256": "78afbcd94aea44309ee8937787dc4b8a8b4f6cdaa163fde7203d6cce292e839c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.5", "author": "Microsoft", "tags": ["retailer", "returns", "refund", "reverse_commerce", "eligibility", "fraud_signals"]}
---

Returns & Refund Case — Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/returns-refund-case/
  Upstream author: Microsoft
  Upstream version: 1.0.4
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `returns_refund_case_agent.py` and embedded as the fenced Python below (sha256 78afbcd94aea4430…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `returns_refund_case_agent.py` first:

```bash
python3 returns_refund_case_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 returns_refund_case_agent.py   # or on stdin
python3 returns_refund_case_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/returns_refund_case_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/returns_refund_case_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/returns_refund_case/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Returns & Refund Case — Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/returns-refund-case/
  Upstream author: Microsoft
  Upstream version: 1.0.4
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/returns_refund_case',
    "version": '3.0.5',
    "display_name": 'Returns & Refund Case',
    "description": 'Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet.',
    "author": 'Microsoft',
    "tags": ['retailer', 'returns', 'refund', 'reverse_commerce', 'eligibility', 'fraud_signals'],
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
        "upstream_slug": 'returns-refund-case',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/returns-refund-case/',
        "upstream_version": '1.0.4',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7303b6714dcbec3d',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:validate'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ReturnsRefundCase(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ReturnsRefundCase'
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
    print(ReturnsRefundCase().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
