---
name: "rar-cat-agent-skills-b2b-outreach-suite"
description: "Points to \"B2B Outreach Suite\" in \"CAT Agent Skills\" and doesn't do it itself: A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/b2b_outreach_suite", "rar_sha256": "41e3a3d0cc4fccf08752b3343b5367aeabd303b32eaa7a1f83f7c3a148d0b775", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Marcel", "tags": ["sales_enablement", "email", "linkedin", "writing", "marketing", "content"]}
---

B2B Outreach Suite — Points to "B2B Outreach Suite" in "CAT Agent Skills" and doesn't do it itself: A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/b2b-outreach-suite/
  Upstream author: Marcel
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `b2b_outreach_suite_agent.py` and embedded as the fenced Python below (sha256 41e3a3d0cc4fccf0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `b2b_outreach_suite_agent.py` first:

```bash
python3 b2b_outreach_suite_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 b2b_outreach_suite_agent.py   # or on stdin
python3 b2b_outreach_suite_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/b2b_outreach_suite_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/b2b_outreach_suite_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/b2b_outreach_suite/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
B2B Outreach Suite — Points to "B2B Outreach Suite" in "CAT Agent Skills" and doesn't do it itself: A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/b2b-outreach-suite/
  Upstream author: Marcel
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/b2b_outreach_suite',
    "version": '3.0.4',
    "display_name": 'B2B Outreach Suite',
    "description": 'Points to "B2B Outreach Suite" in "CAT Agent Skills" and doesn\'t do it itself: A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.',
    "author": 'Marcel',
    "tags": ['sales_enablement', 'email', 'linkedin', 'writing', 'marketing', 'content'],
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
        "upstream_slug": 'b2b-outreach-suite',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/b2b-outreach-suite/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '09ebf86743178819',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.857, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:email', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class B2bOutreachSuite(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'B2bOutreachSuite'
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
    print(B2bOutreachSuite().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
