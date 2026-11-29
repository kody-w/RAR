---
name: "rar-aibast-library-briefing-pack-builder"
description: "Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/briefing_pack_builder", "rar_sha256": "4b5a0b1747a9c0e5a094edb3f6a31017a5085f293faac0ed87c23c622aad6617", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["government", "state_and_local", "briefing", "budget_hearing", "document_drafting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/briefing_pack_builder`. The original RAPP
agent is preserved byte-for-byte in `briefing_pack_builder_agent.py` and in the RCI capsule.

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

Briefing Pack Builder Agent — Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/briefing_pack_builder_stack/briefing_pack_builder_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `briefing_pack_builder_agent.py` and embedded as the fenced Python below (sha256 4b5a0b1747a9c0e5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `briefing_pack_builder_agent.py` first:

```bash
python3 briefing_pack_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 briefing_pack_builder_agent.py   # or on stdin
python3 briefing_pack_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/briefing_pack_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/briefing_pack_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/briefing_pack_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Briefing Pack Builder Agent — Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/briefing_pack_builder_stack/briefing_pack_builder_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/briefing_pack_builder',
    "version": '3.0.0',
    "display_name": 'Briefing Pack Builder Agent',
    "description": "Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.",
    "author": 'AIBAST',
    "tags": ['government', 'state_and_local', 'briefing', 'budget_hearing', 'document_drafting'],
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
        "upstream_slug": 'briefing-pack-builder',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/briefing_pack_builder_stack/briefing_pack_builder_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '0070834734c21b94',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/slg_government_stacks/briefing_pack_builder_stack/briefing_pack_builder_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:verify'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class BriefingPackBuilder(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BriefingPackBuilder'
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
    print(BriefingPackBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
