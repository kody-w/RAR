---
name: "rar-cat-agent-skills-agent-performance-triage"
description: "Turn a live agent's analytics and transcripts into a diagnosis and a prioritized improvement backlog."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_performance_triage", "rar_sha256": "3c576e2c8b675310500718c5f909bbc67116ea75f1eb3f8c6594c44f306fa07f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marco Zama", "tags": ["copilot_studio", "analytics", "optimization", "operations", "post_launch", "backlog", "assessment", "monitoring"]}
---

Agent Performance Triage — Turn a live agent's analytics and transcripts into a diagnosis and a prioritized improvement backlog.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-performance-triage/
  Upstream author: Marco Zama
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_performance_triage_agent.py` and embedded as the fenced Python below (sha256 3c576e2c8b675310…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_performance_triage_agent.py` first:

```bash
python3 agent_performance_triage_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_performance_triage_agent.py   # or on stdin
python3 agent_performance_triage_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_performance_triage_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_performance_triage_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_performance_triage/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Performance Triage — Turn a live agent's analytics and transcripts into a diagnosis and a prioritized improvement backlog.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-performance-triage/
  Upstream author: Marco Zama
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_performance_triage',
    "version": '3.0.3',
    "display_name": 'Agent Performance Triage',
    "description": "Turn a live agent's analytics and transcripts into a diagnosis and a prioritized improvement backlog.",
    "author": 'Marco Zama',
    "tags": ['copilot_studio', 'analytics', 'optimization', 'operations', 'post_launch', 'backlog', 'assessment', 'monitoring'],
    "category": 'analysis',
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
        "upstream_slug": 'agent-performance-triage',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agent-performance-triage/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '45f532880077b381',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.4, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:assessment'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class AgentPerformanceTriage(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentPerformanceTriage'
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
    print(AgentPerformanceTriage().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
