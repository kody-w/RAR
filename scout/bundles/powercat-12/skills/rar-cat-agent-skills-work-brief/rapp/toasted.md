---
name: "rar-cat-agent-skills-work-brief"
description: "A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_brief", "rar_sha256": "a9152652d050b5930383b1bc7f219ebde4ba3d08fcb8aa9b6ca23466e8ba0f1b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.4.3", "author": "Allan De Castro", "tags": ["productivity", "automation", "teams", "email", "calendar", "briefing", "multilingual"]}
---

Work Brief — A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-brief/
  Upstream author: Allan De Castro
  Upstream version: 0.4.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_brief_agent.py` and embedded as the fenced Python below (sha256 a9152652d050b593…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_brief_agent.py` first:

```bash
python3 work_brief_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 work_brief_agent.py   # or on stdin
python3 work_brief_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/work_brief_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/work_brief_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/work_brief/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Work Brief — A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-brief/
  Upstream author: Allan De Castro
  Upstream version: 0.4.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_brief',
    "version": '2.4.3',
    "display_name": 'Work Brief',
    "description": 'A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.',
    "author": 'Allan De Castro',
    "tags": ['productivity', 'automation', 'teams', 'email', 'calendar', 'briefing', 'multilingual'],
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
        "upstream_slug": 'work-brief',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/work-brief/',
        "upstream_version": '0.4.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8e7ed66b052a95fc',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WorkBrief(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkBrief'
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
    print(WorkBrief().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
