---
name: "rar-cat-agent-skills-microsoft-ai-platform-advisor"
description: "Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/microsoft_ai_platform_advisor", "rar_sha256": "1aec873ffd9736c33607685e81cfa55c6787e85c09aacf038396de5d72e9e507", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Rafsan Huseynov", "tags": ["advisor", "discovery", "architecture", "decision_making", "requirements", "risk_assessment", "microsoft_365_copilot", "foundry"]}
---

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
