---
name: "rar-cat-agent-skills-linkedin-content-writer"
description: "Points to \"LinkedIn Content Writer\" in \"CAT Agent Skills\" and doesn't do it itself: Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/linkedin_content_writer", "rar_sha256": "b9e7f47856cf238de9ad6ff1172751fc16a27fec26a6ebf07d8f3bd65a3be318", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Becky Still, Digital Boop Ltd", "tags": ["linkedin", "social_media", "writing", "content"]}
---

LinkedIn Content Writer — Points to "LinkedIn Content Writer" in "CAT Agent Skills" and doesn't do it itself: Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-writer/
  Upstream author: Becky Still, Digital Boop Ltd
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `linkedin_content_writer_agent.py` and embedded as the fenced Python below (sha256 b9e7f47856cf238d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `linkedin_content_writer_agent.py` first:

```bash
python3 linkedin_content_writer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 linkedin_content_writer_agent.py   # or on stdin
python3 linkedin_content_writer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/linkedin_content_writer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/linkedin_content_writer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/linkedin_content_writer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
LinkedIn Content Writer — Points to "LinkedIn Content Writer" in "CAT Agent Skills" and doesn't do it itself: Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-writer/
  Upstream author: Becky Still, Digital Boop Ltd
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/linkedin_content_writer',
    "version": '3.0.5',
    "display_name": 'LinkedIn Content Writer',
    "description": 'Points to "LinkedIn Content Writer" in "CAT Agent Skills" and doesn\'t do it itself: Create credible LinkedIn content from facts, notes or drafts, with configurable voice and no invented evidence.',
    "author": 'Becky Still, Digital Boop Ltd',
    "tags": ['linkedin', 'social_media', 'writing', 'content'],
    "category": 'general',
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
        "upstream_slug": 'linkedin-content-writer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-writer/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f9a2e3968bc4e0cb',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class LinkedinContentWriter(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LinkedinContentWriter'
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
    print(LinkedinContentWriter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
