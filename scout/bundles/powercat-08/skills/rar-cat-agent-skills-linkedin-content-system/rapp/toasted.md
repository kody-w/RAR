---
name: "rar-cat-agent-skills-linkedin-content-system"
description: "Points to \"LinkedIn Content System\" in \"CAT Agent Skills\" and doesn't do it itself: Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/linkedin_content_system", "rar_sha256": "e89c508e9f7fd5e5764900f3ce386b3e0429c1445f6040eb2d03c3f8435785ed", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["linkedin", "social_media", "writing", "marketing", "content"]}
---

LinkedIn Content System — Points to "LinkedIn Content System" in "CAT Agent Skills" and doesn't do it itself: Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `linkedin_content_system_agent.py` and embedded as the fenced Python below (sha256 e89c508e9f7fd5e5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `linkedin_content_system_agent.py` first:

```bash
python3 linkedin_content_system_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 linkedin_content_system_agent.py   # or on stdin
python3 linkedin_content_system_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/linkedin_content_system_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/linkedin_content_system_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/linkedin_content_system/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
LinkedIn Content System — Points to "LinkedIn Content System" in "CAT Agent Skills" and doesn't do it itself: Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/linkedin_content_system',
    "version": '2.1.4',
    "display_name": 'LinkedIn Content System',
    "description": 'Points to "LinkedIn Content System" in "CAT Agent Skills" and doesn\'t do it itself: Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.',
    "author": 'Simon Owen',
    "tags": ['linkedin', 'social_media', 'writing', 'marketing', 'content'],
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
        "upstream_slug": 'linkedin-content-system',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '98bb5eb003a961be',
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


class LinkedinContentSystem(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LinkedinContentSystem'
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
    print(LinkedinContentSystem().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
