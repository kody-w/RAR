---
name: "rar-cat-agent-skills-cowork-use-case-one-pager"
description: "Points to \"Cowork Use Case One-Pager\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a Cowork conversation, into a one-page HTML use case write-up \u2014 narrative, impact figures, workflow steps, and outputs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_use_case_one_pager", "rar_sha256": "7b7f9f0201e6782ce00d0db4f5f2a5349c486bbdb5379fa3117173f32f8c91a3", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Tim Sparks", "tags": ["productivity", "use_case", "html", "documents", "writing", "audit"]}
---

Cowork Use Case One-Pager — Points to "Cowork Use Case One-Pager" in "CAT Agent Skills" and doesn't do it itself: Turn a Cowork conversation, into a one-page HTML use case write-up — narrative, impact figures, workflow steps, and outputs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-use-case-one-pager/
  Upstream author: Tim Sparks
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cowork_use_case_one_pager_agent.py` and embedded as the fenced Python below (sha256 7b7f9f0201e6782c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cowork_use_case_one_pager_agent.py` first:

```bash
python3 cowork_use_case_one_pager_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cowork_use_case_one_pager_agent.py   # or on stdin
python3 cowork_use_case_one_pager_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/cowork_use_case_one_pager_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cowork_use_case_one_pager_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/cowork_use_case_one_pager/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Cowork Use Case One-Pager — Points to "Cowork Use Case One-Pager" in "CAT Agent Skills" and doesn't do it itself: Turn a Cowork conversation, into a one-page HTML use case write-up — narrative, impact figures, workflow steps, and outputs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-use-case-one-pager/
  Upstream author: Tim Sparks
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/cowork_use_case_one_pager',
    "version": '3.0.5',
    "display_name": 'Cowork Use Case One-Pager',
    "description": 'Points to "Cowork Use Case One-Pager" in "CAT Agent Skills" and doesn\'t do it itself: Turn a Cowork conversation, into a one-page HTML use case write-up — narrative, impact figures, workflow steps, and outputs.',
    "author": 'Tim Sparks',
    "tags": ['productivity', 'use_case', 'html', 'documents', 'writing', 'audit'],
    "category": 'productivity',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'cowork-use-case-one-pager',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/cowork-use-case-one-pager/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c864bac2b560b514',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.556, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'tag:writing', 'word:write'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class CoworkUseCaseOnePager(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CoworkUseCaseOnePager'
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
    print(CoworkUseCaseOnePager().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
