---
name: "rar-cat-agent-skills-finance-for-cowork"
description: "Points to \"Finance\" in \"CAT Agent Skills\" and doesn't do it itself: Finance close, review prep, audits, and three-statement, DCF and LBO models."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/finance_for_cowork", "rar_sha256": "07b9f66b774863344e661b7366467c7821c5deb60b4cf656adbb86d0d355baf4", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.9", "author": "Microsoft", "tags": ["finance", "financial_modeling", "reporting"]}
---

Finance — Points to "Finance" in "CAT Agent Skills" and doesn't do it itself: Finance close, review prep, audits, and three-statement, DCF and LBO models.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `finance_for_cowork_agent.py` and embedded as the fenced Python below (sha256 07b9f66b77486334…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `finance_for_cowork_agent.py` first:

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
Finance — Points to "Finance" in "CAT Agent Skills" and doesn't do it itself: Finance close, review prep, audits, and three-statement, DCF and LBO models.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.9',
    "display_name": 'Finance',
    "description": 'Points to "Finance" in "CAT Agent Skills" and doesn\'t do it itself: Finance close, review prep, audits, and three-statement, DCF and LBO models.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(FinanceForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
