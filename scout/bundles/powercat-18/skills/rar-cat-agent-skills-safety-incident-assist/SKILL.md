---
name: "rar-cat-agent-skills-safety-incident-assist"
description: "Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/safety_incident_assist", "rar_sha256": "d8e565af6fbca16137e2e1543ac7bcc2b7b8a5eebde5ef029171f6b9f71a1c19", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "2.1.0", "author": "Microsoft", "tags": ["safety", "ehs", "incident", "manufacturing", "drafting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/safety_incident_assist`. The original RAPP
agent is preserved byte-for-byte in `safety_incident_assist_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#safety-incident-assist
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `safety_incident_assist_agent.py` and embedded as the fenced Python below (sha256 d8e565af6fbca161…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `safety_incident_assist_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#safety-incident-assist
  Upstream author: Microsoft
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/safety_incident_assist',
    "version": '2.1.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#safety-incident-assist',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '3617b047102aba03',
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
