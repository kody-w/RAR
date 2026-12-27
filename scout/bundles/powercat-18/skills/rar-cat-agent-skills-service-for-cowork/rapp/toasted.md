---
name: "rar-cat-agent-skills-service-for-cowork"
description: "Investigate, respond, and resolve customer needs faster."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/service_for_cowork", "rar_sha256": "8236b9da7cf699a7d7449e51b10a8638ca39a8f15bfc56f5d088025b261edf9d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Microsoft", "tags": ["customer_service", "case_management", "knowledge"]}
---

Service — Investigate, respond, and resolve customer needs faster.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `service_for_cowork_agent.py` and embedded as the fenced Python below (sha256 8236b9da7cf699a7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `service_for_cowork_agent.py` first:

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
Service — Investigate, respond, and resolve customer needs faster.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.2',
    "display_name": 'Service',
    "description": 'Investigate, respond, and resolve customer needs faster.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(ServiceForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
