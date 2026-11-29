---
name: "rar-cat-agent-skills-copilot-studio-mcp-readiness"
description: "Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_mcp_readiness", "rar_sha256": "c0b148c3e874caa4f5f2586795659b0e32c7719af53861bb0826d4627697da74", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.1", "author": "Elliot Margot", "tags": ["mcp", "tools", "copilot_studio", "integration", "schema", "authentication", "governance"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_studio_mcp_readiness`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_mcp_readiness_agent.py` and in the RCI capsule.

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

Copilot Studio MCP Readiness — Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#copilot-studio-mcp-readiness
  Upstream author: Elliot Margot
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_mcp_readiness_agent.py` and embedded as the fenced Python below (sha256 c0b148c3e874caa4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_mcp_readiness_agent.py` first:

```bash
python3 copilot_studio_mcp_readiness_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_mcp_readiness_agent.py   # or on stdin
python3 copilot_studio_mcp_readiness_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_mcp_readiness_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_mcp_readiness_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_mcp_readiness/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio MCP Readiness — Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#copilot-studio-mcp-readiness
  Upstream author: Elliot Margot
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_mcp_readiness',
    "version": '3.0.1',
    "display_name": 'Copilot Studio MCP Readiness',
    "description": 'Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side.',
    "author": 'Elliot Margot',
    "tags": ['mcp', 'tools', 'copilot_studio', 'integration', 'schema', 'authentication', 'governance'],
    "category": 'integrations',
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
        "upstream_slug": 'copilot-studio-mcp-readiness',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#copilot-studio-mcp-readiness',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2d55967bc24eab23',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.444, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance', 'word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CopilotStudioMcpReadiness(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioMcpReadiness'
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
    print(CopilotStudioMcpReadiness().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
