---
name: "rar-cat-agent-skills-returns-refund-case"
description: "Points to \"Returns & Refund Case\" in \"CAT Agent Skills\" and doesn't do it itself: Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/returns_refund_case", "rar_sha256": "a8c36a7224009c41f4694092f54698805d7c2502b83b9d8eb2b3d2db6fdf7ad9", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.6", "author": "Microsoft", "tags": ["retailer", "returns", "refund", "reverse_commerce", "eligibility", "fraud_signals"]}
---

Returns & Refund Case — Points to "Returns & Refund Case" in "CAT Agent Skills" and doesn't do it itself: Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `returns_refund_case_agent.py` and embedded as the fenced Python below (sha256 a8c36a7224009c41…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `returns_refund_case_agent.py` first:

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
Returns & Refund Case — Points to "Returns & Refund Case" in "CAT Agent Skills" and doesn't do it itself: Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.6',
    "display_name": 'Returns & Refund Case',
    "description": 'Points to "Returns & Refund Case" in "CAT Agent Skills" and doesn\'t do it itself: Consistent, policy-cited return decisions with a complete case packet on first touch: classify the return reason, validate eligibility deterministically with the policy clause cited, surface fraud signals without adjudicating them, and draft the recommendation and case packet.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ReturnsRefundCase().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
