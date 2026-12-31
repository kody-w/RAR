---
name: "rar-cat-agent-skills-commenting-content"
description: "Points to \"Commenting Content\" in \"CAT Agent Skills\" and doesn't do it itself: Comments Word or PowerPoint files with Comments."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/commenting_content", "rar_sha256": "60f059b56dcb74a8d72f7d8479f142e2fd13367e3e240f68f47ae79a089b4a18", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "AndrewHessMSFT", "tags": ["documents", "productivity"]}
---

Commenting Content — Points to "Commenting Content" in "CAT Agent Skills" and doesn't do it itself: Comments Word or PowerPoint files with Comments.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/commenting-content/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `commenting_content_agent.py` and embedded as the fenced Python below (sha256 60f059b56dcb74a8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `commenting_content_agent.py` first:

```bash
python3 commenting_content_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 commenting_content_agent.py   # or on stdin
python3 commenting_content_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/commenting_content_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/commenting_content_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/commenting_content/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Commenting Content — Points to "Commenting Content" in "CAT Agent Skills" and doesn't do it itself: Comments Word or PowerPoint files with Comments.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/commenting-content/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/commenting_content',
    "version": '3.0.4',
    "display_name": 'Commenting Content',
    "description": 'Points to "Commenting Content" in "CAT Agent Skills" and doesn\'t do it itself: Comments Word or PowerPoint files with Comments.',
    "author": 'AndrewHessMSFT',
    "tags": ['documents', 'productivity'],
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
        "upstream_slug": 'commenting-content',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/commenting-content/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'b0ab21e0a97c0065',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class CommentingContent(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CommentingContent'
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
    print(CommentingContent().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
