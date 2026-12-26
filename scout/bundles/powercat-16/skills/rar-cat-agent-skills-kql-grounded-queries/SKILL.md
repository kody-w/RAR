---
name: "rar-cat-agent-skills-kql-grounded-queries"
description: "Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names \u2014 checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/kql_grounded_queries", "rar_sha256": "7daf485d3c33b538d95d4729ff6740ef000e421ca7157dc83ab530de115ab03a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Shashank Raina", "tags": ["kql", "sentinel", "defender_xdr", "log_analytics", "security", "threat_hunting", "detection_engineering", "grounding"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/kql-grounded-queries/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `kql_grounded_queries_agent.py` and embedded as the fenced Python below (sha256 7daf485d3c33b538…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `kql_grounded_queries_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/kql-grounded-queries/
  Upstream author: Shashank Raina
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/kql_grounded_queries',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/kql-grounded-queries/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a91a0fc68b17d955',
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
