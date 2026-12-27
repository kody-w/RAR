---
name: "rar-cat-agent-skills-copilot-studio-mcp-readiness"
description: "Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_mcp_readiness", "rar_sha256": "3eb96584777cb9104584d0adb54afeb2ccaaab6a857257352f00eedfdba0eb09", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Elliot Margot", "tags": ["mcp", "tools", "copilot_studio", "integration", "schema", "authentication", "governance"]}
---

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
