---
name: "rar-cat-agent-skills-b2b-outreach-suite"
description: "A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/b2b_outreach_suite", "rar_sha256": "f26cb266230c0b8c3aac7ce72fa27549367a6d9b98b4b09cf692b44f62e3f53f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marcel", "tags": ["sales_enablement", "email", "linkedin", "writing", "marketing", "content"]}
---

B2B Outreach Suite — A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `b2b_outreach_suite_agent.py` and embedded as the fenced Python below (sha256 f26cb266230c0b8c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `b2b_outreach_suite_agent.py` first:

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
B2B Outreach Suite — A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'B2B Outreach Suite',
    "description": 'A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(B2bOutreachSuite().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
