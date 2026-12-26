---
name: "rar-cat-agent-skills-style-analyzer"
description: "Analyzes your Teams chats and emails to build a reusable profile of your writing voice \u2014 greetings, tone, length, punctuation, sign-offs, common phrases, and quirks \u2014 and saves it to memory for other assistants to use."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/style_analyzer", "rar_sha256": "edb65a375fcd6e60487c56eae59f685efe7bdff03675e47930a935e8a6591d32", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Srinivas Varukala", "tags": ["writing", "style", "teams", "email", "memory", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/style_analyzer`. The original RAPP
agent is preserved byte-for-byte in `style_analyzer_agent.py` and in the RCI capsule.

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

Communication Style Analyzer — Analyzes your Teams chats and emails to build a reusable profile of your writing voice — greetings, tone, length, punctuation, sign-offs, common phrases, and quirks — and saves it to memory for other assistants to use.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/style-analyzer/
  Upstream author: Srinivas Varukala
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `style_analyzer_agent.py` and embedded as the fenced Python below (sha256 edb65a375fcd6e60…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `style_analyzer_agent.py` first:

```bash
python3 style_analyzer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 style_analyzer_agent.py   # or on stdin
python3 style_analyzer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/style_analyzer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/style_analyzer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/style_analyzer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Communication Style Analyzer — Analyzes your Teams chats and emails to build a reusable profile of your writing voice — greetings, tone, length, punctuation, sign-offs, common phrases, and quirks — and saves it to memory for other assistants to use.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/style-analyzer/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/style_analyzer',
    "version": '3.0.3',
    "display_name": 'Communication Style Analyzer',
    "description": 'Analyzes your Teams chats and emails to build a reusable profile of your writing voice — greetings, tone, length, punctuation, sign-offs, common phrases, and quirks — and saves it to memory for other assistants to use.',
    "author": 'Srinivas Varukala',
    "tags": ['writing', 'style', 'teams', 'email', 'memory', 'productivity'],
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
        "upstream_slug": 'style-analyzer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/style-analyzer/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '220756a5c2d416b5',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class StyleAnalyzer(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StyleAnalyzer'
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
    print(StyleAnalyzer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
