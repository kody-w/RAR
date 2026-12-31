---
name: "rar-cat-agent-skills-copilot-studio-mcp-readiness"
description: "Points to \"Copilot Studio MCP Readiness\" in \"CAT Agent Skills\" and doesn't do it itself: Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_mcp_readiness", "rar_sha256": "20de03bb56eb9c5552260d1e3380aee8045f5267620288e893d0a776a430d701", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.3", "author": "Elliot Margot", "tags": ["mcp", "tools", "copilot_studio", "integration", "schema", "authentication", "governance"]}
---

Copilot Studio MCP Readiness — Points to "Copilot Studio MCP Readiness" in "CAT Agent Skills" and doesn't do it itself: Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_mcp_readiness_agent.py` and embedded as the fenced Python below (sha256 20de03bb56eb9c55…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_mcp_readiness_agent.py` first:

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
Copilot Studio MCP Readiness — Points to "Copilot Studio MCP Readiness" in "CAT Agent Skills" and doesn't do it itself: Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.3',
    "display_name": 'Copilot Studio MCP Readiness',
    "description": 'Points to "Copilot Studio MCP Readiness" in "CAT Agent Skills" and doesn\'t do it itself: Check an MCP server against the constraints Microsoft documents for Copilot Studio before you wire it up: transport, tool schema shapes that silently drop a tool, supported authentication, orchestration fit, and connector data policy. Returns a per-check verdict with the fix on the server side.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
