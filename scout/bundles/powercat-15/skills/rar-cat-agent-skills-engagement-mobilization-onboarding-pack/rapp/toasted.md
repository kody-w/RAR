---
name: "rar-cat-agent-skills-engagement-mobilization-onboarding-pack"
description: "A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_mobilization_onboarding_pack", "rar_sha256": "c1f516c7424eb72d4060621f0c1ef47711475ff927bfb9a27598b98d030ea975", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.8", "author": "Microsoft", "tags": ["professional_services", "onboarding", "mobilization", "ethical_walls", "access", "knowledge_reuse"]}
---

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
