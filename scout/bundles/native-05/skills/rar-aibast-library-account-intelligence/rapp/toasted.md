---
name: "rar-aibast-library-account-intelligence"
description: "Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_intelligence", "rar_sha256": "c955403b6e7db4244ea087941f0c18fce3926fc637c144206d35479f932c373d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "account_intelligence", "stakeholder_mapping", "competitive_intel"]}
---

Account Intelligence Agent — Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/account_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `account_intelligence_agent.py` and embedded as the fenced Python below (sha256 c955403b6e7db424…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `account_intelligence_agent.py` first:

```bash
python3 account_intelligence_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 account_intelligence_agent.py   # or on stdin
python3 account_intelligence_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/account_intelligence_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/account_intelligence_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/account_intelligence/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Account Intelligence Agent — Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/account_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/account_intelligence',
    "version": '3.0.0',
    "display_name": 'Account Intelligence Agent',
    "description": 'Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'account_intelligence', 'stakeholder_mapping', 'competitive_intel'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'account-intelligence',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/account_intelligence_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '45330312909ed1fb',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/account_intelligence_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.5, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['word:research'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class AccountIntelligence(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AccountIntelligence'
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
    print(AccountIntelligence().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
