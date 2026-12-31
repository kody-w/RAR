---
name: "rar-aibast-library-personalized-marketing"
description: "Points to \"Personalized Marketing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/personalized_marketing", "rar_sha256": "96c02db0f68b34122ea45e6c15538137ae823636ebb6b2d1e4c7b6bf39fd0a62", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["marketing", "personalization", "segmentation", "campaigns", "retail"]}
---

Personalized Marketing Agent — Points to "Personalized Marketing Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `personalized_marketing_agent.py` and embedded as the fenced Python below (sha256 96c02db0f68b3412…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `personalized_marketing_agent.py` first:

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
Personalized Marketing Agent — Points to "Personalized Marketing Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Personalized Marketing Agent',
    "description": 'Points to "Personalized Marketing Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Draft privacy-safe customer segment insights, multi-wave campaign plans, personalized content with A/B variants, automation workflows, revenue projections, and executive briefs for human review.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PersonalizedMarketing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
