---
name: "rar-aibast-library-personalized-marketing"
description: "Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/personalized_marketing", "rar_sha256": "67b317ba448465845fae96c91a244c37f3c1937bf5f8622526317720b179f20d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["marketing", "personalization", "segmentation", "campaigns", "retail"]}
---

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
