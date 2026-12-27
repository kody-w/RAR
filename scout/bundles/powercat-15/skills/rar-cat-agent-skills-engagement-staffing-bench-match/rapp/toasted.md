---
name: "rar-cat-agent-skills-engagement-staffing-bench-match"
description: "A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_staffing_bench_match", "rar_sha256": "251427ef9ff8794c1af47c781db7447464afae6f257c2e2b34acca31d5133587", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.15", "author": "Microsoft", "tags": ["professional_services", "staffing", "resource_management", "bench", "independence", "conflicts"]}
---

Staffing & Bench Match — A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_staffing_bench_match_agent.py` and embedded as the fenced Python below (sha256 251427ef9ff8794c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_staffing_bench_match_agent.py` first:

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
Staffing & Bench Match — A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.1.15',
    "display_name": 'Staffing & Bench Match',
    "description": 'A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(EngagementStaffingBenchMatch().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
