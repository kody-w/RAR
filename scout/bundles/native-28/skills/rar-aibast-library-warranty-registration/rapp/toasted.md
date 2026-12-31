---
name: "rar-aibast-library-warranty-registration"
description: "Points to \"Warranty and Registration Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/warranty_registration", "rar_sha256": "a6eb1165d21230840e8c5a1d61343d1a21976348ce50e3fb1820b78d99beae73", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["manufacturing", "warranty", "product_registration", "dealer_service", "aftermarket"]}
---

Warranty and Registration Agent — Points to "Warranty and Registration Agent" in "AIBAST Agents Library" and doesn't do it itself: Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `warranty_registration_agent.py` and embedded as the fenced Python below (sha256 a6eb1165d2123084…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `warranty_registration_agent.py` first:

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
Warranty and Registration Agent — Points to "Warranty and Registration Agent" in "AIBAST Agents Library" and doesn't do it itself: Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Warranty and Registration Agent',
    "description": 'Points to "Warranty and Registration Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Give equipment dealers one place to check warranty coverage, pre-check claims, validate serials and prepare product registrations, so covered repairs move faster and no unit misses its registration window.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(WarrantyRegistration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
