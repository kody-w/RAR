---
name: "rar-cat-agent-skills-agent-performance-triage"
description: "Points to \"Agent Performance Triage\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a live agent's analytics and transcripts into a diagnosis and a prioritized improvement backlog."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_performance_triage", "rar_sha256": "461c4274d38f840205837a250b2d8fa05be81df8f2b2764c263dba13a6b73c56", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Marco Zama", "tags": ["copilot_studio", "analytics", "optimization", "operations", "post_launch", "backlog", "assessment", "monitoring"]}
---

Agent Performance Triage — Points to "Agent Performance Triage" in "CAT Agent Skills" and doesn't do it itself: Turn a live agent's analytics and transcripts into a diagnosis and a prioritized improvement backlog.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_performance_triage_agent.py` and embedded as the fenced Python below (sha256 461c4274d38f8402…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_performance_triage_agent.py` first:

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
Agent Performance Triage — Points to "Agent Performance Triage" in "CAT Agent Skills" and doesn't do it itself: Turn a live agent's analytics and transcripts into a diagnosis and a prioritized improvement backlog.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Agent Performance Triage',
    "description": 'Points to "Agent Performance Triage" in "CAT Agent Skills" and doesn\'t do it itself: Turn a live agent\'s analytics and transcripts into a diagnosis and a prioritized improvement backlog.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AgentPerformanceTriage().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
