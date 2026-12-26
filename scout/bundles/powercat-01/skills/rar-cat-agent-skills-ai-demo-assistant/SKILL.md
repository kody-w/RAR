---
name: "rar-cat-agent-skills-ai-demo-assistant"
description: "Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo \u2014 fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_demo_assistant", "rar_sha256": "2e8144519f9b253ce2ef5c25e3e84f8ab5225fde8cc8cfe792674070efbb4f8a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Doak Moore", "tags": ["demo", "copilot", "microsoft_365", "sales_enablement", "content", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/ai_demo_assistant`. The original RAPP
agent is preserved byte-for-byte in `ai_demo_assistant_agent.py` and in the RCI capsule.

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

AI Demo Assistant — Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo — fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-demo-assistant/
  Upstream author: Doak Moore
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_demo_assistant_agent.py` and embedded as the fenced Python below (sha256 2e8144519f9b253c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_demo_assistant_agent.py` first:

```bash
python3 ai_demo_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ai_demo_assistant_agent.py   # or on stdin
python3 ai_demo_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/ai_demo_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ai_demo_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/ai_demo_assistant/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
AI Demo Assistant — Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo — fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-demo-assistant/
  Upstream author: Doak Moore
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/ai_demo_assistant',
    "version": '3.0.3',
    "display_name": 'AI Demo Assistant',
    "description": 'Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo — fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams.',
    "author": 'Doak Moore',
    "tags": ['demo', 'copilot', 'microsoft_365', 'sales_enablement', 'content', 'productivity'],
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
        "upstream_slug": 'ai-demo-assistant',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/ai-demo-assistant/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd2522fa50acd22f6',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class AiDemoAssistant(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AiDemoAssistant'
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
    print(AiDemoAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
