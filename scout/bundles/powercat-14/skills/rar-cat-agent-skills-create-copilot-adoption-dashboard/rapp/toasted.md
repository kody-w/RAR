---
name: "rar-cat-agent-skills-create-copilot-adoption-dashboard"
description: "Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/create_copilot_adoption_dashboard", "rar_sha256": "c607e7c191339efe1d16f8a8f9d6cb70942aabc3489634e064e0516f3ba416da", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Sead Borovina", "tags": ["copilot", "adoption", "data", "dashboard", "kpis", "measure"]}
---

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
