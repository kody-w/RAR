---
name: "rar-cat-agent-skills-style-analyzer"
description: "Points to \"Communication Style Analyzer\" in \"CAT Agent Skills\" and doesn't do it itself: Analyzes your Teams chats and emails to build a reusable profile of your writing voice \u2014 greetings, tone, length, punctuation, sign-offs, common phrases, and quirks \u2014 and saves it to memory for other assistants to use."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/style_analyzer", "rar_sha256": "0e5e59909984641b897e756ac4ba6302f18ac01e24a06e0858b85f16b10df89d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Srinivas Varukala", "tags": ["writing", "style", "teams", "email", "memory", "productivity"]}
---

Communication Style Analyzer — Points to "Communication Style Analyzer" in "CAT Agent Skills" and doesn't do it itself: Analyzes your Teams chats and emails to build a reusable profile of your writing voice — greetings, tone, length, punctuation, sign-offs, common phrases, and quirks — and saves it to memory for other assistants to use.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `style_analyzer_agent.py` and embedded as the fenced Python below (sha256 0e5e59909984641b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `style_analyzer_agent.py` first:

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
Communication Style Analyzer — Points to "Communication Style Analyzer" in "CAT Agent Skills" and doesn't do it itself: Analyzes your Teams chats and emails to build a reusable profile of your writing voice — greetings, tone, length, punctuation, sign-offs, common phrases, and quirks — and saves it to memory for other assistants to use.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Communication Style Analyzer',
    "description": 'Points to "Communication Style Analyzer" in "CAT Agent Skills" and doesn\'t do it itself: Analyzes your Teams chats and emails to build a reusable profile of your writing voice — greetings, tone, length, punctuation, sign-offs, common phrases, and quirks — and saves it to memory for other assistants to use.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(StyleAnalyzer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
