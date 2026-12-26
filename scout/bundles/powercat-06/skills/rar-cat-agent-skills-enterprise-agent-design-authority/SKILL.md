---
name: "rar-cat-agent-skills-enterprise-agent-design-authority"
description: "An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/enterprise_agent_design_authority", "rar_sha256": "981d0a7ef8a5b5887919c6d7e8d17c0f5135ad87b3e5a0fe6e0b731b07ab74c8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Faride Ilanda", "tags": ["assessment", "review", "architecture", "enterprise", "design_review", "copilot_studio"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/enterprise_agent_design_authority`. The original RAPP
agent is preserved byte-for-byte in `enterprise_agent_design_authority_agent.py` and in the RCI capsule.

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

Enterprise Agent Design Authority (EADA) — An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/
  Upstream author: Faride Ilanda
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
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `enterprise_agent_design_authority_agent.py` and embedded as the fenced Python below (sha256 981d0a7ef8a5b588…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `enterprise_agent_design_authority_agent.py` first:

```bash
python3 enterprise_agent_design_authority_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 enterprise_agent_design_authority_agent.py   # or on stdin
python3 enterprise_agent_design_authority_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/enterprise_agent_design_authority_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/enterprise_agent_design_authority_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/enterprise_agent_design_authority/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Enterprise Agent Design Authority (EADA) — An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/
  Upstream author: Faride Ilanda
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/enterprise_agent_design_authority',
    "version": '3.0.3',
    "display_name": 'Enterprise Agent Design Authority (EADA)',
    "description": 'An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.',
    "author": 'Faride Ilanda',
    "tags": ['assessment', 'review', 'architecture', 'enterprise', 'design_review', 'copilot_studio'],
    "category": 'analysis',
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
        "upstream_slug": 'enterprise-agent-design-authority',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2bf6cf323cd65ad1',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.375, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:review', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EnterpriseAgentDesignAuthority(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EnterpriseAgentDesignAuthority'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(EnterpriseAgentDesignAuthority().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
