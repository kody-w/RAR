---
name: "rar-cat-agent-skills-conference-session-abstract-pack"
description: "Points to \"Conference Session Abstract Pack\" in \"CAT Agent Skills\" and doesn't do it itself: Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/conference_session_abstract_pack", "rar_sha256": "7ee5e513d19241e8df002b9c6472d0eca9e4f9c9db518f680618506f1347a667", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["writing", "conference", "abstract", "speaking", "content", "productivity"]}
---

Conference Session Abstract Pack — Points to "Conference Session Abstract Pack" in "CAT Agent Skills" and doesn't do it itself: Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `conference_session_abstract_pack_agent.py` and embedded as the fenced Python below (sha256 7ee5e513d19241e8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `conference_session_abstract_pack_agent.py` first:

```bash
python3 conference_session_abstract_pack_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 conference_session_abstract_pack_agent.py   # or on stdin
python3 conference_session_abstract_pack_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/conference_session_abstract_pack_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/conference_session_abstract_pack_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/conference_session_abstract_pack/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Conference Session Abstract Pack — Points to "Conference Session Abstract Pack" in "CAT Agent Skills" and doesn't do it itself: Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/conference_session_abstract_pack',
    "version": '2.1.4',
    "display_name": 'Conference Session Abstract Pack',
    "description": 'Points to "Conference Session Abstract Pack" in "CAT Agent Skills" and doesn\'t do it itself: Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.',
    "author": 'Simon Owen',
    "tags": ['writing', 'conference', 'abstract', 'speaking', 'content', 'productivity'],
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
        "upstream_slug": 'conference-session-abstract-pack',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'af1f6bbe55f99d05',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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


class ConferenceSessionAbstractPack(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ConferenceSessionAbstractPack'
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
    print(ConferenceSessionAbstractPack().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
