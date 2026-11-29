---
name: "rar-cat-agent-skills-service-for-cowork"
description: "Investigate, respond, and resolve customer needs faster."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/service_for_cowork", "rar_sha256": "7df81f600fed922b7be3fcaecbdf33a67105dc2d36d28b0a8ea5dd69c46289cb", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.1", "author": "Microsoft", "tags": ["customer_service", "case_management", "knowledge"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#service-for-cowork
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `service_for_cowork_agent.py` and embedded as the fenced Python below (sha256 7df81f600fed922b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `service_for_cowork_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#service-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/service_for_cowork',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#service-for-cowork',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'aa2b4f303d76ea08',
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
