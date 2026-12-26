---
name: "rar-cat-agent-skills-agent-performance-triage"
description: "Turn a live agent's analytics and transcripts into a diagnosis and a prioritized improvement backlog."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_performance_triage", "rar_sha256": "3c576e2c8b675310500718c5f909bbc67116ea75f1eb3f8c6594c44f306fa07f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marco Zama", "tags": ["copilot_studio", "analytics", "optimization", "operations", "post_launch", "backlog", "assessment", "monitoring"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agent_performance_triage`. The original RAPP
agent is preserved byte-for-byte in `agent_performance_triage_agent.py` and in the RCI capsule.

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
