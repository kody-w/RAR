---
name: "rar-cat-agent-skills-ai-demo-assistant"
description: "Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo \u2014 fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_demo_assistant", "rar_sha256": "2e8144519f9b253ce2ef5c25e3e84f8ab5225fde8cc8cfe792674070efbb4f8a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Doak Moore", "tags": ["demo", "copilot", "microsoft_365", "sales_enablement", "content", "productivity"]}
---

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
