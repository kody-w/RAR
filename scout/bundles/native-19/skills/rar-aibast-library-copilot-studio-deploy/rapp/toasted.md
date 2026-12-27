---
name: "rar-aibast-library-copilot-studio-deploy"
description: "Deploys an AIBAST library solution into the user's own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/copilot_studio_deploy", "rar_sha256": "1fbbd9cacd71b99aa1cf5aed1816bf954d9f9e38cf5dccf4c5a30cb39b9faa39", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "2.1.0", "author": "AIBAST", "tags": ["copilot_studio", "deploy", "power_platform"]}
---

Deploy to Copilot Studio — Deploys an AIBAST library solution into the user's own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/copilot_studio_deploy_agent.py
  Upstream author: AIBAST
  Upstream version: 0.1.0
  Licence        : MIT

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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_deploy_agent.py` and embedded as the fenced Python below (sha256 1fbbd9cacd71b99a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_deploy_agent.py` first:

```bash
python3 copilot_studio_deploy_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_deploy_agent.py   # or on stdin
python3 copilot_studio_deploy_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/copilot_studio_deploy_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_deploy_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/copilot_studio_deploy/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deploy to Copilot Studio — Deploys an AIBAST library solution into the user's own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/copilot_studio_deploy_agent.py
  Upstream author: AIBAST
  Upstream version: 0.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/copilot_studio_deploy',
    "version": '2.1.0',
    "display_name": 'Deploy to Copilot Studio',
    "description": "Deploys an AIBAST library solution into the user's own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo.",
    "author": 'AIBAST',
    "tags": ['copilot_studio', 'deploy', 'power_platform'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'copilot-studio-deploy',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/copilot_studio_deploy_agent.py',
        "upstream_version": '0.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'b5986d06c1510ad2',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/templates/copilot_studio_deploy_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class CopilotStudioDeploy(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioDeploy'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(CopilotStudioDeploy().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
