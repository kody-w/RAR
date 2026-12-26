---
name: "rar-cat-agent-skills-safety-incident-assist"
description: "Prepare cited incident drafts from supplied local evidence, with draft classification, proposed unsent routing, and a write-up for qualified EHS review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/safety_incident_assist", "rar_sha256": "9ce6bc9815fc0408e57a36987388f8a94060a4140e85e8366bc32c47420b7601", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.1", "author": "Microsoft", "tags": ["safety", "ehs", "incident", "manufacturing", "drafting"]}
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
