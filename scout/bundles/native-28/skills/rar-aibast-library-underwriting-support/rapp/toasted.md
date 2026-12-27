---
name: "rar-aibast-library-underwriting-support"
description: "Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/underwriting_support", "rar_sha256": "a9bfda2e9b660ef4a97ebcbc2be38db931e58ace50afb341482bd1d2f00e7b1f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["underwriting", "insurance", "risk", "pricing", "guidelines", "financial_services"]}
---

Underwriting Support Agent — Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `underwriting_support_agent.py` and embedded as the fenced Python below (sha256 a9bfda2e9b660ef4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `underwriting_support_agent.py` first:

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
Underwriting Support Agent — Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Underwriting Support Agent',
    "description": 'Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(UnderwritingSupport().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
