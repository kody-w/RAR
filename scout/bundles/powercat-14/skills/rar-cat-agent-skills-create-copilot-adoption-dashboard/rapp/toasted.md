---
name: "rar-cat-agent-skills-create-copilot-adoption-dashboard"
description: "Points to \"Copilot Adoption Dashboard\" in \"CAT Agent Skills\" and doesn't do it itself: Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/create_copilot_adoption_dashboard", "rar_sha256": "6648d387fcfa23dc82d3e979d50e30265f7703520fcf603e35eeba326ac49ef9", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Sead Borovina", "tags": ["copilot", "adoption", "data", "dashboard", "kpis", "measure"]}
---

Copilot Adoption Dashboard — Points to "Copilot Adoption Dashboard" in "CAT Agent Skills" and doesn't do it itself: Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `create_copilot_adoption_dashboard_agent.py` and embedded as the fenced Python below (sha256 6648d387fcfa23dc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `create_copilot_adoption_dashboard_agent.py` first:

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
Copilot Adoption Dashboard — Points to "Copilot Adoption Dashboard" in "CAT Agent Skills" and doesn't do it itself: Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Copilot Adoption Dashboard',
    "description": 'Points to "Copilot Adoption Dashboard" in "CAT Agent Skills" and doesn\'t do it itself: Using exported files from MAC usage reports, build html Copilot Adoption Dashboard with integrated framework that suggest next steps',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CreateCopilotAdoptionDashboard().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
