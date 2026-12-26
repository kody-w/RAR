---
name: "rar-cat-agent-skills-wild-fonts-showcase"
description: "Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wild_fonts_showcase", "rar_sha256": "53d7f725ee5d0b8c3623afea22c5512386db63313bcd67e978981edb58029e86", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "3.0.0", "author": "Adi Leibowitz", "tags": ["pdf", "typography", "design", "fonts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/wild_fonts_showcase`. The original RAPP
agent is preserved byte-for-byte in `wild_fonts_showcase_agent.py` and in the RCI capsule.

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

Wild Fonts Showcase — Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#wild-fonts-showcase
  Upstream author: Adi Leibowitz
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wild_fonts_showcase_agent.py` and embedded as the fenced Python below (sha256 53d7f725ee5d0b8c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wild_fonts_showcase_agent.py` first:

```bash
python3 wild_fonts_showcase_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wild_fonts_showcase_agent.py   # or on stdin
python3 wild_fonts_showcase_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/wild_fonts_showcase_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wild_fonts_showcase_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/wild_fonts_showcase/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Wild Fonts Showcase — Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#wild-fonts-showcase
  Upstream author: Adi Leibowitz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/wild_fonts_showcase',
    "version": '3.0.0',
    "display_name": 'Wild Fonts Showcase',
    "description": 'Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.',
    "author": 'Adi Leibowitz',
    "tags": ['pdf', 'typography', 'design', 'fonts'],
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
        "upstream_slug": 'wild-fonts-showcase',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#wild-fonts-showcase',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '85cb0a63afa42a5e',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.667, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class WildFontsShowcase(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WildFontsShowcase'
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
    print(WildFontsShowcase().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
