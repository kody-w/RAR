---
name: "rar-cat-agent-skills-bc-dimensions-policy-designer"
description: "Points to \"BC Dimensions Policy Designer\" in \"CAT Agent Skills\" and doesn't do it itself: Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_dimensions_policy_designer", "rar_sha256": "5ce2e7299f08a60fb6a5c52c05602030b5160b6b63d4604298cc7beaa1428179", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.2", "author": "Fernando Artigas", "tags": ["business_central", "finance", "dimensions", "configuration"]}
---

BC Dimensions Policy Designer — Points to "BC Dimensions Policy Designer" in "CAT Agent Skills" and doesn't do it itself: Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-dimensions-policy-designer/
  Upstream author: Fernando Artigas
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_dimensions_policy_designer_agent.py` and embedded as the fenced Python below (sha256 5ce2e7299f08a60f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_dimensions_policy_designer_agent.py` first:

```bash
python3 bc_dimensions_policy_designer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bc_dimensions_policy_designer_agent.py   # or on stdin
python3 bc_dimensions_policy_designer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/bc_dimensions_policy_designer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bc_dimensions_policy_designer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/bc_dimensions_policy_designer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
BC Dimensions Policy Designer — Points to "BC Dimensions Policy Designer" in "CAT Agent Skills" and doesn't do it itself: Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-dimensions-policy-designer/
  Upstream author: Fernando Artigas
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_dimensions_policy_designer',
    "version": '2.1.2',
    "display_name": 'BC Dimensions Policy Designer',
    "description": 'Points to "BC Dimensions Policy Designer" in "CAT Agent Skills" and doesn\'t do it itself: Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios.',
    "author": 'Fernando Artigas',
    "tags": ['business_central', 'finance', 'dimensions', 'configuration'],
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
        "upstream_slug": 'bc-dimensions-policy-designer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/bc-dimensions-policy-designer/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4bbbb08a918af2d5',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class BcDimensionsPolicyDesigner(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BcDimensionsPolicyDesigner'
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
    print(BcDimensionsPolicyDesigner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
