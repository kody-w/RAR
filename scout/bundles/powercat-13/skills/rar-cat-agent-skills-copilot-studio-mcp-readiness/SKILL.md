---
name: "rar-cat-agent-skills-copilot-studio-mcp-readiness"
description: "Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_mcp_readiness", "rar_sha256": "3eb96584777cb9104584d0adb54afeb2ccaaab6a857257352f00eedfdba0eb09", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Elliot Margot", "tags": ["mcp", "tools", "copilot_studio", "integration", "schema", "authentication", "governance"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-mcp-readiness/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_mcp_readiness_agent.py` and embedded as the fenced Python below (sha256 3eb96584777cb910…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_mcp_readiness_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-mcp-readiness/
  Upstream author: Elliot Margot
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_mcp_readiness',
    "version": '3.0.2',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-mcp-readiness/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c3d619477d6e560c',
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
