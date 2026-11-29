---
name: "rar-cat-agent-skills-returns-refund-case"
description: "Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/returns_refund_case", "rar_sha256": "fee378020df3aa13d05a6870b795aecdd90557a888f7749bf02e12c213bceb95", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.4", "author": "Microsoft", "tags": ["retailer", "returns", "refund", "reverse_commerce", "eligibility", "fraud_signals"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#returns-refund-case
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `returns_refund_case_agent.py` and embedded as the fenced Python below (sha256 fee378020df3aa13…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `returns_refund_case_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#returns-refund-case
  Upstream author: Microsoft
  Upstream version: 1.0.4
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/returns_refund_case',
    "version": '3.0.4',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#returns-refund-case',
        "upstream_version": '1.0.4',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '66bd1bf99f787c08',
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
