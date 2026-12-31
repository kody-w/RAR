---
name: "rar-aibast-library-omnichannel-engagement"
description: "Points to \"Omnichannel Engagement Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Unify one customer's interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/omnichannel_engagement", "rar_sha256": "a3b5c2a886c1f3e9a878e8595351d20988de11a30a405cc1062d80d1726e106f", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["omnichannel", "engagement", "journey", "attribution", "campaign", "b2c"]}
---

Omnichannel Engagement Agent — Points to "Omnichannel Engagement Agent" in "AIBAST Agents Library" and doesn't do it itself: Unify one customer's interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/omnichannel_engagement_stack/omnichannel_engagement_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `omnichannel_engagement_agent.py` and embedded as the fenced Python below (sha256 a3b5c2a886c1f3e9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `omnichannel_engagement_agent.py` first:

```bash
python3 omnichannel_engagement_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 omnichannel_engagement_agent.py   # or on stdin
python3 omnichannel_engagement_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/omnichannel_engagement_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/omnichannel_engagement_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/omnichannel_engagement/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Omnichannel Engagement Agent — Points to "Omnichannel Engagement Agent" in "AIBAST Agents Library" and doesn't do it itself: Unify one customer's interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/omnichannel_engagement_stack/omnichannel_engagement_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/omnichannel_engagement',
    "version": '3.0.1',
    "display_name": 'Omnichannel Engagement Agent',
    "description": 'Points to "Omnichannel Engagement Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Unify one customer\'s interactions across channels so service and sales teams pick up where the customer left off: journey, unresolved questions, best channel and timing, proactive engagement drafts, and handoff context; plus aggregate channel analytics.',
    "author": 'AIBAST',
    "tags": ['omnichannel', 'engagement', 'journey', 'attribution', 'campaign', 'b2c'],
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
        "upstream_slug": 'omnichannel-engagement',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/omnichannel_engagement_stack/omnichannel_engagement_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'acb97d3c3c92bf22',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2c_sales_stacks/omnichannel_engagement_stack/omnichannel_engagement_agent.py'},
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


class OmnichannelEngagement(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'OmnichannelEngagement'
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
    print(OmnichannelEngagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
