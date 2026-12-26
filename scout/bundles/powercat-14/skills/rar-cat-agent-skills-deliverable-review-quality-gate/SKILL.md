---
name: "rar-cat-agent-skills-deliverable-review-quality-gate"
description: "A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/deliverable_review_quality_gate", "rar_sha256": "b26ba40afa019a86a540ad745e55d4ec7a09f3c479a9743d70e609f8e9798aec", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.10", "author": "Microsoft", "tags": ["professional_services", "quality_review", "deliverable", "qrm", "evidence", "release_gate"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/deliverable_review_quality_gate`. The original RAPP
agent is preserved byte-for-byte in `deliverable_review_quality_gate_agent.py` and in the RCI capsule.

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
