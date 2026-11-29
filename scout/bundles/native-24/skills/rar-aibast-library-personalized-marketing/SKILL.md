---
name: "rar-aibast-library-personalized-marketing"
description: "Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/personalized_marketing", "rar_sha256": "67b317ba448465845fae96c91a244c37f3c1937bf5f8622526317720b179f20d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["marketing", "personalization", "segmentation", "campaigns", "retail"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/personalized_marketing`. The original RAPP
agent is preserved byte-for-byte in `personalized_marketing_agent.py` and in the RCI capsule.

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

Personalized Marketing Agent — Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/personalized_marketing_stack/personalized_marketing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `personalized_marketing_agent.py` and embedded as the fenced Python below (sha256 67b317ba44846584…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `personalized_marketing_agent.py` first:

```bash
python3 personalized_marketing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 personalized_marketing_agent.py   # or on stdin
python3 personalized_marketing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/personalized_marketing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/personalized_marketing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/personalized_marketing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Personalized Marketing Agent — Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/personalized_marketing_stack/personalized_marketing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/personalized_marketing',
    "version": '3.0.0',
    "display_name": 'Personalized Marketing Agent',
    "description": 'Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review.',
    "author": 'AIBAST',
    "tags": ['marketing', 'personalization', 'segmentation', 'campaigns', 'retail'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'personalized-marketing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/personalized_marketing_stack/personalized_marketing_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '6e6c535bafc5e2c6',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/personalized_marketing_stack/personalized_marketing_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PersonalizedMarketing(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PersonalizedMarketing'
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
    print(PersonalizedMarketing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
