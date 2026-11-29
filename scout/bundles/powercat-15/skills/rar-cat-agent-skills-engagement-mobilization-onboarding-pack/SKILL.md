---
name: "rar-cat-agent-skills-engagement-mobilization-onboarding-pack"
description: "A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_mobilization_onboarding_pack", "rar_sha256": "4d8a8cdcaff441599fb55e217aa4af62b6c1e7589cbd17268db106cc05d78230", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.7", "author": "Microsoft", "tags": ["professional_services", "onboarding", "mobilization", "ethical_walls", "access", "knowledge_reuse"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#engagement-mobilization-onboarding-pack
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_mobilization_onboarding_pack_agent.py` and embedded as the fenced Python below (sha256 4d8a8cdcaff44159…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_mobilization_onboarding_pack_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#engagement-mobilization-onboarding-pack
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/engagement_mobilization_onboarding_pack',
    "version": '3.0.7',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#engagement-mobilization-onboarding-pack',
        "upstream_version": '1.0.7',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '688ca65ee7a1df4b',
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
