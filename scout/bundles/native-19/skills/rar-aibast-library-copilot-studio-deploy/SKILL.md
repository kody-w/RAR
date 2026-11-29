---
name: "rar-aibast-library-copilot-studio-deploy"
description: "Deploys an AIBAST library solution into the user's own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/copilot_studio_deploy", "rar_sha256": "1fbbd9cacd71b99aa1cf5aed1816bf954d9f9e38cf5dccf4c5a30cb39b9faa39", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "2.1.0", "author": "AIBAST", "tags": ["copilot_studio", "deploy", "power_platform"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/copilot_studio_deploy`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_deploy_agent.py` and in the RCI capsule.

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
