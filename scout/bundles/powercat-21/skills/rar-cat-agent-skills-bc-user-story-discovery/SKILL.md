---
name: "rar-cat-agent-skills-bc-user-story-discovery"
description: "Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_user_story_discovery", "rar_sha256": "80efd9c837e4487ccce40a3a5e663640bb0c3c4d5d9a2dbe090290cc11bda63e", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "3.0.0", "author": "Fernando Artigas Alfonso", "tags": ["business_central", "requirements", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/bc_user_story_discovery`. The original RAPP
agent is preserved byte-for-byte in `bc_user_story_discovery_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#bc-user-story-discovery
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_user_story_discovery_agent.py` and embedded as the fenced Python below (sha256 80efd9c837e4487c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_user_story_discovery_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#bc-user-story-discovery
  Upstream author: Fernando Artigas Alfonso
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_user_story_discovery',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#bc-user-story-discovery',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '5a62308bc02bf93b',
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
