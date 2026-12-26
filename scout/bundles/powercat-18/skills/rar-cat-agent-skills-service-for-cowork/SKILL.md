---
name: "rar-cat-agent-skills-service-for-cowork"
description: "Investigate, respond, and resolve customer needs faster."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/service_for_cowork", "rar_sha256": "8236b9da7cf699a7d7449e51b10a8638ca39a8f15bfc56f5d088025b261edf9d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Microsoft", "tags": ["customer_service", "case_management", "knowledge"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/service_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `service_for_cowork_agent.py` and in the RCI capsule.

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
