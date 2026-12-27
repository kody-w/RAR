---
name: "rar-cat-agent-skills-capital-markets-for-cowork"
description: "Analyst work for banking, research and private equity."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/capital_markets_for_cowork", "rar_sha256": "be43f857e23fdbf35823943c629d18bb161b57691cbfc0ece5346b24fa87c8cc", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.8", "author": "Microsoft", "tags": ["financial_services", "capital_markets", "investment_research", "due_diligence"]}
---

Capital Markets — Analyst work for banking, research and private equity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `capital_markets_for_cowork_agent.py` and embedded as the fenced Python below (sha256 be43f857e23fdbf3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `capital_markets_for_cowork_agent.py` first:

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
Capital Markets — Analyst work for banking, research and private equity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.8',
    "display_name": 'Capital Markets',
    "description": 'Analyst work for banking, research and private equity.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(CapitalMarketsForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
