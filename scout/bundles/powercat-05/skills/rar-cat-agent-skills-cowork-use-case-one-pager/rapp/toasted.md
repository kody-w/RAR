---
name: "rar-cat-agent-skills-cowork-use-case-one-pager"
description: "Turn a Cowork conversation, into a one-page HTML use case write-up \u2014 narrative, impact figures, workflow steps, and outputs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_use_case_one_pager", "rar_sha256": "c4a26da6954bf9500e32d8468462a3289ea0148ec72b102c29e62bd23e2597a3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Tim Sparks", "tags": ["productivity", "use_case", "html", "documents", "writing", "audit"]}
---

Cowork Use Case One-Pager — Turn a Cowork conversation, into a one-page HTML use case write-up — narrative, impact figures, workflow steps, and outputs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cowork_use_case_one_pager_agent.py` and embedded as the fenced Python below (sha256 c4a26da6954bf950…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cowork_use_case_one_pager_agent.py` first:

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
Cowork Use Case One-Pager — Turn a Cowork conversation, into a one-page HTML use case write-up — narrative, impact figures, workflow steps, and outputs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.4',
    "display_name": 'Cowork Use Case One-Pager',
    "description": 'Turn a Cowork conversation, into a one-page HTML use case write-up — narrative, impact figures, workflow steps, and outputs.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(CoworkUseCaseOnePager().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
