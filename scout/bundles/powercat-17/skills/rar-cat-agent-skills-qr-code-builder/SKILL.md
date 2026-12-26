---
name: "rar-cat-agent-skills-qr-code-builder"
description: "Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/qr_code_builder", "rar_sha256": "4ec83cb370d4145721b369b4404e4f1db4bd5134a66a665c1d9cec7474c6f193", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Bobby Chang", "tags": ["qr_code", "design", "productivity", "assets"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `qr_code_builder_agent.py` and embedded as the fenced Python below (sha256 4ec83cb370d41457…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `qr_code_builder_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/
  Upstream author: Bobby Chang
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/qr_code_builder',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'dbc4a267eacc3c9e',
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
