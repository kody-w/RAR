---
name: "rar-cat-agent-skills-service-for-cowork"
description: "Points to \"Service\" in \"CAT Agent Skills\" and doesn't do it itself: Investigate, respond, and resolve customer needs faster."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/service_for_cowork", "rar_sha256": "cc467f25778fe6a12244d06fe0de7c7a54f550ff30926e66de7b303f1f312be5", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.3", "author": "Microsoft", "tags": ["customer_service", "case_management", "knowledge"]}
---

Service — Points to "Service" in "CAT Agent Skills" and doesn't do it itself: Investigate, respond, and resolve customer needs faster.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/service-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `service_for_cowork_agent.py` and embedded as the fenced Python below (sha256 cc467f25778fe6a1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `service_for_cowork_agent.py` first:

```bash
python3 service_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 service_for_cowork_agent.py   # or on stdin
python3 service_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/service_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/service_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/service_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Service — Points to "Service" in "CAT Agent Skills" and doesn't do it itself: Investigate, respond, and resolve customer needs faster.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/service-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/service_for_cowork',
    "version": '3.0.3',
    "display_name": 'Service',
    "description": 'Points to "Service" in "CAT Agent Skills" and doesn\'t do it itself: Investigate, respond, and resolve customer needs faster.',
    "author": 'Microsoft',
    "tags": ['customer_service', 'case_management', 'knowledge'],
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
        "upstream_slug": 'service-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/service-for-cowork/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f8fad8874a3e7317',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.5, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['word:investigate'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class ServiceForCowork(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ServiceForCowork'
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
    print(ServiceForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
