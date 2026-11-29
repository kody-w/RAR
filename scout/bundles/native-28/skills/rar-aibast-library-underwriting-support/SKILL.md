---
name: "rar-aibast-library-underwriting-support"
description: "Automate commercial underwriting analysis to accelerate evaluations, improve pricing accuracy, and maintain full compliance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/underwriting_support", "rar_sha256": "a9bfda2e9b660ef4a97ebcbc2be38db931e58ace50afb341482bd1d2f00e7b1f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["underwriting", "insurance", "risk", "pricing", "guidelines", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/underwriting_support`. The original RAPP
agent is preserved byte-for-byte in `underwriting_support_agent.py` and in the RCI capsule.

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
