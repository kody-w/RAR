---
name: "rar-cat-agent-skills-engagement-mobilization-onboarding-pack"
description: "A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_mobilization_onboarding_pack", "rar_sha256": "c1f516c7424eb72d4060621f0c1ef47711475ff927bfb9a27598b98d030ea975", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.8", "author": "Microsoft", "tags": ["professional_services", "onboarding", "mobilization", "ethical_walls", "access", "knowledge_reuse"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/engagement_mobilization_onboarding_pack`. The original RAPP
agent is preserved byte-for-byte in `engagement_mobilization_onboarding_pack_agent.py` and in the RCI capsule.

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

Engagement Mobilization Pack — A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-mobilization-onboarding-pack/
  Upstream author: Microsoft
  Upstream version: 1.0.7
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_mobilization_onboarding_pack_agent.py` and embedded as the fenced Python below (sha256 c1f516c7424eb72d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_mobilization_onboarding_pack_agent.py` first:

```bash
python3 engagement_mobilization_onboarding_pack_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 engagement_mobilization_onboarding_pack_agent.py   # or on stdin
python3 engagement_mobilization_onboarding_pack_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/engagement_mobilization_onboarding_pack_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/engagement_mobilization_onboarding_pack_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/engagement_mobilization_onboarding_pack/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Engagement Mobilization Pack — A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-mobilization-onboarding-pack/
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/engagement_mobilization_onboarding_pack',
    "version": '3.0.8',
    "display_name": 'Engagement Mobilization Pack',
    "description": 'A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan.',
    "author": 'Microsoft',
    "tags": ['professional_services', 'onboarding', 'mobilization', 'ethical_walls', 'access', 'knowledge_reuse'],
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
        "upstream_slug": 'engagement-mobilization-onboarding-pack',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/engagement-mobilization-onboarding-pack/',
        "upstream_version": '1.0.7',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '37a33fa284b66e97',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class EngagementMobilizationOnboardingPack(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EngagementMobilizationOnboardingPack'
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
    print(EngagementMobilizationOnboardingPack().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
