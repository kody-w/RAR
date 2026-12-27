---
name: "rar-cat-agent-skills-deliverable-review-quality-gate"
description: "A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/deliverable_review_quality_gate", "rar_sha256": "b26ba40afa019a86a540ad745e55d4ec7a09f3c479a9743d70e609f8e9798aec", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.10", "author": "Microsoft", "tags": ["professional_services", "quality_review", "deliverable", "qrm", "evidence", "release_gate"]}
---

Deliverable Quality Gate — A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/deliverable-review-quality-gate/
  Upstream author: Microsoft
  Upstream version: 1.0.9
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deliverable_review_quality_gate_agent.py` and embedded as the fenced Python below (sha256 b26ba40afa019a86…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deliverable_review_quality_gate_agent.py` first:

```bash
python3 deliverable_review_quality_gate_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deliverable_review_quality_gate_agent.py   # or on stdin
python3 deliverable_review_quality_gate_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/deliverable_review_quality_gate_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deliverable_review_quality_gate_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/deliverable_review_quality_gate/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deliverable Quality Gate — A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/deliverable-review-quality-gate/
  Upstream author: Microsoft
  Upstream version: 1.0.9
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/deliverable_review_quality_gate',
    "version": '3.0.10',
    "display_name": 'Deliverable Quality Gate',
    "description": "A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker.",
    "author": 'Microsoft',
    "tags": ['professional_services', 'quality_review', 'deliverable', 'qrm', 'evidence', 'release_gate'],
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
        "upstream_slug": 'deliverable-review-quality-gate',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/deliverable-review-quality-gate/',
        "upstream_version": '1.0.9',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '54ed57ca4bf18382',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class DeliverableReviewQualityGate(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DeliverableReviewQualityGate'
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
    print(DeliverableReviewQualityGate().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
