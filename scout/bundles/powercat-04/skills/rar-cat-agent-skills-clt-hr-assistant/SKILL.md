---
name: "rar-cat-agent-skills-clt-hr-assistant"
description: "Assistente de legisla\u00e7\u00e3o trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde d\u00favidas sobre f\u00e9rias, 13\u00ba sal\u00e1rio, aviso pr\u00e9vio, jornada e tipos de rescis\u00e3o, e calcula verbas rescis\u00f3rias com mem\u00f3ria de c\u00e1lculo completa usando as tabelas oficiais vigentes de 2026 (sal\u00e1rio m\u00ednimo, INSS e IRRF, incluindo a Lei 15.270/2025)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clt_hr_assistant", "rar_sha256": "c3ab2caac937bf3d929e977dc562a4bda5c524f310e19089585994b3cf4adc66", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Michael Ferro Pereira", "tags": ["rh", "folha", "clt", "brasil", "trabalhista", "rescisao", "inss", "irrf"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/clt_hr_assistant`. The original RAPP
agent is preserved byte-for-byte in `clt_hr_assistant_agent.py` and in the RCI capsule.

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

Assistente CLT para RH — Assistente de legislação trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde dúvidas sobre férias, 13º salário, aviso prévio, jornada e tipos de rescisão, e calcula verbas rescisórias com memória de cálculo completa usando as tabelas oficiais vigentes de 2026 (salário mínimo, INSS e IRRF, incluindo a Lei 15.270/2025).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/clt-hr-assistant/
  Upstream author: Michael Ferro Pereira
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clt_hr_assistant_agent.py` and embedded as the fenced Python below (sha256 c3ab2caac937bf3d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clt_hr_assistant_agent.py` first:

```bash
python3 clt_hr_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 clt_hr_assistant_agent.py   # or on stdin
python3 clt_hr_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/clt_hr_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/clt_hr_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/clt_hr_assistant/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Assistente CLT para RH — Assistente de legislação trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde dúvidas sobre férias, 13º salário, aviso prévio, jornada e tipos de rescisão, e calcula verbas rescisórias com memória de cálculo completa usando as tabelas oficiais vigentes de 2026 (salário mínimo, INSS e IRRF, incluindo a Lei 15.270/2025).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/clt-hr-assistant/
  Upstream author: Michael Ferro Pereira
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/clt_hr_assistant',
    "version": '2.1.3',
    "display_name": 'Assistente CLT para RH',
    "description": 'Assistente de legislação trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde dúvidas sobre férias, 13º salário, aviso prévio, jornada e tipos de rescisão, e calcula verbas rescisórias com memória de cálculo completa usando as tabelas oficiais vigentes de 2026 (salário mínimo, INSS e IRRF, incluindo a Lei 15.270/2025).',
    "author": 'Michael Ferro Pereira',
    "tags": ['rh', 'folha', 'clt', 'brasil', 'trabalhista', 'rescisao', 'inss', 'irrf'],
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
        "upstream_slug": 'clt-hr-assistant',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/clt-hr-assistant/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f698432e1511c22c',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork', 'Scout'],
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class CltHrAssistant(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CltHrAssistant'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(CltHrAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
