---
name: "rar-cat-agent-skills-microsoft-ai-platform-advisor"
description: "Points to \"Microsoft AI Platform Advisor\" in \"CAT Agent Skills\" and doesn't do it itself: Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/microsoft_ai_platform_advisor", "rar_sha256": "35cedc79e37624b070e2762f093372f15acb1363c1398d5a53c8bf34b552c377", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Rafsan Huseynov", "tags": ["advisor", "discovery", "architecture", "decision_making", "requirements", "risk_assessment", "microsoft_365_copilot", "foundry"]}
---

Microsoft AI Platform Advisor — Points to "Microsoft AI Platform Advisor" in "CAT Agent Skills" and doesn't do it itself: Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `microsoft_ai_platform_advisor_agent.py` and embedded as the fenced Python below (sha256 35cedc79e37624b0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `microsoft_ai_platform_advisor_agent.py` first:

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
Microsoft AI Platform Advisor — Points to "Microsoft AI Platform Advisor" in "CAT Agent Skills" and doesn't do it itself: Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Microsoft AI Platform Advisor',
    "description": 'Points to "Microsoft AI Platform Advisor" in "CAT Agent Skills" and doesn\'t do it itself: Guides a customer through a discovery interview, recommends the right Microsoft AI platform (M365 Copilot, Agent Builder, Copilot Studio, Foundry, Foundry Agent Service, Windows AI Foundry, or Agent 365 as the governance layer), scores technical complexity and risk, and plots them on a 2x2 quadrant chart with planning guidance.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(MicrosoftAiPlatformAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
