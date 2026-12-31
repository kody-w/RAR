---
name: "rar-cat-agent-skills-deliverable-review-quality-gate"
description: "Points to \"Deliverable Quality Gate\" in \"CAT Agent Skills\" and doesn't do it itself: A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/deliverable_review_quality_gate", "rar_sha256": "6e85e09f51e1a811b3a7f52f956cc8c00098d8bdc85ef704aa4a182e5ecf586a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.11", "author": "Microsoft", "tags": ["professional_services", "quality_review", "deliverable", "qrm", "evidence", "release_gate"]}
---

Deliverable Quality Gate — Points to "Deliverable Quality Gate" in "CAT Agent Skills" and doesn't do it itself: A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deliverable_review_quality_gate_agent.py` and embedded as the fenced Python below (sha256 6e85e09f51e1a811…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deliverable_review_quality_gate_agent.py` first:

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
Deliverable Quality Gate — Points to "Deliverable Quality Gate" in "CAT Agent Skills" and doesn't do it itself: A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm's quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.11',
    "display_name": 'Deliverable Quality Gate',
    "description": 'Points to "Deliverable Quality Gate" in "CAT Agent Skills" and doesn\'t do it itself: A cited partner review packet before a deliverable goes to the client: map each assertion to the support pack, run the firm\'s quality-gate criteria and required-language checks, rank the findings by severity and list every release blocker.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(DeliverableReviewQualityGate().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
