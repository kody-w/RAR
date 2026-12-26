---
name: "rar-cat-agent-skills-browser-uat-analyst"
description: "Run evidence-driven UAT on any browser-based app \u2014 Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app \u2014 with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/browser_uat_analyst", "rar_sha256": "96f6f700499b0a034a5fbc6082eaa896881be010b0dc0c5b4446181ce7b21984", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Al Macey", "tags": ["testing", "uat", "playwright", "quality", "copilot_studio", "power_platform", "automation"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/browser_uat_analyst`. The original RAPP
agent is preserved byte-for-byte in `browser_uat_analyst_agent.py` and in the RCI capsule.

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

Browser UAT Analyst — Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/browser-uat-analyst/
  Upstream author: Al Macey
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `browser_uat_analyst_agent.py` and embedded as the fenced Python below (sha256 96f6f700499b0a03…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `browser_uat_analyst_agent.py` first:

```bash
python3 browser_uat_analyst_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 browser_uat_analyst_agent.py   # or on stdin
python3 browser_uat_analyst_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/browser_uat_analyst_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/browser_uat_analyst_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/browser_uat_analyst/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Browser UAT Analyst — Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/browser-uat-analyst/
  Upstream author: Al Macey
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/browser_uat_analyst',
    "version": '3.0.3',
    "display_name": 'Browser UAT Analyst',
    "description": 'Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.',
    "author": 'Al Macey',
    "tags": ['testing', 'uat', 'playwright', 'quality', 'copilot_studio', 'power_platform', 'automation'],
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
        "upstream_slug": 'browser-uat-analyst',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/browser-uat-analyst/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'b1c05be5463ed326',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.571, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:quality', 'tag:testing'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class BrowserUatAnalyst(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BrowserUatAnalyst'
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
    print(BrowserUatAnalyst().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
