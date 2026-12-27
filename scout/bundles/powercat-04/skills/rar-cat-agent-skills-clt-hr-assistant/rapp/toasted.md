---
name: "rar-cat-agent-skills-clt-hr-assistant"
description: "Assistente de legisla\u00e7\u00e3o trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde d\u00favidas sobre f\u00e9rias, 13\u00ba sal\u00e1rio, aviso pr\u00e9vio, jornada e tipos de rescis\u00e3o, e calcula verbas rescis\u00f3rias com mem\u00f3ria de c\u00e1lculo completa usando as tabelas oficiais vigentes de 2026 (sal\u00e1rio m\u00ednimo, INSS e IRRF, incluindo a Lei 15.270/2025)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clt_hr_assistant", "rar_sha256": "c3ab2caac937bf3d929e977dc562a4bda5c524f310e19089585994b3cf4adc66", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Michael Ferro Pereira", "tags": ["rh", "folha", "clt", "brasil", "trabalhista", "rescisao", "inss", "irrf"]}
---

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
