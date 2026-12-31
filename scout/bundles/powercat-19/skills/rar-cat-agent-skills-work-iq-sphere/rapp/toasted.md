---
name: "rar-cat-agent-skills-work-iq-sphere"
description: "Points to \"Work IQ Sphere\" in \"CAT Agent Skills\" and doesn't do it itself: Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_iq_sphere", "rar_sha256": "86333646851bb1c460fe3161ccb1903ec8e0b98ee6d29f0813a8f37d7c467412", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "4.0.2", "author": "raemone", "tags": ["productivity", "work_iq", "microsoft_365", "data_visualization", "powerpoint"]}
---

Work IQ Sphere — Points to "Work IQ Sphere" in "CAT Agent Skills" and doesn't do it itself: Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/
  Upstream author: raemone
  Upstream version: 2.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_iq_sphere_agent.py` and embedded as the fenced Python below (sha256 86333646851bb1c4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_iq_sphere_agent.py` first:

```bash
python3 work_iq_sphere_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 work_iq_sphere_agent.py   # or on stdin
python3 work_iq_sphere_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/work_iq_sphere_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/work_iq_sphere_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/work_iq_sphere/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Work IQ Sphere — Points to "Work IQ Sphere" in "CAT Agent Skills" and doesn't do it itself: Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/
  Upstream author: raemone
  Upstream version: 2.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_iq_sphere',
    "version": '4.0.2',
    "display_name": 'Work IQ Sphere',
    "description": 'Points to "Work IQ Sphere" in "CAT Agent Skills" and doesn\'t do it itself: Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.',
    "author": 'raemone',
    "tags": ['productivity', 'work_iq', 'microsoft_365', 'data_visualization', 'powerpoint'],
    "category": 'productivity',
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
        "upstream_slug": 'work-iq-sphere',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/',
        "upstream_version": '2.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4a98c25ca97a133b',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WorkIqSphere(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkIqSphere'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(WorkIqSphere().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
