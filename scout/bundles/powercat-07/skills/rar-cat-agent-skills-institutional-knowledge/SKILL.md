---
name: "rar-cat-agent-skills-institutional-knowledge"
description: "Preserve a departing senior leader's institutional knowledge \u2014 decisions, rationale, relationships, and tribal knowledge \u2014 by mining their M365 signals into a structured, multi-phase archive a successor can ground on."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/institutional_knowledge", "rar_sha256": "66023058cff87f4546254a66bc069e036704cd3105566b2b22c2a59b8d6cb431", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Srinivas Varukala", "tags": ["knowledge", "handoff", "leadership", "m365", "offboarding", "documentation", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/institutional_knowledge`. The original RAPP
agent is preserved byte-for-byte in `institutional_knowledge_agent.py` and in the RCI capsule.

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

Institutional Knowledge Archivist — Preserve a departing senior leader's institutional knowledge — decisions, rationale, relationships, and tribal knowledge — by mining their M365 signals into a structured, multi-phase archive a successor can ground on.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/institutional-knowledge/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `institutional_knowledge_agent.py` and embedded as the fenced Python below (sha256 66023058cff87f45…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `institutional_knowledge_agent.py` first:

```bash
python3 institutional_knowledge_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 institutional_knowledge_agent.py   # or on stdin
python3 institutional_knowledge_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/institutional_knowledge_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/institutional_knowledge_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/institutional_knowledge/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Institutional Knowledge Archivist — Preserve a departing senior leader's institutional knowledge — decisions, rationale, relationships, and tribal knowledge — by mining their M365 signals into a structured, multi-phase archive a successor can ground on.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/institutional-knowledge/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/institutional_knowledge',
    "version": '3.0.4',
    "display_name": 'Institutional Knowledge Archivist',
    "description": "Preserve a departing senior leader's institutional knowledge — decisions, rationale, relationships, and tribal knowledge — by mining their M365 signals into a structured, multi-phase archive a successor can ground on.",
    "author": 'Srinivas Varukala',
    "tags": ['knowledge', 'handoff', 'leadership', 'm365', 'offboarding', 'documentation', 'productivity'],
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
        "upstream_slug": 'institutional-knowledge',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/institutional-knowledge/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8eac6e50bb56a56c',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Scout'],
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


class InstitutionalKnowledge(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'InstitutionalKnowledge'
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
    print(InstitutionalKnowledge().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
