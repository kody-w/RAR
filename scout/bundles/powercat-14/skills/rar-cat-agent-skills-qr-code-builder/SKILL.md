---
name: "rar-cat-agent-skills-qr-code-builder"
description: "Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/qr_code_builder", "rar_sha256": "70f4a27d7f9b5af194a0f49f4c7bc11e90c12b8ad6fa85051c63ccb67f6ab02a", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Bobby Chang", "tags": ["qr_code", "design", "productivity", "assets"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/qr_code_builder`. The original RAPP
agent is preserved byte-for-byte in `qr_code_builder_agent.py` and in the RCI capsule.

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

QR Code Builder — Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#qr-code-builder
  Upstream author: Bobby Chang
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `qr_code_builder_agent.py` and embedded as the fenced Python below (sha256 70f4a27d7f9b5af1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `qr_code_builder_agent.py` first:

```bash
python3 qr_code_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 qr_code_builder_agent.py   # or on stdin
python3 qr_code_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/qr_code_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/qr_code_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/qr_code_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
QR Code Builder — Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#qr-code-builder
  Upstream author: Bobby Chang
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/qr_code_builder',
    "version": '3.0.0',
    "display_name": 'QR Code Builder',
    "description": 'Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.',
    "author": 'Bobby Chang',
    "tags": ['qr_code', 'design', 'productivity', 'assets'],
    "category": 'creative',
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
        "upstream_slug": 'qr-code-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#qr-code-builder',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '85e03cd4040b49df',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class QrCodeBuilder(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'QrCodeBuilder'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(QrCodeBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
