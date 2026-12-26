---
name: "rar-cat-agent-skills-finance-for-cowork"
description: "Finance close, review prep, audits, and three-statement, DCF and LBO models."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/finance_for_cowork", "rar_sha256": "7d8bafa66211178ab4c050b5127b8d1bacf0a440864eae09210c34be1fb7bbba", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.8", "author": "Microsoft", "tags": ["finance", "financial_modeling", "reporting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/finance_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `finance_for_cowork_agent.py` and in the RCI capsule.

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

Finance — Finance close, review prep, audits, and three-statement, DCF and LBO models.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/finance-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `finance_for_cowork_agent.py` and embedded as the fenced Python below (sha256 7d8bafa66211178a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `finance_for_cowork_agent.py` first:

```bash
python3 finance_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 finance_for_cowork_agent.py   # or on stdin
python3 finance_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/finance_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/finance_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/finance_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Finance — Finance close, review prep, audits, and three-statement, DCF and LBO models.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/finance-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/finance_for_cowork',
    "version": '3.0.8',
    "display_name": 'Finance',
    "description": 'Finance close, review prep, audits, and three-statement, DCF and LBO models.',
    "author": 'Microsoft',
    "tags": ['finance', 'financial_modeling', 'reporting'],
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
        "upstream_slug": 'finance-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/finance-for-cowork/',
        "upstream_version": '1.0.7',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8c4fb20085d419fc',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:reporting'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class FinanceForCowork(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FinanceForCowork'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(FinanceForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
