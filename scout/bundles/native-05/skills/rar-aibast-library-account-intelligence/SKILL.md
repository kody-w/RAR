---
name: "rar-aibast-library-account-intelligence"
description: "Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_intelligence", "rar_sha256": "c955403b6e7db4244ea087941f0c18fce3926fc637c144206d35479f932c373d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "account_intelligence", "stakeholder_mapping", "competitive_intel"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/account_intelligence`. The original RAPP
agent is preserved byte-for-byte in `account_intelligence_agent.py` and in the RCI capsule.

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
