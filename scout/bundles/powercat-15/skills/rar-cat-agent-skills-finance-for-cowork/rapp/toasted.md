---
name: "rar-cat-agent-skills-finance-for-cowork"
description: "Finance close, review prep, audits, and three-statement, DCF and LBO models."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/finance_for_cowork", "rar_sha256": "7d8bafa66211178ab4c050b5127b8d1bacf0a440864eae09210c34be1fb7bbba", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.8", "author": "Microsoft", "tags": ["finance", "financial_modeling", "reporting"]}
---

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
