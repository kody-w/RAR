---
name: "rar-cat-agent-skills-returns-refund-case"
description: "Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/returns_refund_case", "rar_sha256": "78afbcd94aea44309ee8937787dc4b8a8b4f6cdaa163fde7203d6cce292e839c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.5", "author": "Microsoft", "tags": ["retailer", "returns", "refund", "reverse_commerce", "eligibility", "fraud_signals"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/returns_refund_case`. The original RAPP
agent is preserved byte-for-byte in `returns_refund_case_agent.py` and in the RCI capsule.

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
