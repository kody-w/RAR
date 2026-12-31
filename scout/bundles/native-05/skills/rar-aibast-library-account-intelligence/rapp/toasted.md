---
name: "rar-aibast-library-account-intelligence"
description: "Points to \"Account Intelligence Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_intelligence", "rar_sha256": "5ab3d784399224cc405199c76e9a0d7abbb57617235fb1fa526aed6c73367996", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "account_intelligence", "stakeholder_mapping", "competitive_intel"]}
---

Account Intelligence Agent — Points to "Account Intelligence Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `account_intelligence_agent.py` and embedded as the fenced Python below (sha256 5ab3d784399224cc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `account_intelligence_agent.py` first:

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
Account Intelligence Agent — Points to "Account Intelligence Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Account Intelligence Agent',
    "description": 'Points to "Account Intelligence Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate account research and strategy planning to help sellers prepare faster, win more, and elevate deal quality.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AccountIntelligence().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
