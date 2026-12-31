---
name: "rar-aibast-library-competitive-intelligence"
description: "Points to \"Competitive Intelligence\" in \"AIBAST Agents Library\" and doesn't do it itself: Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/competitive_intelligence", "rar_sha256": "ec71503113b48e3847449b7e94cafd09fd501f22a150f49d2eb1caf09521ecc8", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "competitive_intelligence", "battlecards", "win_loss"]}
---

Competitive Intelligence — Points to "Competitive Intelligence" in "AIBAST Agents Library" and doesn't do it itself: Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `competitive_intelligence_agent.py` and embedded as the fenced Python below (sha256 ec71503113b48e38…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `competitive_intelligence_agent.py` first:

```bash
python3 competitive_intelligence_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 competitive_intelligence_agent.py   # or on stdin
python3 competitive_intelligence_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/competitive_intelligence_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/competitive_intelligence_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/competitive_intelligence/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Competitive Intelligence — Points to "Competitive Intelligence" in "AIBAST Agents Library" and doesn't do it itself: Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/competitive_intelligence',
    "version": '3.0.1',
    "display_name": 'Competitive Intelligence',
    "description": 'Points to "Competitive Intelligence" in "AIBAST Agents Library" and doesn\'t do it itself: Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'competitive_intelligence', 'battlecards', 'win_loss'],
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
        "upstream_slug": 'competitive-intelligence',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'c025b5a91d3496f6',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class CompetitiveIntelligence(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CompetitiveIntelligence'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(CompetitiveIntelligence().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
