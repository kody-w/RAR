---
name: "rar-cat-agent-skills-safety-incident-assist"
description: "Points to \"Safety Incident Assist\" in \"CAT Agent Skills\" and doesn't do it itself: Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/safety_incident_assist", "rar_sha256": "2769c546d1f5732fd94207d5639fa00feb06772532b6177e4379f699bdc69155", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.2", "author": "Microsoft", "tags": ["safety", "ehs", "incident", "manufacturing", "drafting"]}
---

Safety Incident Assist — Points to "Safety Incident Assist" in "CAT Agent Skills" and doesn't do it itself: Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/safety-incident-assist/
  Upstream author: Microsoft
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `safety_incident_assist_agent.py` and embedded as the fenced Python below (sha256 2769c546d1f5732f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `safety_incident_assist_agent.py` first:

```bash
python3 safety_incident_assist_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 safety_incident_assist_agent.py   # or on stdin
python3 safety_incident_assist_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/safety_incident_assist_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/safety_incident_assist_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/safety_incident_assist/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Safety Incident Assist — Points to "Safety Incident Assist" in "CAT Agent Skills" and doesn't do it itself: Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/safety-incident-assist/
  Upstream author: Microsoft
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/safety_incident_assist',
    "version": '2.1.2',
    "display_name": 'Safety Incident Assist',
    "description": 'Points to "Safety Incident Assist" in "CAT Agent Skills" and doesn\'t do it itself: Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review.',
    "author": 'Microsoft',
    "tags": ['safety', 'ehs', 'incident', 'manufacturing', 'drafting'],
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
        "upstream_slug": 'safety-incident-assist',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/safety-incident-assist/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a137ae4c4392c7e1',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.4, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft', 'word:write'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class SafetyIncidentAssist(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SafetyIncidentAssist'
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
    print(SafetyIncidentAssist().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
