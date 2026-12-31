---
name: "rar-cat-agent-skills-denials-appeals-response"
description: "Points to \"Denials & Appeals Response\" in \"CAT Agent Skills\" and doesn't do it itself: A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/denials_appeals_response", "rar_sha256": "2d7bf346daec28c8ac5e4b556b55a959f7693ef06625898a2e9b8d37b3019fd9", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Microsoft", "tags": ["healthcare", "denials", "appeals", "revenue_cycle", "payer", "claims"]}
---

Denials & Appeals Response — Points to "Denials & Appeals Response" in "CAT Agent Skills" and doesn't do it itself: A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `denials_appeals_response_agent.py` and embedded as the fenced Python below (sha256 2d7bf346daec28c8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `denials_appeals_response_agent.py` first:

```bash
python3 denials_appeals_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 denials_appeals_response_agent.py   # or on stdin
python3 denials_appeals_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/denials_appeals_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/denials_appeals_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/denials_appeals_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Denials & Appeals Response — Points to "Denials & Appeals Response" in "CAT Agent Skills" and doesn't do it itself: A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/denials_appeals_response',
    "version": '3.0.5',
    "display_name": 'Denials & Appeals Response',
    "description": 'Points to "Denials & Appeals Response" in "CAT Agent Skills" and doesn\'t do it itself: A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'denials', 'appeals', 'revenue_cycle', 'payer', 'claims'],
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
        "upstream_slug": 'denials-appeals-response',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e4c2e5d0bdc1fe7f',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class DenialsAppealsResponse(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DenialsAppealsResponse'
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
    print(DenialsAppealsResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
