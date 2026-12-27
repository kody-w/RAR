---
name: "rar-aibast-library-warranty-registration"
description: "Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/warranty_registration", "rar_sha256": "69862ebeb7541ba96c111153f2d6704d5e06d2055583bff20a5d2c7469ef3097", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["manufacturing", "warranty", "product_registration", "dealer_service", "aftermarket"]}
---

Warranty and Registration Agent — Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/warranty_registration_stack/warranty_registration_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `warranty_registration_agent.py` and embedded as the fenced Python below (sha256 69862ebeb7541ba9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `warranty_registration_agent.py` first:

```bash
python3 warranty_registration_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 warranty_registration_agent.py   # or on stdin
python3 warranty_registration_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/warranty_registration_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/warranty_registration_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/warranty_registration/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Warranty and Registration Agent — Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/warranty_registration_stack/warranty_registration_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/warranty_registration',
    "version": '3.0.0',
    "display_name": 'Warranty and Registration Agent',
    "description": 'Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window.',
    "author": 'AIBAST',
    "tags": ['manufacturing', 'warranty', 'product_registration', 'dealer_service', 'aftermarket'],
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
        "upstream_slug": 'warranty-registration',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/warranty_registration_stack/warranty_registration_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '0934b5630ec5a795',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/warranty_registration_stack/warranty_registration_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:check', 'word:validate'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class WarrantyRegistration(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WarrantyRegistration'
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
    print(WarrantyRegistration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
