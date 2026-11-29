---
name: "rar-aibast-library-warranty-registration"
description: "Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/warranty_registration", "rar_sha256": "69862ebeb7541ba96c111153f2d6704d5e06d2055583bff20a5d2c7469ef3097", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["manufacturing", "warranty", "product_registration", "dealer_service", "aftermarket"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/warranty_registration`. The original RAPP
agent is preserved byte-for-byte in `warranty_registration_agent.py` and in the RCI capsule.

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
