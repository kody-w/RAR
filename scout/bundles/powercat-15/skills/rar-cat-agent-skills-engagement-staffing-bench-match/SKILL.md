---
name: "rar-cat-agent-skills-engagement-staffing-bench-match"
description: "A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_staffing_bench_match", "rar_sha256": "afdd2e1acc2f0b8907d6cbb7e9c2cc474292e7e4ce4133369cc914a34c22233d", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.1.14", "author": "Microsoft", "tags": ["professional_services", "staffing", "resource_management", "bench", "independence", "conflicts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/engagement_staffing_bench_match`. The original RAPP
agent is preserved byte-for-byte in `engagement_staffing_bench_match_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#engagement-staffing-bench-match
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_staffing_bench_match_agent.py` and embedded as the fenced Python below (sha256 afdd2e1acc2f0b89…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_staffing_bench_match_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#engagement-staffing-bench-match
  Upstream author: Microsoft
  Upstream version: 1.1.14
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/engagement_staffing_bench_match',
    "version": '3.1.14',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#engagement-staffing-bench-match',
        "upstream_version": '1.1.14',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '00170242168740c8',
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
