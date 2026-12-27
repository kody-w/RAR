---
name: "rar-cat-agent-skills-style-analyzer"
description: "Analyzes your Teams chats and emails to build a reusable profile of your writing voice \u2014 greetings, tone, length, punctuation, sign-offs, common phrases, and quirks \u2014 and saves it to memory for other assistants to use."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/style_analyzer", "rar_sha256": "edb65a375fcd6e60487c56eae59f685efe7bdff03675e47930a935e8a6591d32", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Srinivas Varukala", "tags": ["writing", "style", "teams", "email", "memory", "productivity"]}
---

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
