---
name: "rar-cat-agent-skills-cowork-use-case-one-pager"
description: "Turn a Cowork conversation, into a one-page HTML use case write-up \u2014 narrative, impact figures, workflow steps, and outputs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_use_case_one_pager", "rar_sha256": "c4a26da6954bf9500e32d8468462a3289ea0148ec72b102c29e62bd23e2597a3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Tim Sparks", "tags": ["productivity", "use_case", "html", "documents", "writing", "audit"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/cowork_use_case_one_pager`. The original RAPP
agent is preserved byte-for-byte in `cowork_use_case_one_pager_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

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
