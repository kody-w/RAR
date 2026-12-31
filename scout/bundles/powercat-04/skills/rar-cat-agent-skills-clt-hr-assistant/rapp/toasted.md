---
name: "rar-cat-agent-skills-clt-hr-assistant"
description: "Points to \"Assistente CLT para RH\" in \"CAT Agent Skills\" and doesn't do it itself: Assistente de legisla\u00e7\u00e3o trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde d\u00favidas sobre f\u00e9rias, 13\u00ba sal\u00e1rio, aviso pr\u00e9vio, jornada e tipos de rescis\u00e3o, e calcula verbas rescis\u00f3rias com mem\u00f3ria de c\u00e1lculo completa usando as tabelas oficiais vigentes de 2026 (sal\u00e1rio m\u00ednimo, INSS e IRRF, incluindo a Lei 15.270/2025)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clt_hr_assistant", "rar_sha256": "6880a7c645b99b952b4bb4fa33615a84683315e1ddd87698016b1b318a36da9c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Michael Ferro Pereira", "tags": ["rh", "folha", "clt", "brasil", "trabalhista", "rescisao", "inss", "irrf"]}
---

Assistente CLT para RH — Points to "Assistente CLT para RH" in "CAT Agent Skills" and doesn't do it itself: Assistente de legislação trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde dúvidas sobre férias, 13º salário, aviso prévio, jornada e tipos de rescisão, e calcula verbas rescisórias com memória de cálculo completa usando as tabelas oficiais vigentes de 2026 (salário mínimo, INSS e IRRF, incluindo a Lei 15.270/2025).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clt_hr_assistant_agent.py` and embedded as the fenced Python below (sha256 6880a7c645b99b95…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clt_hr_assistant_agent.py` first:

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
Assistente CLT para RH — Points to "Assistente CLT para RH" in "CAT Agent Skills" and doesn't do it itself: Assistente de legislação trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde dúvidas sobre férias, 13º salário, aviso prévio, jornada e tipos de rescisão, e calcula verbas rescisórias com memória de cálculo completa usando as tabelas oficiais vigentes de 2026 (salário mínimo, INSS e IRRF, incluindo a Lei 15.270/2025).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '2.1.4',
    "display_name": 'Assistente CLT para RH',
    "description": 'Points to "Assistente CLT para RH" in "CAT Agent Skills" and doesn\'t do it itself: Assistente de legislação trabalhista brasileira (CLT) para equipes de RH e Departamento Pessoal. Responde dúvidas sobre férias, 13º salário, aviso prévio, jornada e tipos de rescisão, e calcula verbas rescisórias com memória de cálculo completa usando as tabelas oficiais vigentes de 2026 (salário mínimo, INSS e IRRF, incluindo a Lei 15.270/2025).',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CltHrAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
