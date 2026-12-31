---
name: "rar-cat-agent-skills-sales-for-cowork"
description: "Points to \"Sales\" in \"CAT Agent Skills\" and doesn't do it itself: Delegate sales work and turn customer context into action with Copilot Cowork."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sales_for_cowork", "rar_sha256": "01ded5a6a784572024887ea428370bd9f20c9a03eb3ab8ff1919f71d456e88f2", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Microsoft", "tags": ["sales", "pipeline", "customer_engagement", "presentations"]}
---

Sales — Points to "Sales" in "CAT Agent Skills" and doesn't do it itself: Delegate sales work and turn customer context into action with Copilot Cowork.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sales-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sales_for_cowork_agent.py` and embedded as the fenced Python below (sha256 01ded5a6a7845720…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sales_for_cowork_agent.py` first:

```bash
python3 sales_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sales_for_cowork_agent.py   # or on stdin
python3 sales_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sales_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sales_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sales_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Sales — Points to "Sales" in "CAT Agent Skills" and doesn't do it itself: Delegate sales work and turn customer context into action with Copilot Cowork.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sales-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sales_for_cowork',
    "version": '3.0.5',
    "display_name": 'Sales',
    "description": 'Points to "Sales" in "CAT Agent Skills" and doesn\'t do it itself: Delegate sales work and turn customer context into action with Copilot Cowork.',
    "author": 'Microsoft',
    "tags": ['sales', 'pipeline', 'customer_engagement', 'presentations'],
    "category": 'productivity',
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
        "upstream_slug": 'sales-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/sales-for-cowork/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c6eb2a22189bad20',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.4, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:presentations'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class SalesForCowork(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SalesForCowork'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(SalesForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
