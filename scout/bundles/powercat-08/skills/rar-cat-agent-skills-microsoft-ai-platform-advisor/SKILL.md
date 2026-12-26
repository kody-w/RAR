---
name: "rar-cat-agent-skills-microsoft-ai-platform-advisor"
description: "Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/microsoft_ai_platform_advisor", "rar_sha256": "1aec873ffd9736c33607685e81cfa55c6787e85c09aacf038396de5d72e9e507", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Rafsan Huseynov", "tags": ["advisor", "discovery", "architecture", "decision_making", "requirements", "risk_assessment", "microsoft_365_copilot", "foundry"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/microsoft_ai_platform_advisor`. The original RAPP
agent is preserved byte-for-byte in `microsoft_ai_platform_advisor_agent.py` and in the RCI capsule.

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

Microsoft AI Platform Advisor — Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/microsoft-ai-platform-advisor/
  Upstream author: Rafsan Huseynov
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
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `microsoft_ai_platform_advisor_agent.py` and embedded as the fenced Python below (sha256 1aec873ffd9736c3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `microsoft_ai_platform_advisor_agent.py` first:

```bash
python3 microsoft_ai_platform_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 microsoft_ai_platform_advisor_agent.py   # or on stdin
python3 microsoft_ai_platform_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/microsoft_ai_platform_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/microsoft_ai_platform_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/microsoft_ai_platform_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Microsoft AI Platform Advisor — Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/microsoft-ai-platform-advisor/
  Upstream author: Rafsan Huseynov
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/microsoft_ai_platform_advisor',
    "version": '3.0.3',
    "display_name": 'Microsoft AI Platform Advisor',
    "description": 'Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance.',
    "author": 'Rafsan Huseynov',
    "tags": ['advisor', 'discovery', 'architecture', 'decision_making', 'requirements', 'risk_assessment', 'microsoft_365_copilot', 'foundry'],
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
        "upstream_slug": 'microsoft-ai-platform-advisor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/microsoft-ai-platform-advisor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2ca905898bcb60d9',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.5, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:decision_making'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class MicrosoftAiPlatformAdvisor(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MicrosoftAiPlatformAdvisor'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(MicrosoftAiPlatformAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
