---
name: "rar-cat-agent-skills-kql-grounded-queries"
description: "Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names \u2014 checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/kql_grounded_queries", "rar_sha256": "80953402d9764c860c4865c2476d08cc6f8eb14f6ad58ec7f6638a644664d822", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Shashank Raina", "tags": ["kql", "sentinel", "defender_xdr", "log_analytics", "security", "threat_hunting", "detection_engineering", "grounding"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/kql_grounded_queries`. The original RAPP
agent is preserved byte-for-byte in `kql_grounded_queries_agent.py` and in the RCI capsule.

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

KQL Grounded Queries — Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names — checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#kql-grounded-queries
  Upstream author: Shashank Raina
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `kql_grounded_queries_agent.py` and embedded as the fenced Python below (sha256 80953402d9764c86…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `kql_grounded_queries_agent.py` first:

```bash
python3 kql_grounded_queries_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 kql_grounded_queries_agent.py   # or on stdin
python3 kql_grounded_queries_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/kql_grounded_queries_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/kql_grounded_queries_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/kql_grounded_queries/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
KQL Grounded Queries — Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names — checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#kql-grounded-queries
  Upstream author: Shashank Raina
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/kql_grounded_queries',
    "version": '3.0.0',
    "display_name": 'KQL Grounded Queries',
    "description": "Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names — checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing.",
    "author": 'Shashank Raina',
    "tags": ['kql', 'sentinel', 'defender_xdr', 'log_analytics', 'security', 'threat_hunting', 'detection_engineering', 'grounding'],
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
        "upstream_slug": 'kql-grounded-queries',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#kql-grounded-queries',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8dfcd7f038be8608',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:security', 'word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class KqlGroundedQueries(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'KqlGroundedQueries'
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
    print(KqlGroundedQueries().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
