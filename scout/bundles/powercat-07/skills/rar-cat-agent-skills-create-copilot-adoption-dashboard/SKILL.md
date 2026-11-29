---
name: "rar-cat-agent-skills-create-copilot-adoption-dashboard"
description: "Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/create_copilot_adoption_dashboard", "rar_sha256": "0d787f8e619c5a2311d8a2aed5248188d98fbee89fabcddede6bae453ea83a72", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Sead Borovina", "tags": ["copilot", "adoption", "data", "dashboard", "kpis", "measure"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/create_copilot_adoption_dashboard`. The original RAPP
agent is preserved byte-for-byte in `create_copilot_adoption_dashboard_agent.py` and in the RCI capsule.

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

Copilot Adoption Dashboard — Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#create-copilot-adoption-dashboard
  Upstream author: Sead Borovina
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `create_copilot_adoption_dashboard_agent.py` and embedded as the fenced Python below (sha256 0d787f8e619c5a23…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `create_copilot_adoption_dashboard_agent.py` first:

```bash
python3 create_copilot_adoption_dashboard_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 create_copilot_adoption_dashboard_agent.py   # or on stdin
python3 create_copilot_adoption_dashboard_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/create_copilot_adoption_dashboard_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/create_copilot_adoption_dashboard_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/create_copilot_adoption_dashboard/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Adoption Dashboard — Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#create-copilot-adoption-dashboard
  Upstream author: Sead Borovina
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/create_copilot_adoption_dashboard',
    "version": '3.0.0',
    "display_name": 'Copilot Adoption Dashboard',
    "description": 'Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps',
    "author": 'Sead Borovina',
    "tags": ['copilot', 'adoption', 'data', 'dashboard', 'kpis', 'measure'],
    "category": 'pipeline',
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
        "upstream_slug": 'create-copilot-adoption-dashboard',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#create-copilot-adoption-dashboard',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '93bbfbf45337f23c',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:data'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class CreateCopilotAdoptionDashboard(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CreateCopilotAdoptionDashboard'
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
    print(CreateCopilotAdoptionDashboard().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
