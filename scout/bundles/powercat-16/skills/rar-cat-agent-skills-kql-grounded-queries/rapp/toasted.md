---
name: "rar-cat-agent-skills-kql-grounded-queries"
description: "Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names \u2014 checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/kql_grounded_queries", "rar_sha256": "7daf485d3c33b538d95d4729ff6740ef000e421ca7157dc83ab530de115ab03a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Shashank Raina", "tags": ["kql", "sentinel", "defender_xdr", "log_analytics", "security", "threat_hunting", "detection_engineering", "grounding"]}
---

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
