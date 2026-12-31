---
name: "rar-aibast-library-briefing-pack-builder"
description: "Points to \"Briefing Pack Builder Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/briefing_pack_builder", "rar_sha256": "f29fd278b1182caa295ddc9d5c4e63b6fed9c9dc784ef6c054dfe4fda189db94", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["government", "state_and_local", "briefing", "budget_hearing", "document_drafting"]}
---

Briefing Pack Builder Agent — Points to "Briefing Pack Builder Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `briefing_pack_builder_agent.py` and embedded as the fenced Python below (sha256 f29fd278b1182caa…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `briefing_pack_builder_agent.py` first:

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
Briefing Pack Builder Agent — Points to "Briefing Pack Builder Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Briefing Pack Builder Agent',
    "description": 'Points to "Briefing Pack Builder Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Turn a government team\'s source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(BriefingPackBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
