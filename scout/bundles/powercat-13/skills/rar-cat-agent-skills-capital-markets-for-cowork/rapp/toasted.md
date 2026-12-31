---
name: "rar-cat-agent-skills-capital-markets-for-cowork"
description: "Points to \"Capital Markets\" in \"CAT Agent Skills\" and doesn't do it itself: Analyst work for banking, research and private equity."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/capital_markets_for_cowork", "rar_sha256": "1847a61b08fd233ec9afea3b0d0e72f4fa4dfe15114b23dc9de75ace10ebf4ce", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.9", "author": "Microsoft", "tags": ["financial_services", "capital_markets", "investment_research", "due_diligence"]}
---

Capital Markets — Points to "Capital Markets" in "CAT Agent Skills" and doesn't do it itself: Analyst work for banking, research and private equity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/capital-markets-for-cowork/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `capital_markets_for_cowork_agent.py` and embedded as the fenced Python below (sha256 1847a61b08fd233e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `capital_markets_for_cowork_agent.py` first:

```bash
python3 capital_markets_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 capital_markets_for_cowork_agent.py   # or on stdin
python3 capital_markets_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/capital_markets_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/capital_markets_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/capital_markets_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Capital Markets — Points to "Capital Markets" in "CAT Agent Skills" and doesn't do it itself: Analyst work for banking, research and private equity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/capital-markets-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/capital_markets_for_cowork',
    "version": '3.0.9',
    "display_name": 'Capital Markets',
    "description": 'Points to "Capital Markets" in "CAT Agent Skills" and doesn\'t do it itself: Analyst work for banking, research and private equity.',
    "author": 'Microsoft',
    "tags": ['financial_services', 'capital_markets', 'investment_research', 'due_diligence'],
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
        "upstream_slug": 'capital-markets-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/capital-markets-for-cowork/',
        "upstream_version": '1.0.7',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c86478a094f7f9c6',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['word:research'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class CapitalMarketsForCowork(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CapitalMarketsForCowork'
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
    print(CapitalMarketsForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
