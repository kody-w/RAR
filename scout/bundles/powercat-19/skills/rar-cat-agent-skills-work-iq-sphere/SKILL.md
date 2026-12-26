---
name: "rar-cat-agent-skills-work-iq-sphere"
description: "Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_iq_sphere", "rar_sha256": "261d50ca70ad33a78976bfeb6ebeef3c1e85ca5a5ba8649df5dde9491474d31f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.0.1", "author": "raemone", "tags": ["productivity", "work_iq", "microsoft_365", "data_visualization", "powerpoint"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/work_iq_sphere`. The original RAPP
agent is preserved byte-for-byte in `work_iq_sphere_agent.py` and in the RCI capsule.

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

Work IQ Sphere — Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/
  Upstream author: raemone
  Upstream version: 2.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_iq_sphere_agent.py` and embedded as the fenced Python below (sha256 261d50ca70ad33a7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_iq_sphere_agent.py` first:

```bash
python3 work_iq_sphere_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 work_iq_sphere_agent.py   # or on stdin
python3 work_iq_sphere_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/work_iq_sphere_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/work_iq_sphere_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/work_iq_sphere/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Work IQ Sphere — Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/
  Upstream author: raemone
  Upstream version: 2.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_iq_sphere',
    "version": '4.0.1',
    "display_name": 'Work IQ Sphere',
    "description": 'Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.',
    "author": 'raemone',
    "tags": ['productivity', 'work_iq', 'microsoft_365', 'data_visualization', 'powerpoint'],
    "category": 'productivity',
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
        "upstream_slug": 'work-iq-sphere',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/',
        "upstream_version": '2.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4a98c25ca97a133b',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WorkIqSphere(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkIqSphere'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(WorkIqSphere().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8V6aZPaWJfmX6GzP5SrZac2EMhvvBGjBSShDbSjcoVLu4RWtAI19d/nisRpV79V3T0REzHYkQnS1TnP2Z5zLjd/f/GGPq3bl88vrReVdRW9fHwJoy5os6bP6gpcN4a2WtzqoV3IWdDWXR33C5xYLaa6zRdZ1dcLr5p/R60X9NkYLXB2Yc/3hOOia9KojT4uvEUwdH1dRu2nzoujxZhFE7haheBO6fVBmlXJ4lBPUXuogahFV2Rh9AqgRFevbIqoe/n8y68fXzLw/uXz7y9B4XXg0susRrjoDyVgceFVCbja3IBFFfjcRG1ctyW4FEbx4vnpQxcV8cfFf/xHPnlt0v38+Uu1eL6+vMz/tKFa9Gm06Guv66NwEXiN52dF1t9eF1Qxebdu0UY9cEoHwHd9C6C/vj35XVLdLP453/vwpuQ1ifoPX15qAMGbvfrl5edF3QJ97TC/f52lNB9+fi1mD3z4+bucbvDPUdDPwgDq16/Pz0+xYOH3pVm8+KoftsxTVxsFWRMB4T/YN7/eoD/FPV3y9W3xh7r5uPhrybM9/wR43zLDB3L/WizwAXjy5fUMovjhqaOtx6jyqiD68PPfiQ3SKMiLrOv/R3J/eROcRl4IvPV0yc8fH+H7dQE9bXuX+fdqG5Aw/zeWgOXf1L076u9kPyL7n0QXWRV177H8S3F/9QD0z8Uvf2vbf/XAx0X85YWNClCUrecX0efF748U+eWn8PvFn379A4j+b8XogACCh4SvpVdlcdT1X7/+8lP3uPzTr7/8NDQgiyOv/Dq0xV/J/Cu/PvT8yYPPVR/+/CzQb1Z5VU/V4r2GFr/Xzb+1f7wuLA+Qxffr3efFj5U4v6DFbMQ3pW8u+KEaO4D1Bz/+/PIHYJoKWDMEj9uAP/79338gPz2oh34BAtxnZTSDN9KsW4D/M2u0EfBrlwHHPteB/J8jPCOu48Vv/yvw+k9eElX9py7PiqKDZx79ml2+vnHlb68LA4ip2yzJKq9YaNTh8KV6PDCraNqoi9oR0JJ/66NPoHo/zW8A/y5++7Ogr49nXpvbbw+ezd5ITWOEmdC6oYheZ+h2GlVPoAGg8egaBQMQV9QB0B1ngHk/ApO6ugC83s9mPkAvwgxQRl+3t4ds4IrPs7DffvvN97r0S/XGwPjirY10MFjwDmfx6RMwIi6yJO2/VFGQ1ouffv/jp8X/XvxXTz2EzzoOgPmfjgYI97qqLEDhDCVYBmIAogZY4eHo3/94uhKIqaJ2AcKSxVn09jBIvDwKv/lV56lP2IpY+BHwJ/Bl2dRtP3ekrH9dCPHiHS9QOt+aiT+tu34RRk1UhVEV3IBUD5jz7smqBk0MZFcX3z4uhi56aP3Nb70HxBJUsNf/tpCZA2gzdQF+zDAfi8DDdZUB979H/e06ENL+1C3obyJeF8qcaovGa70mbb2njth7iwtoL98enzv0ooqmL9XcP6PZVY+8f3MPWAQ8EzxD+mmO+SKoS1DkYfdN92ONNzdD49EU2y9V98xpr51DEQCOB0qTIQtnpv/HM6W6tB6K8OE/gHSW9IxC+IzKWw4+h4W3Pr74MmAIulz8/xs7ZkwUx2lbjjK27GKrGNrpzVdBDfSBdW8zE5gIFiBh3uri+5TwjQm+EeKXqshA4NvbP95WPjz8XPNGMkMLHKJR2kM+CC/w1Sz3kX1zNrXtnLfel+ob886WPWgGBACUKkjlOYO+KXzY/USagnqcP3/vwo9oteHsBZBhi2bwCxD9OIpC3wtygKqdK+gZBJCK0VxNU5oF6Z+sWgDpIOJA/gKAyEBNAHZ+uE6p+4df47Yuvy/P5qkJoAiHAKCdw/O6sEERzInQgcoDo8+8Bnjhp4eoRRkBHwOI7x7uUq95AzNH+QnQe8biR/8/b31P2geSGTyQ6YVeDzw5zZQZRte3uL6jfEYKQC3nMns89OdgPy1d/Ngg/vGleiB8Z2lQvcXcW39wzQIkatk9cm8mnw4QSBk90wfkwaONvr51wrdW+47l84KhjAX1xlSPlrH4UH4riUffMv8ck8+LtO+b7jMMvy97TbI+HfzXrIb/pf/80IY+ZZdPb7UD/0numws+L55bhD/de+bh5wX2irwi8y0pC6I50Z6vz4uhei/7Dz+8f8bpEYco/AgoauYzkCVzSnZpFD4mAy36HkiAowZ1O7NjcQMd8L1VfFsC+kXSRsm8+K11dHPHmUCTe8gGrv5SvQf7WQiAiqtk7nNd/UOBPnomCN1bZN4pHdyqeqA7nMen5LFFKWZzu+jlczUUxceXyiujf92azCwNsg/4at6/gDoAw0efRY9P3hBms8Pm93/eeqmPN14xl0o9d7yZkvtvjnuADVuAZK6tJJuJ+eMCAEz69IF/mutrbus+sKfrQJMMZ8D9rZkRvm1d5mHnfRL6VwSPEgXcEtaf50r9uJin1o+L9wH04+LbluCxW6sGsNv6ZR5+Z5vBUvDrfe37ztKPXn79CxjPWfjvQTzp48ng/txhZhP/wiYgrY0uA2hp4Yznu4Hf9dZvyv544Ozf9om/v3xjiGeUnpPbY3cMesjc1GD0FQEKwee3DAP3/ruZ7rkcEBiYMsB6jEDDFRJ4a8QLcdxbb8g14ceRT0R+FMV4gEabVeCtvJXvbYglGcarMIzIJYku18sQR2Mg7y0tv86NOpshYOFytVmTWIjGUUD4mw2ChMjax5EQJQISwTHfCzE/Cr4/moO6e9r1ZsfstPfx8pGXb+b9/uITS7CSX3YC9fZiYMjylo7kDzQPtURIRcYm7w3RcpTL2iorb3OzVxcsGnb3UC2hcsmlZiYcO1QzBMqzehSPCpakqvX+gGKUJeRaWKl4eEMq+7TpzBuVbZyhJ+GBGpstrA4xvGEOEd9voqwWeQu71FVjtpJpiSukTkJYv7uUI2ZoKeSDNexWFcfW0DZ29f2yOorGhsQ1v5VUxzlmcD25ML2H9vned13P1Iez7LRIQVzKPSEIqbLfl2qaLcsj4fo2hznWKHGCy17S5jSgptmejoOF0dXucIS5IjfaXbJETq1BYYmbCvtUveYh53dQjqsZOlb1iKs1dvfunbHeQBB3ivKrX9ebvkBuzcEpdbSs7vAKVguktTW93dqBqI96K1AlWdSuXVew5ln7q8KLVYWza7QTBvmercMdGomcFPq5HBonVO6gg86o7l5uZNiLj23nxNed5Cm2RnJ1G7uyqa2diHFPmlZySuJnw2gpcih6V71VrOGMHNqDIO9tbQ83nDueSRLEYzSk297lD3wlwN6lslbVqhLTw+3ajYXLSU7S3aU4E2kFrpa+pNdco2i7MfB36xVnRrlKIbEQho16KbfKztuV4rmVzWVk2eYu7fpjfl3vALbNFaYcb63HaajQO/oKDX5XudntonQU1V2ZBi9cmpW1lNuecBatLtfS2qMjo/CUMcnuqihqC9nWo2vUXcoUxta2/bN5PYuIqzviUJgQvHQP13YDwimtmlNqnttai0STSOBow5os2qyYwow4o4WrO8QKVMKtse09iIV1EJywLQwT1zu8G0gxv58jGHX5vS+dLlfpcIgzXxiZ1YVi7hsrdzk6rq6Y3muZw5X0Jk/c8qb57nHVVWJx3Vs2ihxJ2TxhXX221RY5NteKge86K3Jbg/f6SWbPEDQMeAuSJR5jonDO5Nof8HiaXAzlONSgpeJC7+pl11O9vjSFVS41AVHb8TJb0u6qPU06KLfMPJllhN+VxDF226muCQE5bcMkC8wzvtfS7pg4wWl/zDu33u7NgJL3BK2JqWMhdKs1kxYmx34j2KgjblwCrrj8uo2hoBxQsTEYWSxuyV22iiRR40LuOc1mckvCLOTmT1KY+ecGMWDs2KyOZtyi1XK733f9zfTEZO8vQxdnXIUsaau/u76k+Oc9liUJaltXDtmrwbZu8R1PCPptsMWuHLwjgR0wjT5R+ElJ12baWm1p9MpNsvNyNDCfvARVJm+pk8nc1pTYsOr2ZiV2UNHKgR5aDop5+zyO3CVbCu76HJKtSsadcRWkXKLP4SGFJje935MKi/e8sO+hdSecWPFs28neuJA9Jygsf0EmdUOF5nHaQqJ8ID3xLhvSEo+zkrFj2R0ExHMZ+Hq+xySMTTUREkWuJH1zbhKX5qP8oF0tWgl0Ag+gbW7XLMPq/EEFGcJdD1MWnCDT5bMzW8AbdFvaouqU5fKkGEtDXqXEbRRTqj0wmro9+L29cZIpEntsrGWG0/dGjnL4qc0t5SwQGuQ1TcZWDp2iR1cJoZYzJ2/t3PKSi48RGt9xb4rjJvUFg5OWWqoeg6CJ7/TFbMTk1KW9wOibKNnxMi1dtySreZI4TjYD7xicWtXXJaegOaW6+nFgdllIhIdJN+jrkqgCUZhUflNrxzscl6s0gvRShiWN4MvB3+Pi+qLqKOaLUePe+lEwYJ4nbeacT7m+jIzeogR90/HN5sAbShIGhh8wIodnd6Q7+giVA5ad2vzq2lhj3hHn5vR5sy57PlWzCa6c80Vu9eWtI+wdNg3LzXGT12EyMBdUGI40ksf76oCB/EHFc7HLalK4IJUSY1qw1SlYSk54HcXbXVQRUoSsOPY0MFWc7VVvUytXd0PyNzJjtaMdT/6G2kYGhyCoU/c+bzOxvJpoIyM7Ci0o/9bD5Q6XT4J9Fm7Udai1+qLJVQCoa8+4YpZynCghwYmuWlNZ0hhfNucs2MRYKCphqQxxLhnmgZXqjIeucpvwrttywcUrSg+y+A2qaQZmX9McFpm9ZLmtE19CtLxXd2V9NWKmuJc3Vc/TrtW6ikZQMr+eLE49Qa4l+4rs+9p01TdpDLN3guQiDZadajOUdxfpxo1IMIJtruVtRN8l9RrbeSAF5Y6qbbFd69erxZm6OupoHeqgdxWK3URiRg06om7PheAHtqVxdznfOIoiGqjGdwSVr0857li2MNApkSiqxkiSsmvWUXBlpLUS7DE26ghRDnUwIcuUqWhWZZ5cIoZEabvbIIO5tGyIteXR1onCLS3k2Bf6rUYtVNzt9aF1rHVz1uRzG/KFXQiOZGCyJfnZtRJFU5ER0jOqloY0tseTzZbKy6BLxO5QrXIPZ1hk35Gy4BO5dp18CjeNiz8dx8na7Y8tiqChWwbeeDa3jJtXKrfuHPdsmqfW1BlYY7kBNOmdfUua4Bg1KrFMq3HVC3CZSjqrHgeoNWFbwgTGcSyFTpY0bbv9XvfDyXGa3a4XzBBeOvV5d+skhcSXq4IKmAnuOXVPBTSgTl7ZWmGPiS5dCtTNFvgcgZVIMHROmoa00L0Jpssp8ZwdBo1tEUVMScOHqthzm2UeulliRM5F8U8xYATpnDOpzMQnxM3OauEcHCFOd9ddvkWlEr/qhXmUoTVL2T1NB7sjV9BTF+DWlucbOSXTlK9cNilEfCvkZqVYPtVhfENiNSvmBK2ulIPAqLajyHpYL7HBujL8PjpibE2nuiMIGQm5NsTL7K4r7mOG4DrKHE8ydb/hYmFAAZcWVzpAkr2nk3vasY3prhLBoQxo60ClCIWQ8lovPDfX4H61rdYYFkVmUliMpfFKXSCRefPPQrLaaxciuI4Mi19BBfQ2c9xnCbvzI7yrkyrO78JOnOpTRrqMfa8ketcbJ59tEaaBm23TWnvTmGyHtibEV8yWPbrB9jBONCKYF5jcULijsWKK1rJ6KjX5hivhrV5t00xXeA5p5IkzGi1CtkTqmGSkrzlfOjsS1KnOTcIpDmx7IbpbT/5pHaOp6K/amF1qeMlNll/bWugPuUVhtLu7yGO9P/v7yyWzvSGYDCrUDmxiwYAJiEE+2gRCHxCXggkzuJ1laqfXNOGmMgl6HbEmUmu4DP6QWlJVmiGaLNe3XsbF0ENFChKPXMt2h16o9a3QFo0pdIkwant0l9x4oy3P0C6VzQqAoyjZLWh/r5xBKYnXLBcIJGtLGjCTd1+dnNii6Sbh69KiRpQZWQYvMXe7Um8sUeyOU2irAxrLx8sVsux97yMO4xo5c7XvXT/t0D2Cq0e01ioRaaxqj4f+pbVORiRwjmvtGo/mEzrcT/ipWwd0hBBLTS3xbH2xGYTp6nHskFwlbe2ccIY9rFhKJYXBMvX9LnAM6ganPXT16vImdetlzaF66l7yRkXPnIT45VQRDa3LK9tj0X6/6824p0bsoieZoG7uJsSYSsajTUkhRHMwyiDlUfoWxI7SXbHMLCsMP4pOfkBkZV8ZYaDVx1voOS7gG2bd7ogt2p1zwzYwiWluDj2Jeyfs032InmAryfx+aRI+Gt1X935gNxDht6HXbrD9uT100XZ1YlZkahsWcTDvRLrLrHM/2QasFRPXZbeAQfcZ7A7pErPiW+K1tBjdVqwcstaKhIpjYNvBPUoEbyvWVzBMNCa51aKkcy5OsRoU/SiQjErU0EVe0cRAaJESn+lwc7sCJWgCdtXteF31iNpldnneuCkDm2plI8vzFEHoaIJ9TaIQCgv4uZgGjT/jWQlFErbRUjLj1ju1Cb0CK6SMO1qQdL7Q0w6hDTUREq124FonDlRN0BFkGds2Y4y0Xwk6X7IEc2P54sxQpxQyDjGrDaPnOusOd6t6UMQh2aRmwFenoN8U9R2Ei4wCxL+d+Xte7od0r7m0T8oyzrdMX6taAI+qghSe1EM7xwAbP8fSN3dnc++SagetvVu7daKDcjT7842hyZFmq8193UJ3ybcsn46VE7pD0PXGlMxDf8F5ERsRVCK7w+qKTWkBMgIR0ISruyQ6HJCB48N+BZ3w+9YwkdH1zmuu1rgd6IeGPY5uVA0bHw2w1lHZgtVaPzAOPoRzLUwZEg22MQW07m2Dcg5XvrogoAVDN6EyDR4r1tuYZxPSUo1a21HtUaYPjnKq2qV01RGrRImhGqmQ23Y87aiVAu+Py31toowXKWdPrmK2ufiHbQ3Yb4uFB73odg2qXaLddoSLIxTFUtNg29OQwFs0HxVUJ3WrWPdnbSVt46PQ3SsRb2yVTdwTpuxSvDZFgtzIF6ZdhVRnHuDNRhWIuosCaUfGsOJccWnwM2XcY+e0TlflidvguVEczOuyWF5dRqIuKNpAikpCxiqgMczHJT/i7q7EYWKAWFaVZORVNvyBE8d2kiPn0CCOteEl3DHVHtLvWKmu0bQVaRdwcdurvUOkIBMwKyRctwouaHvKEJQ9s8K5IaRpR/KXiYZOFnW0RsIhJD/vMXU6MSK9ZkeCITnSYq7DgaaW3M0naiNcjUzqW/5Sc5eUpOHNmj1ByqpdB8PZjlFvg98RfIwu2I3XplMAr/t03Xv96qhEwTprhXWP+ZsKl/d5NF5Dkqz3vsCH9jKDCQxfHsboFDjhYJO1vjkjUo84SFAsaevO9AzVkLqKupEIj96wQ531ecc53hIzpKvRdusVaFMFSeRWIe+QFBl3IhUtCWcbrZQ1KeWXzSVnmr2lWa6xki5NbA3XC1JSljGYd7C/b70MUqGWWd/oKdB9WKRJ1t8JEELfqqWhgNkh38pBfKGPxHq8RrSphGooaJIGXTZSZBHFFSG3VBjoLBlppr9fS7FoxKG73rekGIxcqTU8M6w7cbkqHQi14C1+rvo1wfhUv75nBns7MmKOpgM61MeNdzMIFTdJ3m9O8ObiI1u4keC+ZH1lFGG5OUYja5PtWdrU8Laqt/UBamRCWKaZzYU7Gx7L/iwGlzVIrdbnxJ6oDKjAs7yfDu20kWttTETOtnt9e5fOQQgzF5ljD2V6r5yGS/WYJY8c7nrlUoliVuws/UTq0y3gbz3Kr/ukjwOCrdeGLe1gPGR3jFPUUbfl72BWjxtsZSCo4YbhdpQutVEtG6TRYL5JFXvX5Xi50cc1thPwy/7QqFfLtS1GOoREhSRraeSlmEOdhuVh67Y5DLzFbTcarLu9c72D+UG1OeVY1WNwo8qKApPGEjDxSrMP/h22YiY6V3FzQUNki9eSCLCntUH6YMwzz5GuN8huOPlDMJChDwgTQ/r4NrBXF7CPtmlJHWzGMgcUPAJvMAMNt1de7XiKdeXEg6p7fcRwLr4fD2gEOjALdnKcjq5zPpfMXiJIwB2QwXPOSir6hOLKVHaTG9E3Bn+6LA/GlLXT9Y5kAtir+9XhyBmn5Z7aE+L1Wp+6nRPcA3+itiE33uId2W3vUWXIfVYoCj1K/bCGErQ6V8pQ8o4OZXxWr8utqZDauLs2h5Ziemis16sYYppl748OztvhPRhVGr46W8k0MySNxLhIpAOUQsUqsI4JqN8wJxlymbNBfFydoZXF4T3Y55jYRSVypQ3csTjcpQnXyLweDmGw0dyBdJuwPURLadxPzg0PxjjBClze3OwK2m9W3cFHSwbexuP9PBpCx4jnanVv1jDc6bWRqu3g2FFGnsZMr4hJh8B2fLuldqi6gjn/JLWJkEVEdqoNNYOGPQ+aX3spq7sjJgMgxDteVBOUrE8Skp8atUo35nl11FjvHhDQ8ggor2rvUELm2ATh6hquHYIoGBaqFHfjhQi0j8pTZNzOmM6O7nJ0OhffBzd+o0wbvCvQLSqrk0qEZbLEIbLlmxCG7+PSM9l02pXB2C+lmNyWIShK4MxreLf4NhzHwEq1Y4aj6XFUNxEbr+R0cxNylKKof758fJlPTJ7nHn/zRwjz987/z77+fvum+tuB5uPAIfLCzw9dn/8OwK8fX9ogA+rfvr/viiF5fv39n7+9//Tno7B58e3t0H4+VL323056ei+Z/y7t5e1Yos/GrJ/tfAIA796P377ixGo+/fB67+uYdYNXZPe38whgyHz83MzHzzPE52kaQLZ8RV7Rlz/+DxUrP1ehJwAA -->
