---
name: "rar-cat-agent-skills-safety-incident-assist"
description: "Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/safety_incident_assist", "rar_sha256": "9ce6bc9815fc0408e57a36987388f8a94060a4140e85e8366bc32c47420b7601", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.1", "author": "Microsoft", "tags": ["safety", "ehs", "incident", "manufacturing", "drafting"]}
---

Safety Incident Assist — Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `safety_incident_assist_agent.py` and embedded as the fenced Python below (sha256 9ce6bc9815fc0408…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `safety_incident_assist_agent.py` first:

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
Safety Incident Assist — Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '2.1.1',
    "display_name": 'Safety Incident Assist',
    "description": 'Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(SafetyIncidentAssist().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
