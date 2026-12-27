---
name: "rar-cat-agent-skills-institutional-knowledge"
description: "Preserve a departing senior leader's institutional knowledge \u2014 decisions, rationale, relationships, and tribal knowledge \u2014 by mining their M365 signals into a structured, multi-phase archive a successor can ground on."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/institutional_knowledge", "rar_sha256": "66023058cff87f4546254a66bc069e036704cd3105566b2b22c2a59b8d6cb431", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Srinivas Varukala", "tags": ["knowledge", "handoff", "leadership", "m365", "offboarding", "documentation", "productivity"]}
---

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
