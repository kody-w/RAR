---
name: "rar-cat-agent-skills-engagement-staffing-bench-match"
description: "A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_staffing_bench_match", "rar_sha256": "251427ef9ff8794c1af47c781db7447464afae6f257c2e2b34acca31d5133587", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.15", "author": "Microsoft", "tags": ["professional_services", "staffing", "resource_management", "bench", "independence", "conflicts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/engagement_staffing_bench_match`. The original RAPP
agent is preserved byte-for-byte in `engagement_staffing_bench_match_agent.py` and in the RCI capsule.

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

Staffing & Bench Match — A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-staffing-bench-match/
  Upstream author: Microsoft
  Upstream version: 1.1.14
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_staffing_bench_match_agent.py` and embedded as the fenced Python below (sha256 251427ef9ff8794c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_staffing_bench_match_agent.py` first:

```bash
python3 engagement_staffing_bench_match_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 engagement_staffing_bench_match_agent.py   # or on stdin
python3 engagement_staffing_bench_match_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/engagement_staffing_bench_match_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/engagement_staffing_bench_match_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/engagement_staffing_bench_match/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Staffing & Bench Match — A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-staffing-bench-match/
  Upstream author: Microsoft
  Upstream version: 1.1.14
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/engagement_staffing_bench_match',
    "version": '3.1.15',
    "display_name": 'Staffing & Bench Match',
    "description": 'A ranked, partner-ready staffing slate for a signed engagement: extract the roles from the SOW, score bench fit against availability and rates, refuse conflicted or unavailable candidates with the rule cited and draft the recommendation.',
    "author": 'Microsoft',
    "tags": ['professional_services', 'staffing', 'resource_management', 'bench', 'independence', 'conflicts'],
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
        "upstream_slug": 'engagement-staffing-bench-match',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/engagement-staffing-bench-match/',
        "upstream_version": '1.1.14',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'bc2ee613ad2b195a',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EngagementStaffingBenchMatch(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EngagementStaffingBenchMatch'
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
    print(EngagementStaffingBenchMatch().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+V6aZPiyJblX2GizaaqWpkphPZ81mYjCQESILQiQWVZlvYF7Qtaquu/jwvIyKp+9fq9NptvQ4RFIMn9+l3PuY7z25vdtVFRv31+O8ZuXTRF0L59ePP8xq3jso2LHDxhFrWd33zvw6K06zb364+1b3vjomntIIjzcNGkdusvgqJe2IsmDnPfW/h5aId+5uft54U/tLXttos28hd1kfrNIqiL7HGpncwPi8Ytan/h+LkbLYK4XdihHecN+H+349R24jRux4Wde0CN1m8+LGo/6Bp/4RZ5kMZuC1YDK3f5a3gKnoDBsTcPXvRxGz0X7uYH8Tx6FuXVdvDSyHeLDCgKxgNzPwHr/cHOSqDm2+eff/nwFoP3b59/e3NTuwG33vh3y7SX/eys+dFu3QhMTu08BKPKEbg1B9elXwPHZOCW5weL19WPjZ8GHxb//u+33q7D5qfPX/LF6/Xlbf5Ru/yhXFvYzayya5cvR3xaMGlvjw3Qu+3qvJld3tZAi0/Pmd8lFeXiP+ZnPz4X+RT67Y9f3gqgwsPSL28/zX778lZ38/tPs5Tyx58+pUXv1z/+9F1O0zmJD8IHhAGtP319Xb/EgoHfh8bB4qsm89xrLeDauPSB8D/YN7+eqr/EvVzy9Tn4x6L8sPhrybM9/wH0fSanA+T+tVjgAzDz7VNSxPmPrzXq4u7ndu76P/70j8S6ke/e0rhp/yW5Pz8FR6AQgLdeLvnpwyN8vyygl23vMv/xsiVImP+JJWD4t+XeHfWPZD8i+19Ep3EOyuJbLP9S3F9NgP5j8fM/tO2/m/BhEXx5W/tpfAd5B4rz8+K3R4r8/IP3/eYPv/wORP9TMVrR1e5DwtfMzuPAb9qvX3/+oXnc/uGXn3/oSpDFvp197er0r2T+lV8f6/zJg69RP/55LljfyG950eeL9xpa/FaU/6v+/dPibKex9/1+83nxx0qcX9BiNuLbok8X/KEaG6DrH/z409vvAHkACNad+3gM8OPf/m3xjtELzS26FoBa3saZPyuvR3GzAL9PSAN+beIZCp/jQP7PEZ41LoLFr//HtduPAMTy9mNzi9O0gb/D9ddvqP71AcjA0QDXfv200IHcoo7DOLfThcrI8pf8IWFes6z9xq/vAKecsfU/gnL+OL9ZxPni138i+etDyKdy/PUBy/ET9lROmCGvAZj9aTbOjPz8ZQrAdkAovtsB+WnhAmWCOH2yQlOkdwCZsyMeZi28GIBKW9Qv9ujyz7OwX3/91bGb6Ev+xGh08eS6BgYD3tVZfPwIrAL8Ekbtl9x3o2Lxw2+//7D4z8V/N+shfF5DBlzxCgXQUNRO0gKUVje7AUQJxBXgxiMUv/3+8i0QA5h1AQIXB7H/nAxSE9DuN0drO+bjCicAUQYzXwJeKup2pt+4/bQQgsW7vmDR+dFMDVEBeNTzS0BvwOcjkGoDc949mRftogH51wTjh8XMqfOqvzr1g3/9DNS43f66OHIyIKIiBX9mNR+DwOQij4H739PgeR8IqX9oFuw3EZ8W0pyMc+dgl1Ftv9YI7Gdc5pbhNR0Itxe533/JZ8Z9ZMyTkR/uAYOAZ9xXSD/OMV/MvA0C23xb+zHGnulSf9Bm/SVvXllv10+iB6qMi7ADzQHggr+9UqqJii71Hv4Dms6SXlHwXlF55OA3tl/878WD8BcPxl986VZLBFv8f9Ujze5gtluV3zI6v17wkq5enmEC67VzOJ9d5azTbPGjJL+3MN9g6htaf8nTGORcPf7tOfIR3NeYJwJ2NVBJZdSHfGA4CNMs95H4cyLX9Vwy9pf8Gy18AF5+YCCIPUAJEJg5eb8tOD/9pmkEoGC+/t4iPKytHy4Ayb0oOwd4cBH4vufY7g1oNUf2W9xBFfhzIfdR7EZ/sgqEtwXJBuQvgBIxKEdAHQ/XSQUwE6TEI8Lvw+O5pQNaeJ0LtI382v+0MEH9zTnYgMiDvmweA7zww0PUIvOBj4GK7x5uIrt8KlPUt28K2jMbxH7/R/+/Hn2vl/dcAzJtEGTgyX6Gb88fnnF91/IVKSA0mxPwMenPwX5Zuvgje/3tS/7Q8J0xAHA80/C7axagYLPmkXgz7jUAuzL/lT4gDx4c/+lJ088+4F2XzwuO0RfMEyQffLb4MfvGlA9SNf4ck8+LqG3L5jMMvw/7FIIi6JxPcQH/HTn+HUd+/FbVHx8F+fHBZPCfFnr65PN3xv7T01dqfl4gn8APNj87xK4/J9/r9RkU6zsK/fiH96/YPWIzw03+gFeQOXOaNpHvPVoZ1f8eXKBKATScwTodAUO/M9e3IYC+wtoP58FPJmtmAuwB5z5kA/d/yd8T4FUcgBnycAaapvhD0T4oHITzGa13hgGP8has7c39XujPe6x0Nrfx3z7nXZp+eMvtzP/ne6uZRECGAufNGzJQK6B7amP/cQVsAg9ie37/5+3r6fHGTp+ZDEIHYKx+4MGrMl5Y+mFunXOAJfMGaGbKJ6uAbZvdpe2sdDuWs5bP/dbcob23b3+/6qN0wRpe8XmuYMALoNX+sHjvmj8svu1jHlvOvANbxJ/njn22EwwF/97Hvu/IHf/tl79Q49XA/wMl4hk9Zrx5mvs9h+xn0Eq7BQhoqAegUuE+epSZLJrxwd9/bzZYsParDhCxN6v83QffVSue+vz+MKV97n9/e/sGLq/gvTpSMBxU8cdmpmIY+bQEC4LrZyKCZ//jXvU1H4AhaJaAgBWOYCvSD+ggoEgacxE7wEiXpBDPITGMxAjMDmyfCFY46a78lYNituvaKOLhCIriFAnkPdP568yB8azTysPAA3rlIYHvEg5FLZfeknTQpYcQLr1EV47trRzf/T71Bur1ZejTsNmL723z7JCXvb+9OQQGRu6wRmCeLw6GzjaMHpxR3EH5khoiYkncwtsGaty08tZ5h5s0miCW77ndqLaWlvGDsmKKKSz4Zn1i9qIdn1ks1vEwHz2XZgaGUQxQ3Gcl3ZzT9OZyYUl4cCCjyPqAKQF8ry2YqacbBgcst0kq3DDOywppq31qEEa/gUu1iQ6peplu9nnvSO7VKVfQJrjuRSxX9meYbri7abqVHJ1JJSSh9YHSndSL0lLd4sfIljW0Sy91Ece3/pZdxs0hvnJl0tkOrp4x6hLfuowvY9JU4zTicMvZugq9do1aQM09NzSD2e18divEmTHx6s25T0Rw9zYgw1ku8NgyN6dGzykySAxZu6RLAzJ7And39cTaEzpN+OTJpdlkN1NoMAOxb6aykcjN5ZoVKVy0wg3L1HSi4YEaLlxdi5hHCtIBNYdD6UdTdd3i95toa5quilkJDzpI8lg3+YqMqiEvghiu13FEG1if6Mz+0k9HxzcRG+R8dDb3rVfdXTP2rhMTatBBRk5TQ2+nKi9xaOvmcbSGgmYTtOe9aUEHkk0V0zBtZOnX6aVKVPsw2WMvU9TpOKBYrOgBTmzHZZVUuqHWaDbcISX37UFoMVs2t37lhIVam0YkNaWNcj4c0wduw5vCxaXXlI7Aiqln+w5BsZsSOglByTBVlPFUSQXDNDRbWpHD6owabZkreqDjTu0sMakE/6ZaDIdmphlZir6n01M88vvzUb1eO0nfHms1FRvE25ceXK7gAxxve+Qu2cerUC3lKWWpUK4mFp8GyCIuSu3trm0H4xAVcsKB7UD5QDw8xFmf32PLiR2Yxm0Y5HF8ZXIlE27BvnQrd8tZSW7Hx4PZxxxmLY8Fy1UjrWOS7IvTieXWxrhPJ4xhYzXWHIeSgonGqay/2VfjItBRrGzDdBjPYYQfLCNOp1odFKLnbydJaW+ikrMbSkVSQqtV47K7HnenK9Tx4nXJNZcB7K6K0JfQjShNmiSm2+GmdfebLfZnLd8SYy+xmKwDnMF9WJYI10Ut7Iai6JKCUFTwL86Vq4btyAqhcwsTM6bW+qhP2q2lBDxNnfB+sdeSIG0OLrkhllx/kfoLM+5vxTpQ19aBJepz4WyE3NqYhIZI/DXhrT3jSUKtsARjpX3iEkwZ6tcz07GepKJeHaguMwWlvyJGG7f20k6oJWeiGJuwtCGSa1ED7toTWFyx5u0A6VV6uWqtcVRXrQl1rNl3k0DfCltitIC83pqOGmsGYvsd0bKrU6ownT6YBi97wb44DbQQh4yaJtiJylYS4xx2pBAKbNRse7oCv8gkLrMMdC6IptysrEMcr3Lr8Hja8OfdnaFaTpT7Sh2aSqt5onHwxnNOXX/hpEHtYH5yOgunw2Kv5oyZrAZ3jRTToJLrOz94k492glJmEq5FB29XpoNeO3uWaqn1nTkg+z5T1zl82JhX7urnKGaU44Tn4kZK1hfiWObSuTEuGEnf/dVWTmWzYNPQL04Ka4q4AVl3rrKCuHeEIZnknb4bnNGEfXrLYwyxY+4wzNWWSxiRmsOZv82PSnj3xH4kkiFTp+0u3giaanYGPiiyVCFx46/7a25Dw5G4SuzxRmzQS5gb8WU6GVpVC3Yspsurt8xYaxevzugJsU9u1kP2etW5FIPs5eWtXPPXAuVFwVc5fLXjeE2Y0sTVwva4s6VlZrRY0rJjs4mMvZNeYjGIvRtTr7NxqSaqOpjqvofKY45d5bDIyJyqpL5Foyvt94UahImBjXkpXwPE8uKDJfFk6pzX8rJHb7SZ3Go/3cHnkA1WLrORxhW87uDqHPP3g4m7a2bju+vN1eIuh+NerNVD6OmN1jfhQLNhHsf7rUBxdjSSgwvduGjdXc7GilToVXn1kgSlRt5GtufMq7QjB3U3o7N2Rikim+JsltuG6QENrzwKJRpPU7DTRqtoEbfy9qJTKRF63pokbrE4crp/F0ojDyMUi+RWSYVIhWn5nPBme9PkzU6xW0NMfHu70+pNHd38ZltGjT70ia2wKqiaEr3ik5Sd1imbAgDkGQQ9lfnBiN1BMcNjzLCt5+b8ubDGQ525S6h0B9iUy1TTYR29s8YKjdolvx2wU73ZpzFZ0ArNl8tjIvdtl2XHMuPwzkhHvWRUvQsCO9/LG2F5grwa45F1t3eK4cD5zX21GiVywtiNp1DJHbdFR6+anVnc7OhGG1Bt6Th8gKR8JEwaFh2U6cZSqy7MGg+LcOk6q6MqLyPR3W8Mlqovy1avRN5MfTEYx/NK3awM2bsMfjVKG01eHm/hUkPsNQZQeEuIpabv1amP9bTTyLR0+IBt7Vr245tmHvcna6DQnBgni1PqnX/ebU+RpFvbNXGMrNy4XFd2J+Kp77NO1TAatPblu6kR7XWY+s7SInuJkBzoM/ZoDa1N/cAeC5OV9+1J6bZJuyTi1WY82QZmK/gK67en9bC90PFdds4NxqtKBo8Tq8ebMxrv2KzIlkkaBaFZc7iK7ZDgujLs+8RvZYFPT1f5vsOTM1yQZy2eFGNVGZO4OY9K1SlMebKrywotoHQ3FNoSVMAZLif/IBE8I1Vt4l66NVMes6zcdKOIVTrLN3xyz3W6NDo1UtsuEE5S2gQ7px8GZl1Iu65qLGs3HiJd4446wd/OmbC8uqmpqtvDsqn86sirndKuE5g6OYjqc1sWPlru1k8hPjPDTFviUDhellTMW9Mx4XaKC0lKzt1Tk4NJ1VWvrGRebt1JBdvByRVmTBSFEWFsZbcdRvrcq7l5zNZna38U8xOhYv7liJB2KAycdhzj+0aQArtF6OEa8xLCIOeALjWKPZvsnlbZcGrViJMOw6gXo2eprFb42C4r99TW59h62pKxVNBNqQSKyGvd+giJg8rDDJcKm32RlRd1g9jSeMp4KW0V8WbVSlLEqGCQ0pRSKlcyULGO1KJiKi0zrxuJwSLsiFA62HVOZNTisZdCWDkIJZdNl+m4ucT7kkHqvKzPVJtjtxyD5XSyhOGsdKNCbS0hOIL9CNuFycEut9392NtUFeJCVOJWVLb23XNqTRqkI8kjl5U7tmlahOflVjWMW+Rb6VUvNtJaKcm1sjQtw6pK0oBHTV0jpYmhyGGwmzWKC7bfqWgsRCKjITXjE/b2mPMtD/c7KtMwJNDbdOX1PLGxRh65wbhdtp0i7dxyyWnddK2vLhxy6O2sd7CuIkE9LMmVEyATGL812fJukQ3q6nHHaVx0VWWyS2RH7P2j13DkZY2c4e60vUbyMhB6vlStPEFGIcLwxLqdg8PqFrZ5LVjkWoLWEGbiJ3YX8F7SJ2p/7W4iOQmb7uxvELY471uBOtnRmYqtcSCXrYdVXlhNZMV4PqViozBhG/qQrLYO0fbudpXvA2Uvh+QmG7SDWIRaHMmyZlonsxewQYt2isAqYp+wnMfEU3I0QPtmcfr6frSMpaHJiFSFtei6qeu3CK6pTLs+8EMSIhRjKrpmrfXzQaUIWxRLsjsb2wMpwsbWhVejeOVvh11s45kxZsubywSZNlygIeNo+XSu95FIRL5WN2CHZEMuEirbrnaO7eYgn/RjuO9jeBg7l3TOCXxjc2ppppm55gpHwPfk/coK1XG/r5bOxuzy65Ik9yOJiPf7ifHvHFaUNq0h7TngTnenZJdpbAabS2pphtxTqZ2kBGhBAzYh9GVtmumRnMojJ3WdskWMDBY4WKILgDeYHfOXuttzt153sdbt9dN5q5Y9XuGKYHlneolIFFGvErSBnTuyhfBDA3CVWB2OVTYYG+NsjDs1Y86rbkTtzVVwAuaum7ThnhzaarF8Va97Z1sFbVdBZ4u0mM5vtzTqd2wWo6R6T/K73OZVNDWy1OFIvpIxVWSuq1WpE/fWMKu0HukY6X21B21qDiLVW+fiEG2hXXLN4Xy5xff37CRMXIdE5s1ZlVvn1hvXSbbvYqNwbgB75yVryV3Vd8LZOE0TkXKycr9zSxs+TePtJuuyT+vJTqLdQaI5JHRKdblLRieCRfFiy0PG16fzpLSVRMkyZ4BdeVOnZ04dZViLXXOtJb1+l5dwVh28pl8Jwk4gRMs2XBfh7sPldpiYna5K9snfQEkARTvhyl5XZn/aTRpdULspjwSwjrATj2S44lwjgSY+SJBMFlgUH72Ojc9CopUnsit2pyGyNrWo7LggRXwKu45rqbplh3Y9ViMHL7HJ9Zsi6AMPR11DOPYpHAfFVDf7qnAvxMlDR4aFyD1R8utAlpZuO53bcROV3iR3DTk0qgpDHGQP9SGqV1RlFoGlFqdrGZSERQxwvTtoR57sD9bW5Ueet1ag3UF7J6pPkw9dNJvLa8fyC7Cl2WzHWg8nG6HJA0XJiV9vzxrZU6Et4U6skoGJmRYh2pc9cxpVyI+c46DBm0ErFCy61JfYU01I3UyMt9uFgc5cl0UCxuYJ3+g0tMFKR6hxvxbRSRtbAexu87FwGXfrMVmeXExdMHm64TzxgrX4wGD+WHv7e8RsjubBv2c7qsn0KwVzx50SVIewUdzBveGlZRPywQgVus+qbRBPbF+A7cOKKBqZlKJ9tTfwYAfJvNWbKW8ONJWeLgQuOPdDo7oo7/hTyieg/Rcua/zOZiaNWTUDEIKntoXOHyj5lFBHZLlzxNpvcewqDbeTcCTrbi2vPQ4ipBPlVKf7ekj2yYRxJXbXoQJbrg6mvxpg/7JOmYZIMHQVWA4NkA9xqo6SKARySbZVL3Y0pJdLT282e3pdZxMSWeFGcflLnqJ60Z6pQSjW4zHo2dyLi00i+OsBF1Je0u/WOb80I4wqIxozPk/nBLwNG9jfD/RhHde7VdvtJJi0dtZRnOoBs7FAbuuzvGfWzs4Prz19Gg7pGe0U0UXhg+XIzrTb32+kTu/u03FJZ/0eouh7IHITLYq1uAZYWgyst2UqWimQ0DvD6biSiOLE26fMxla0Yq0x04NW2F73N6Nm60KwLgRtxewuHo7suvFKazjXbI3ILONyh4CW1jdPtIluCyVsStpOHW+Y9vtgwn2MWR5FibypEFJzvGWbpL0Ttn3HxP7mKGOCAcUYtXLVqCzw5R0THATuTVRCDnqJh7zr7i3aH1zbB81tpQf+1TncT+7OldPGjprbvd6WMq6jjRkgKtkI147Rp2RrBnFoiEKgiY3Xt/Rym6wu/hCdrH0C73kmvcLKncQGf2BbEz8HW62Q0baAyPpAHVeyrIgaTCynQroZ4uW6PDsQZDdXK51OZzo9XJP6VCJwyRIlqXBI5e/OGBnvIaa3e6SKmgFD1+5w2iXKhq6PBgWJ/m6PyR23OrAmimfiJT1HVcIWq5NRwlt6RHVrknjv4NjD5Q5V7rXY2+ZA9Aroymr/ZnJoV6WbMUKWtmluLuecagilQCO0b/eizko4fOyhllalKemcmOib6mj4u6VYsisTcjvqXqHa1oGtZbNrd5ujhcm0mCGBo/DXI35RlnFwZvAbK5/YWruoV77Vqsa37lQF8dr9SLMHz1LCgGnKDXXaRkcplQhPk/B9MRWiqywDm14SKHcj29R2x243nHXaV907ZNx353gH7S4tZl2W1XYY9opxxWOMN7Viey9jYiO1QwrZ2Yqc9kWDwXv2JvmwOm46M+1slBtJEeyzqSQewT4rDo/XdFgezFReOxnUCaJtGW444OqRC1uwGxDWbOMee97bx/iysVkLgyiUYfeEZEXQ/nABRU9d0u7Wc8w6Q5O6INamf3JXhO25B+LoCSp6OhQekUDrQQlMbpvTnoqONAW6MUTGLQ+AO2hzix28cZWW1Q7aBqshk+lgAic6ko+ZmGDM6UCI07jPMIrVZbivJNApnN1SMgKkrE1sCg7wEWAOudJiDEYQfJM5xKSRpgn3sM+G9xLCO3TXWikaUstkOAD4I4PsIq72MHQ02LUtrZt2j9wE754KeixJuUb08omDVQi06ScMoLoWKqxxCCb72mcdQwjYPu3CZs8nGWaL/ioqK0L0RsQej+qA8nc8YM4tTwvbjbqk7nEYCNedBNq8mozC+6lcW/dp56h1QsMpCl/Xy4YGm+X7NnBX8we6VjZ/YpAQZiwjZGf21jKlJl6QSNpSWpRvuS60MX9LUScIz3cIjVPrvLeNdTptCO3cQkJjVp686ZNOQleFh1ptJYdYHe+j3PczzdMn7LTirZBTohPDMG8f3uYDjNfZ0b/6RZP5Q/n/Z2cDz4/xv50cP05wfNv7/Fjr87+s0S8f3mo3Bvo8jz8aEKLXYcF/Pfz4+E8OIefZ4/OrG/P59tB+O2Br7XD+PuOsbOA3zeNA7Ot8+hCDbmWe9RI2n574r0OLzM5fa4G7j0Xe5i8lvX+dxJ/PqF5fMGhmI17HmkB3dD7XxN9+/7+Sj4GdYCoAAA== -->
