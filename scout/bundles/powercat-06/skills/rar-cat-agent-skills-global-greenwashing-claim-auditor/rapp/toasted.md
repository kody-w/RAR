---
name: "rar-cat-agent-skills-global-greenwashing-claim-auditor"
description: "Points to \"Global Greenwashing Claim Auditor\" in \"CAT Agent Skills\" and doesn't do it itself: Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/global_greenwashing_claim_auditor", "rar_sha256": "8b970131806fe9b5e1fef1739f6aabbeeef46f5c4fb59d0bd78a71d3eea83c8d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Chris Garty", "tags": ["greenwashing", "environmental_claims", "sustainability", "compliance", "canada", "european_union", "united_kingdom", "documents"]}
---

Global Greenwashing Claim Auditor — Points to "Global Greenwashing Claim Auditor" in "CAT Agent Skills" and doesn't do it itself: Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/global-greenwashing-claim-auditor/
  Upstream author: Chris Garty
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `global_greenwashing_claim_auditor_agent.py` and embedded as the fenced Python below (sha256 8b970131806fe9b5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `global_greenwashing_claim_auditor_agent.py` first:

```bash
python3 global_greenwashing_claim_auditor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 global_greenwashing_claim_auditor_agent.py   # or on stdin
python3 global_greenwashing_claim_auditor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/global_greenwashing_claim_auditor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/global_greenwashing_claim_auditor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/global_greenwashing_claim_auditor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Global Greenwashing Claim Auditor — Points to "Global Greenwashing Claim Auditor" in "CAT Agent Skills" and doesn't do it itself: Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/global-greenwashing-claim-auditor/
  Upstream author: Chris Garty
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/global_greenwashing_claim_auditor',
    "version": '3.0.4',
    "display_name": 'Global Greenwashing Claim Auditor',
    "description": 'Points to "Global Greenwashing Claim Auditor" in "CAT Agent Skills" and doesn\'t do it itself: Audit environmental claims in CSV, XLSX, DOCX, PPTX, conversational text, and public websites with separate ANY, CA, EU, and UK findings.',
    "author": 'Chris Garty',
    "tags": ['greenwashing', 'environmental_claims', 'sustainability', 'compliance', 'canada', 'european_union', 'united_kingdom', 'documents'],
    "category": 'productivity',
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
        "upstream_slug": 'global-greenwashing-claim-auditor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/global-greenwashing-claim-auditor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1c3ff6e802935603',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.6, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:audit'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class GlobalGreenwashingClaimAuditor(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GlobalGreenwashingClaimAuditor'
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
    print(GlobalGreenwashingClaimAuditor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
