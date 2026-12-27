---
name: "rar-cat-agent-skills-bc-user-story-discovery"
description: "Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_user_story_discovery", "rar_sha256": "9f31cfdde9b97e22b27f0d596941ee05ea30230d5ba9ef86913fc595264e675a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Fernando Artigas Alfonso", "tags": ["business_central", "requirements", "productivity"]}
---

Business Central User Story Discovery — Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/
  Upstream author: Fernando Artigas Alfonso
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_user_story_discovery_agent.py` and embedded as the fenced Python below (sha256 9f31cfdde9b97e22…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_user_story_discovery_agent.py` first:

```bash
python3 bc_user_story_discovery_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bc_user_story_discovery_agent.py   # or on stdin
python3 bc_user_story_discovery_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/bc_user_story_discovery_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bc_user_story_discovery_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/bc_user_story_discovery/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Business Central User Story Discovery — Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/
  Upstream author: Fernando Artigas Alfonso
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_user_story_discovery',
    "version": '3.0.1',
    "display_name": 'Business Central User Story Discovery',
    "description": 'Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.',
    "author": 'Fernando Artigas Alfonso',
    "tags": ['business_central', 'requirements', 'productivity'],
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
        "upstream_slug": 'bc-user-story-discovery',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fdcb66d3e16521eb',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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


class BcUserStoryDiscovery(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BcUserStoryDiscovery'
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
    print(BcUserStoryDiscovery().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
