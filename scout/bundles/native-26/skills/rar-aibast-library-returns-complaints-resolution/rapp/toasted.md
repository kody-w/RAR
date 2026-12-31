---
name: "rar-aibast-library-returns-complaints-resolution"
description: "Points to \"Returns and Complaints Resolution Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/returns_complaints_resolution", "rar_sha256": "e90ec46fdd6f67816c6fde4bf859f45ac079a5a883a92a2b9b849a491b528816", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["returns", "complaints", "customer_service", "resolution", "retail"]}
---

Returns and Complaints Resolution Agent — Points to "Returns and Complaints Resolution Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/returns_complaints_resolution_stack/returns_complaints_resolution_agent.py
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `returns_complaints_resolution_agent.py` and embedded as the fenced Python below (sha256 e90ec46fdd6f6781…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `returns_complaints_resolution_agent.py` first:

```bash
python3 returns_complaints_resolution_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 returns_complaints_resolution_agent.py   # or on stdin
python3 returns_complaints_resolution_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/returns_complaints_resolution_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/returns_complaints_resolution_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/returns_complaints_resolution/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Returns and Complaints Resolution Agent — Points to "Returns and Complaints Resolution Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/returns_complaints_resolution_stack/returns_complaints_resolution_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/returns_complaints_resolution',
    "version": '3.0.1',
    "display_name": 'Returns and Complaints Resolution Agent',
    "description": 'Points to "Returns and Complaints Resolution Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers.',
    "author": 'AIBAST',
    "tags": ['returns', 'complaints', 'customer_service', 'resolution', 'retail'],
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
        "upstream_slug": 'returns-complaints-resolution',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/returns_complaints_resolution_stack/returns_complaints_resolution_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'f112ff173ff9b0a3',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/returns_complaints_resolution_stack/returns_complaints_resolution_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ReturnsComplaintsResolution(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ReturnsComplaintsResolution'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(ReturnsComplaintsResolution().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
