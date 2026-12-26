---
name: "rar-cat-agent-skills-capital-markets-for-cowork"
description: "Analyst work for banking, research and private equity."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/capital_markets_for_cowork", "rar_sha256": "be43f857e23fdbf35823943c629d18bb161b57691cbfc0ece5346b24fa87c8cc", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.8", "author": "Microsoft", "tags": ["financial_services", "capital_markets", "investment_research", "due_diligence"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/capital_markets_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `capital_markets_for_cowork_agent.py` and in the RCI capsule.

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
