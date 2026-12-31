---
name: "rar-cat-agent-skills-engagement-staffing-bench-match"
description: "Points to \"Staffing & Bench Match\" in \"CAT Agent Skills\" and doesn't do it itself: A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_staffing_bench_match", "rar_sha256": "6b10b8864979bb6cc66d23cb709345840c720861234b88e8ffaf8660b914998e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.16", "author": "Microsoft", "tags": ["professional_services", "staffing", "resource_management", "bench", "independence", "conflicts"]}
---

Staffing & Bench Match — Points to "Staffing & Bench Match" in "CAT Agent Skills" and doesn't do it itself: A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-staffing-bench-match/
  Upstream author: Microsoft
  Upstream version: 1.1.14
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_staffing_bench_match_agent.py` and embedded as the fenced Python below (sha256 6b10b8864979bb6c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_staffing_bench_match_agent.py` first:

```bash
python3 engagement_staffing_bench_match_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 engagement_staffing_bench_match_agent.py   # or on stdin
python3 engagement_staffing_bench_match_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/engagement_staffing_bench_match_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/engagement_staffing_bench_match_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/engagement_staffing_bench_match/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Staffing & Bench Match — Points to "Staffing & Bench Match" in "CAT Agent Skills" and doesn't do it itself: A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-staffing-bench-match/
  Upstream author: Microsoft
  Upstream version: 1.1.14
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/engagement_staffing_bench_match',
    "version": '3.1.16',
    "display_name": 'Staffing & Bench Match',
    "description": 'Points to "Staffing & Bench Match" in "CAT Agent Skills" and doesn\'t do it itself: A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.',
    "author": 'Microsoft',
    "tags": ['professional_services', 'staffing', 'resource_management', 'bench', 'independence', 'conflicts'],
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
        "upstream_slug": 'engagement-staffing-bench-match',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/engagement-staffing-bench-match/',
        "upstream_version": '1.1.14',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'bc2ee613ad2b195a',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EngagementStaffingBenchMatch(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EngagementStaffingBenchMatch'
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
    print(EngagementStaffingBenchMatch().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
