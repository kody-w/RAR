---
name: "rar-cat-agent-skills-deliverable-review-quality-gate"
description: "A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/deliverable_review_quality_gate", "rar_sha256": "86c63d347336741c8b851f89ed96485dcbf28aa0e6301bcf229973bdac0d62db", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.9", "author": "Microsoft", "tags": ["professional_services", "quality_review", "deliverable", "qrm", "evidence", "release_gate"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#deliverable-review-quality-gate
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deliverable_review_quality_gate_agent.py` and embedded as the fenced Python below (sha256 86c63d347336741c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deliverable_review_quality_gate_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#deliverable-review-quality-gate
  Upstream author: Microsoft
  Upstream version: 1.0.9
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/deliverable_review_quality_gate',
    "version": '3.0.9',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#deliverable-review-quality-gate',
        "upstream_version": '1.0.9',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e297f6a024c450c9',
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
