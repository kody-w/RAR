---
name: "rar-aibast-library-copilot-studio-deploy"
description: "Points to \"Deploy to Copilot Studio\" in \"AIBAST Agents Library\" and doesn't do it itself: Deploys an AIBAST library solution into the user's own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/copilot_studio_deploy", "rar_sha256": "3457b2a1794fb46512ca43ddf0c68248c9b9e9789106f59c30fd50600f6ef197", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.1", "author": "AIBAST", "tags": ["copilot_studio", "deploy", "power_platform"]}
---

Deploy to Copilot Studio — Points to "Deploy to Copilot Studio" in "AIBAST Agents Library" and doesn't do it itself: Deploys an AIBAST library solution into the user's own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_deploy_agent.py` and embedded as the fenced Python below (sha256 3457b2a1794fb465…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_deploy_agent.py` first:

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
Deploy to Copilot Studio — Points to "Deploy to Copilot Studio" in "AIBAST Agents Library" and doesn't do it itself: Deploys an AIBAST library solution into the user's own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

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
    "version": '2.1.1',
    "display_name": 'Deploy to Copilot Studio',
    "description": 'Points to "Deploy to Copilot Studio" in "AIBAST Agents Library" and doesn\'t do it itself: Deploys an AIBAST library solution into the user\'s own Copilot Studio environment with their own sign-in: checks first, imports, publishes, and can undo.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CopilotStudioDeploy().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
