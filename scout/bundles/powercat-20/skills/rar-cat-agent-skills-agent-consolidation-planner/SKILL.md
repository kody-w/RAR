---
name: "rar-cat-agent-skills-agent-consolidation-planner"
description: "Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_consolidation_planner", "rar_sha256": "6495e4966188dc553684564bc61d81a79bd533615ee4efcb777e8c75a1c97f79", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "3.5.5", "author": "Alex Clark", "tags": ["agent_inventory", "governance", "consolidation", "agent_discovery", "csv"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agent_consolidation_planner`. The original RAPP
agent is preserved byte-for-byte in `agent_consolidation_planner_agent.py` and in the RCI capsule.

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

Agent Consolidation Planner — Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#agent-consolidation-planner
  Upstream author: Alex Clark
  Upstream version: 1.5.5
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_consolidation_planner_agent.py` and embedded as the fenced Python below (sha256 6495e4966188dc55…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_consolidation_planner_agent.py` first:

```bash
python3 agent_consolidation_planner_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_consolidation_planner_agent.py   # or on stdin
python3 agent_consolidation_planner_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_consolidation_planner_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_consolidation_planner_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_consolidation_planner/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Consolidation Planner — Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#agent-consolidation-planner
  Upstream author: Alex Clark
  Upstream version: 1.5.5
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_consolidation_planner',
    "version": '3.5.5',
    "display_name": 'Agent Consolidation Planner',
    "description": 'Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.',
    "author": 'Alex Clark',
    "tags": ['agent_inventory', 'governance', 'consolidation', 'agent_discovery', 'csv'],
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
        "upstream_slug": 'agent-consolidation-planner',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#agent-consolidation-planner',
        "upstream_version": '1.5.5',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '5305fdbe48b7dc56',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.8, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance', 'word:assess', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgentConsolidationPlanner(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentConsolidationPlanner'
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
    print(AgentConsolidationPlanner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/816WbOjVrbmX1GferB9lZmAmLOiIhoJgQRCIGZwOmxmEKOYJOT2f++NpDyZvuWqe29EP7Qy4xyGtdde87eW9vn9zRv6tG7fPr8xRXRbbAqvzd8+vIVRF7RZ02d1BV5tb01Rt9Fiqod24SVR1S+yagS/6nb6sGijMYuui6Qeo7byqiBaJF7TfVh4XRd13SIeqmDm4xWLmaLwGvCqChdh1gXzg0WRVdHHOv7oDx24AivqpqnbfqiyPovA+rYuF93QNEUWhYuNZi6i2/y++wTkjG5e2RRR9/b5518+vGXg+u3z729BAfaeVZpF3dRVVxdZ6M1CKIVXVVELVoKLBJA0E1C/AvdN1MZ1W4JHYRQvXnc/dlERf1j8x3/kV69Nup8+f6kWr8+Xt/mfOlSLPo0Wfe11PRAv8BrPz4qsnz4tmOLqTR0wTz+0VbfwFl3fZlXy6bnyG6e6Wfxjfvfjc5NPSdT/+OWtBiI8RP7y9tOibsF+7TBff5q5ND/+9Kmor1H740/f+HSDf46CfmYGpP706+v+xRYQfiPN4sWvmrLdvPZqoyBrIsD8O/3mz1P0F7uXSX59Ev9YAzf+NedZn38AeZ8x5AO+f80W2ACsfPt0rrPqx9ceLYiIRwz9+NO/YhukUZAXWdf/t/j+/GScRl4IrPUyyU8fHu77ZbF86fbO819v24CA+Z9oAsi/bvduqH/F++HZ/8R6zoru3Zd/ye6vFiz/sfj5X+r27xZ8WMRf3tioyEBKen4RfV78/giRn38Ivz384Zc/AOv/ko0G6kTw4PBr6VVZHHX9r7/+/EP3ePzDLz//MDQgiiOv/HVoi7/i+Vd2fezzJwu+qH7881qwv1HlVX2tFu85tPi9bv5X+8enhemBSvDtefd58X0mzp/lYlbi66ZPE3yXjR2Q9Ts7/vT2Byg7FdBmeBS5uer87W8LKQvauqvjfqEF9dAvgIP7rIxm4fU06xbg/1w1QOWM2i4Dhn3RgfifPTxLXMeL3/534PUfH/X2Y5dnRdFBj5tfg+9L2iM2QE377dNCBzzrNkuyudiqjKJ8qV7VugOsoy5qR1Cj/KmPPoJU/jhfgEK++O3fcP318e5TM/32KNrZs9ypm/1c6rqhiD7NSllpVL1UCLwKFOgoGADvog6AIHEGCvQME4D7CErlbICHOgACQDGZQeTBGxjp88zst99+870u/VI9azO6eEJRBwGCd3EWHz8CjeIiS9L+SxUFab344fc/flj8n8W/W/VgPu+hAIB4uQBIKGjycQFSaigBGfAO8CeoFw8X/P7Hy66ADTDHAjgsi2dYmheDkMyj8KuRtR3zcYUTCz+KZ7AEYARQChT8RdZ/Wuzjxbu8YNMHgAFISOuuX4RRE1VhVAUT4OoBdd4tWdX9ogP+6GKAs0MXPXb9zW+9h4glyG2v/20hbRQAQHUBfsxiPojA4rrKgPnfQ+D5HDBpf+gW668sPi2OcxAuGq/1mrT1XnvE3tMv9Te8B8y9RRVdv1QzzEazqR6R8jQPIAKWCV4u/Tj7fBHUJUj/sPu694PGm2FSf8Bl+6XqXtHutbMrHv3AtEgGEIQAA/7+CqkurYcifNgPSDpzenkhfHnlEYMPsF/8Ce0XL7hffBlWMIIt/j/tYx7S87y65Rl9yy62R111nlYFKdnPUj6bNNBVLEBoPTPoW6fxtZp8LapfqiIDIdJOf39SPnzxonkWqqEFEqiM+uAPAgEIP/N9xOkcd207C+x9qb5Wb6Dp4lGqgE1BUoOgn2Pt64bz26+SpiBz5/tvSP7waxvOtgKxuGgGvwBxEkdR6HtBDqRq51x7eQgEbTTn3TXNgvRPWi0AdxAbgP8CCJGB7AEV/mG6Yw3UBGn2MPA7eTZ3XkCKcAiAtGnURp8WFkiXOWQ6kKOgfZppgBV+eLBalBGwMRDx3cJd6jVPYeo2/yqg9zVMvrP/69W38H5IMgsPeHogFIElr3OlDaPb06/vUr48BZiWc0I+Fv3Z2S9NF9+DzN+/VA8J34s7yPNixufvTLMA+VV2jwidy1QHSk0ZvcIHxMEDij890fQJ1++yfF5sGH3xTCftATuLH8uvgPbAPuPPPvm8SPu+6T5D0DvZpyTr08H/lNXQP2HY3553f4Kbjy+4+RP3pyE+L75NJn96/QrIzwvkE/4Jn18dsiCaI+71+bwYqvdK8eN31y+HPRwShR9AVZvzF4TLHJtdGoWPNkONvnkUiFKXQNLZ0BNA0Hd0+UoCICZpo2QmfqJNN4PUFeDigzew+Zfq3euvjADVu0pmaOzq7zL1AbPAh08XvaMAeFX1YO9w7sWSaB5+ilndLnr7XA1F8eGt8srovxh65ioPYhIYbh6TQHaAtmYuTo+hCYQcMJA3X/95/JObZ917xm7XAwm99lEBXrngJQ80+TD3tBWoHvNkMkPZs+yDecobin6WuJ+aWcTnIDS3Tu991T/v+khWsEdYf55z9sNiDpEPi/d29sPi64DxGASrAcxuP8+t9KwnIAW/3mnfJ1o/evvlL8R4ddb/QohsrhdzhXmq+y2AvKfHGq8HNc9QD0CkOng0ETNwdtMDYP9ZbbBhG10GgJThLPI3G3wTrX7K88dDlf45mP7+9rWcvJz3ahUBOcjbj92MlRDyCQYbgvtnFIJ3/6Mm8rUWlD7QyYDFBEbjEUYTBEJRYYDjKEFhOIH5AYGEFOKRtB/iKEogeBRhURz4JElGVEDiHhLQZEzSgN8zjn+dm4FslgdQwrGPIzGMYmQIAzaoF6IhFkY+BUeeF/ioR+Lwd0tzkKgvJZ9KzRZ872dnY7x0/f3NJzBAucO6PfP8bKCl6UEr8nxLd8sKXt7wGE4vrtUMhG5zhybiqQhvGG/ILC7epppci/d9EVjOvilCuD0kw5CyNFORgoKUYV6qHG+TeeLuYZk5rZb6QMp3ail7vq1jOgRV6AitlWq9jCsnz9gLbRo6fDHbrTrdU5U5L4udxo8m10iq61w6syiinUmJ3Q2pNqdMH6tm5buOqxXKBp8SFaLxO6U3RjndjboPPEdp4GJqM4HY79OjIGSSyq2kFJ5W/ZGaLoEmqVOlStotaFv3dE2D9sjJQrSW9/ohkgyWdrNB0kgp0LZSWh760wSNQkadQ2WiGxsTcuLs83KJNcOhJ2Sm5xJT1YlQ352v4lnhaFGpduTKaQVVyhprL5Xmtkzt042fjAasH0nWyPTUK+sBVY40c90Zlu9Qq6tpBq3UcFs+0A+xQmWspmneAb4psFUKNpYi6b7DxI69Hm4IccXqcSV3zv20KSX4zqP52boQe8w0s8b2SJtLWj647rdDRtN6Bykp5ZShoiR4EQQatCM5+2zDN5ZUDHebB5N2kOGqjCZWNaOOHJPq2p7Ph9sdLq+Xg+bya3SKh4hUV8S6wbL70EIsVAiIhaVX4TTczM5PlLjwC8YpRWYvLe/MyYa2cSalQROjMn8dtxNd2twS2qZbO1yqmwRHea/ADIizsdNaIWmR9CqzKqfGSneqUl7jBKMLg2qrIIUNJg2b7CAh5eCquSM1YVanpj0udzrMQRzObiikviXZ+TSKJ+G2hqL8rFcJtISXCXKT7qQC3atlTI5VKK3TU6WfZFFa9Qzl0hBkDtQQrHSdHXedb6eQOlKToq7O+wzLQpO3eQPVLsHEuhaWt/maW5dsttYPUoIIdX7dno0017PEzLRktdfhk+ZOl3p1w/tNcow7WTpI1N121caWdCa/2DLSiUbkktvrYdAzYskNFxsVxg2FURSkoNB9GfPkEV+KR2RJyRBNXjflWtukexXJNy5qBr6wu61KgRV3Mp6tj0TaUqBIjQHHtULvxttpq9FxaPPh+rJhLNMp1u1hf1VdhdtbZXN0XCHH1JMrtkbhE9puwibztPE7YyVgqTMd/I14XWuhOdEHXwuuZl2T9J21e2ezqk0XzPsyWmB2RmjyWj00nsixIuVOzA7FhdIg8nKlirxwRcxWuYoa7bp5vXQZDbo7Dcu63K1aFQjudrTHdqaU9x2RSbUWiYSplj5QZWsQPMmdNN9LpfC8TBhj7fOsP4nd0UOcqcebfNk0Zo6YyZG/yffbdql13WYiGbFh5a3maCHNOltU4IneJrrelockYBBHsxVPH23SoE55I96dnX6fSuVoHyaNxI/bw8BalY5s61j3AjbJNpfl0eLNFvf2XJxHIMrr1XYpbmICNkvnomNovGk6mEtwxmmH48mdXJ/LZAki2j5VVzXiSd5wcHaeBHX2hGxlVNwjqTr4OmPesJLgtEhAjvGxn0isuZzhAybbkSKt2NTgCqgfxbzOO4ewCy5mbwOUC7bH1umlFbeBultrW/diZTkYDi44rNeGvEprN0eBgfy9IYTudD5zJmsc5KE/XLKr71K8dtmVuDXlJVe3qAdv0NHIIFVkDEFCupSn0gN+9y/clN5Vdn+0PYcv9vjJik8muvUEnEJLM4VkPNqgg3K83Hxqb57q5MIX0tEs42lfnYfzEiVNETPRhIwulCOhvFr5eAvtzZKKEiK5Uud+XB+WzLG1DFxD6lRBN5Qda0Xnp+2EyOmmDTGLkqr0LvsM3x6N6CyZSXPf0Yi/7xWfuYtnE1fLdFifpYrXcM3E11uCbhyNaLh4SoprAAfL5ugprXeiBmgYTQcqWB6bkKk4EnrQsg7Jc+J2J/FLwq8gybGF9fF0Z0u0W5ZkLaGclaBGMlbHPVsaat+ZaAYgr6VwRN9p9zSoV9eCvkEb2at8BnEl7twGl3MIlzznEPL20KZHQz/Ih+3ErawADE7lNt5btkTz8ibYFYdA9SFEF6ZNNNJywQ9QtIp395LDjkOxhVZr2lnbWxtCL3xS+PqkhJvx4jlT6d5zXLUFOV+b8hTSK8mIFG+Z3bUJyo0zgRanU71uVxxGRjLsSiIUOZFaSWfuuCZNNoM1GlJYfFpZsHGAIGwpnsXdHV9P8XWsG0ls0NOwZVwL75Z6veEJo05jyqw63Xe8q5g72zNWG1pkOGWOXC7i3bAaMebWNLVVWAAqAFCXvpPEAsAvebPvjpke0hW6wenYyPBJVBmRNXMsCldOZalYdZKXh7q+Z/r2fk32Faty05a3L3JnSfC53rlK2viY5KChe7igZbub1q7I9dr+MOkJfPbDsKMNmKpo/JJMrJMfzAkHDXd3A61CseGrQQkglt6UipOpsOBN640mRNsbIerLRMUxrfJz2eSWwogB4GcGhThsRp3Yo5Z4dLrJbajjivOW917T7tudLnm1BcvnPDODxD35yO3W9Ov+ANH8Kdl6yXTkFciNTZWZ6sj1q5XONFJZgkJJ1av2vL4jrKSQ7nG1V4+yH7OXCTd2TGePt92WCdNM2q5b0qmPIcErasZaHJy1vZoO+d7dcLUlc5NdrE7ZjTGqe0ZKqIBHy11EKnbHh0Uk7CynEVGEOE9wHsaGcpW0iDtJocigfFrIlk+uA9XVOMO5i5KoWhw+MLJy9EDbcGS8fD12AWoyUlFlE2rvO+EsEWssMhQkMxhoX3KpzTFnRr5IRwOD8OC24S+pz6sudc0FUo23BpTk5rFsXUBvFzmp3kXLsg+CENAiakR33JVMI0rWR2bQRWwv1tyOS1vXEzbNdrPmN3XQ6ah/KGKDoTdEviXrdvJWmysZw3l9UmrpnPLO5nLJjoIrnGwjYmtCsNclHp5K6AoqTRjY/caYdrDoybuVVNSJ4F5Jk+JNKRUA0rAQsVdxTsxERh0aJjxP/T2IZBU+FbKDRzicR6YclFJONd12eVzJRcX3K0k1E6878D7A/tWudeN9Q2in8ZB3Dbkpb/WaTjuPr1IRRmgsT643xySEeEOZ5ORZloc39yO1ZtMd1XmnY4w3rrEyHQ7Nu/PFr7gAvUn2yOP34rzVVqcyqCDWBxWsPMXF4GhHSz/qh5bYwXByoZHrDcAxFUZhjsDUTaLSIrH82wWSUQdr4yCHmVROEOvebDaJD57VxxWDdxG5K7K9TYPeSLdhLh7Q8dSVpR9nHFtfyuKsWPGhPwub6rZxMCmMlqZ1VWzeH6RV1p3s9dam9nm8PPT8Kkhrx/QTWjOCXLz7IzFEre3TtaNxXLgUJqZk5Rsx7tPbfe8JxyrgLly2gnehuh23J3kdCcoGmD85VZxnXapgueYLLpACxlEspjdChWJRKrkWXnDjVD4WMgHUAoF3PEQL8+FoneTLJchEV0slFKO0myl0YlagW9mni7rdnmPEPDG3kT+qxFXx95x7xJPbPZhE1+ypQyEEiXEcYffm7ZUy3Tb7cauCeaOEVgfvXl2YzR1xa9Tfct7k5qzH+0tJSxkXReKGbqD9WdcPx2R77IIwJCIdUz3OVDFkuoiti+GVPTrI+uabN5PCRfE2eIIVG8fdZnd3WotQzb1TVEgoWEHFBgfRElTKWhe3ac8XIQ12YHnaU/eF5+dMcQ7jPAUa55FbU4i56UyaW4NcGfZDfxUGccvAWA8v6/tx8O6yhSHugCPlhF1ob1iLiqKItGab260Z2gaVaFgv++Hu5FjBfvSsJebjPuKukmBHqw2WEi1tO93BPCD9wbaDuEcboxlpamWD0fRKdrTVhZmzQiu7knwmGw9q02sjEk0XHDkgBcmp0MhSm3Stp9YxHdqTrYSYwk8jfR5Eok5kQz4fUsSPCr88b8MNbLvFntRvuS5T8ZLAEnZv+0hKnVqMtjHzkkepbVSNuYyqQsgiLqLJSpY9cp/4RNgwqJbW98M9Vm1RwIKjCku1xJN6L65pvE3NK4Ju2yLc0NcL1EyH5Zqh8OY8urEPgKA8OdF2W9JmMV5ue28J5pEJp3sgFx/25jq+kcvU2LvLBrGukzJ551bemVXGYIa83wkcGduUkbPQHfMShI0rRiJC8pC7vbgzLyh6CdNpxYDuSljubDJoarTgZUzoQIVGhJKIqeYeaKF/MoiBJcgWW56h4YYiCEogmsYvjzkt1ZsK1QMTu/gEfdkUlHFh8RazClJaEmTH31SBje9+D2ZGfrSx3kuh3sJI60wfNci/L7uw218PZyaovSu71VTFPmOjDl1WHSH7eCbUYtz3Kn6GwfS+wup7B3kIBQkdSqQrWzY2AkW3vhTJvgzt2nFPHmSFRNnqRoo5tCUpvYD7OGPHLhOQLenudSmWZJ2Jd4y7rXtHZKrztjuQmHJbo6qdBehulBDBGEZR9k/pCfTb8MaPjjtHWhuafNmsinMGVzboFMUC1qClNO1znY5bnxqrO3vH9knHLk9g8GeMpizpiFqlHV10h3FruncKlgSuUuFyZ7JpbI5CoZrVoc5v9Qqi9zQrp4cUW1W+rIdUOBUlluFwmGC+aLm7ZXt0pencJnQA4kRlUy7yk8P5Dh+L5bBr+pKeEDxZeed9cHLRs85HLMG1Vz907mYYsTpvchXW76GVuQopa8eDptQhC2YzjWXoBccQQhDFO+i575po0+ch33r9xLKGvBHO8qHp1nZLd1ksiVd2ui9BnmtEHp57fs0xy3W/PK9vo3XKnTOJc9uVHpsXf3V1RqE3yZRVNhs4XMbWSjlHveJyqK9FyPm2jat1FJ6CSh65tFrSCmm1Awx6/dGC7xEaG+hGGylY65eBZHqN3e3dmOYuSh9CVIU2AW/bRQyPAcDXeFBrM3DZSBKdhFdEw+p8kgn1qBhNHmyVILY1BLxzYHVokDdUjETaTgUt2rDWDHjts620X04SSku5RwFosHIx9y2DUAnHR/zA69ebTUtapHJRGlOFFAFLdOma77JwR2qjkKrNbmkPCblZ0iJsXMeE1cXd+d7QW37n2OWpJ/frw9SsXOSgN0S6DQJxR8u3wHXpennRT0vXPygitXN2RX/Juhxt+UbBVbQzw/tA9lg4MPodIFCc5YawjzWhC68hDfPnlRPdlrIvnlHeWBcuxMQmc4tVtbdwM/a0Wrn39UC2B0qxjsoJV0kPRuoz3AmOB5skmCQ61y7ushkWBxeUjgYZ81VoIPWaoA+saMQ33Jad/uQgp5UDE0Xn7I73cbNCy4sagga6CHYo5xdg0o71stayK6ImK38nahAbkb7QkgQjVz1oTXUokiSDUw4nxL8qCHegUWMbo7DDIcjFMjlMGChJdhpFuN5DhNXUG4F2QT6GeDWVcgCJSdF2sE4YYQGmG2hUW/hSLcU+2lX+mIl7B7oXvZnCyk7fuFzoJHA1mMy9SH1j45dq7I6sfqFAtEAWVHdXn7jv4SEbqAS3D6f8sIHIyNWIwtEQt9TBdHJZUruiGInbYLvGul6OxNIgjBSP8pqW72spiJDLnjXhUptuYuB4HA/zoL0EQ28xXfS4VPDLzm+lOmPPVG15CCkp4kVHd6UtiECYpLdAxw5vwTQ4WIkH97jX3ZGbqmjEmeEVj0sMrh32N8ZFznTOtE1XSTFXHbAqphNGk88WdiyXK94HyLzt4LtxYqTb8hyyqnfXkLKy9TaNTyzOy3jKsbHh3+ILS0xMDbXecWkpZw1CVdQmR+DywR72ENZO61qMvHTkdhNs3pfD2MLdZr851mtfGmtb2We+fuWkI1o5ZIRqBK55gNvJ6m/F0qLgWIkQXRZq+nbDkcEh7hZp8fYVXQlQbw5YZB97hR+T0hhvF/ZyDXfocUseIgj1jmm4PVqr1J0geNBP62vFQ5fuurusx2q4IteCkhFP2DPsJTwTx9VV9xl1SyEGcsqPrKl7cq6EvnGM+UE9Da68xwnRXbY1j2xWl02G9vKBSkCrCrqOMdrLlLenoxjedavVdoWjMa1B1hXeK0SAVLcG1bGCcFNsFBl8L9NVRkfQNhKbQjn5Zze5HS7CxQ0ZCyaPwrmn76ZyIZcQu7tP4nqFZb1kIwpj+7og46hSHRWCCGc8q66GqaSnA7Tz3KEFlQZyW5Dkxj1gGOYf/3j78DYfNLwOeP47f60xf3n+/+w7/OfX7V/Pcx+nLJEXfn7s9fm/Jc0vH97aIAOyPI8numJIXl/o/+fDiY//5nBwXjk9/+5hPm2+9V9Pvnovmf8C8GWZ9yN9QP/tMH8+DvqeKbh/kn89v5/Jg26cZX2dLAIR0flo8e2P/wt70SG9JykAAA== -->
