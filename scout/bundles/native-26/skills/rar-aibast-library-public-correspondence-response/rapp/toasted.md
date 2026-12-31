---
name: "rar-aibast-library-public-correspondence-response"
description: "Points to \"Public Correspondence Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/public_correspondence_response", "rar_sha256": "65d0aabfabaa613609ee245df71399666df052d579b89a651295eed0ee00dc78", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["government", "correspondence", "constituent_services", "public_works", "drafting", "knowledge_reuse"]}
---

Public Correspondence Agent — Points to "Public Correspondence Agent" in "AIBAST Agents Library" and doesn't do it itself: Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `public_correspondence_response_agent.py` and embedded as the fenced Python below (sha256 65d0aabfabaa6136…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `public_correspondence_response_agent.py` first:

```bash
python3 public_correspondence_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 public_correspondence_response_agent.py   # or on stdin
python3 public_correspondence_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/public_correspondence_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/public_correspondence_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/public_correspondence_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Public Correspondence Agent — Points to "Public Correspondence Agent" in "AIBAST Agents Library" and doesn't do it itself: Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/public_correspondence_response',
    "version": '3.0.1',
    "display_name": 'Public Correspondence Agent',
    "description": 'Points to "Public Correspondence Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.',
    "author": 'AIBAST',
    "tags": ['government', 'correspondence', 'constituent_services', 'public_works', 'drafting', 'knowledge_reuse'],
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
        "upstream_slug": 'public-correspondence-response',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'abaf5faeced9f781',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PublicCorrespondenceResponse(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PublicCorrespondenceResponse'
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
    print(PublicCorrespondenceResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
