---
name: "rar-aibast-library-underwriting-support"
description: "Points to \"Underwriting Support Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/underwriting_support", "rar_sha256": "ef5a0b3ba3bee84a74c2583d4ad4a2b771a4a44d0857579f913871156f006c87", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["underwriting", "insurance", "risk", "pricing", "guidelines", "financial_services"]}
---

Underwriting Support Agent — Points to "Underwriting Support Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/underwriting_support_stack/underwriting_support_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `underwriting_support_agent.py` and embedded as the fenced Python below (sha256 ef5a0b3ba3bee84a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `underwriting_support_agent.py` first:

```bash
python3 underwriting_support_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 underwriting_support_agent.py   # or on stdin
python3 underwriting_support_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/underwriting_support_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/underwriting_support_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/underwriting_support/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Underwriting Support Agent — Points to "Underwriting Support Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/underwriting_support_stack/underwriting_support_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/underwriting_support',
    "version": '3.0.1',
    "display_name": 'Underwriting Support Agent',
    "description": 'Points to "Underwriting Support Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance.',
    "author": 'AIBAST',
    "tags": ['underwriting', 'insurance', 'risk', 'pricing', 'guidelines', 'financial_services'],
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
        "upstream_slug": 'underwriting-support',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/underwriting_support_stack/underwriting_support_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'c9c83db57bdcd5da',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/underwriting_support_stack/underwriting_support_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.75, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:risk', 'word:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class UnderwritingSupport(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'UnderwritingSupport'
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
    print(UnderwritingSupport().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
