---
name: "rar-cat-agent-skills-create-copilot-adoption-dashboard"
description: "Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/create_copilot_adoption_dashboard", "rar_sha256": "c607e7c191339efe1d16f8a8f9d6cb70942aabc3489634e064e0516f3ba416da", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Sead Borovina", "tags": ["copilot", "adoption", "data", "dashboard", "kpis", "measure"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/create-copilot-adoption-dashboard/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `create_copilot_adoption_dashboard_agent.py` and embedded as the fenced Python below (sha256 c607e7c191339efe…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `create_copilot_adoption_dashboard_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/create-copilot-adoption-dashboard/
  Upstream author: Sead Borovina
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/create_copilot_adoption_dashboard',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/create-copilot-adoption-dashboard/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '83105a81c8ae9cda',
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
