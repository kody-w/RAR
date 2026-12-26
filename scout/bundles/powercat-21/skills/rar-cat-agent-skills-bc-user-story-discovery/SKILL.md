---
name: "rar-cat-agent-skills-bc-user-story-discovery"
description: "Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_user_story_discovery", "rar_sha256": "9f31cfdde9b97e22b27f0d596941ee05ea30230d5ba9ef86913fc595264e675a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Fernando Artigas Alfonso", "tags": ["business_central", "requirements", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/bc_user_story_discovery`. The original RAPP
agent is preserved byte-for-byte in `bc_user_story_discovery_agent.py` and in the RCI capsule.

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

Business Central User Story Discovery — Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/
  Upstream author: Fernando Artigas Alfonso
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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_user_story_discovery_agent.py` and embedded as the fenced Python below (sha256 9f31cfdde9b97e22…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_user_story_discovery_agent.py` first:

```bash
python3 bc_user_story_discovery_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bc_user_story_discovery_agent.py   # or on stdin
python3 bc_user_story_discovery_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/bc_user_story_discovery_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bc_user_story_discovery_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/bc_user_story_discovery/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Business Central User Story Discovery — Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/
  Upstream author: Fernando Artigas Alfonso
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_user_story_discovery',
    "version": '3.0.1',
    "display_name": 'Business Central User Story Discovery',
    "description": 'Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.',
    "author": 'Fernando Artigas Alfonso',
    "tags": ['business_central', 'requirements', 'productivity'],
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
        "upstream_slug": 'bc-user-story-discovery',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fdcb66d3e16521eb',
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class BcUserStoryDiscovery(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BcUserStoryDiscovery'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(BcUserStoryDiscovery().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/716a7OjVpLtX9Gc+WB7qCreIKqjIy5CAiEJBIi3q6PMG8T7JYE8/u+z0Tl1yp62p+dG3LiqiDpC5M6duTJzZW6hX1+8cUjr7uXzCx91lVeF9Yrthizx+hVbxHXV1y8fXsKoD7qsGbK6AoL62FWre93lfVo3q6oeon6VVUO98lZddMuiu+cX0Woz9lkV9f2Ki6qh84rV2Efdqh/qbl7dsyFdgWXDU9ILgqgZvCqIVmCXIeoy7xPYNJq8simi/uXzz//48JKB9y+ff30JCq8HH71sAgPouyzqtlkf1Leom8GiwqsScLeZgVMVuG6iLq67EnwURvHq7erHPiriD6v/+I/87nVJ/9PnL9Xq7fXlZfmnjdVqSKPVUHv9EIWrwGs8PyuyYf4EULl7cw88HQAMPfC5H7qsSj69rvyuCUDz9+Xej6+bfEqi4ccvLzUwwVtw/PLy06ruwH7duLz/tGhpfvzpU1Hfo+7Hn77r6Uf/GgXDogxY/enr2/WbWiD4XTSLV18vyo5726uLgqyJgPLf+be8Xk1/U/cGyddX4R/r5sPqzzUv/vwd2PuaCz7Q++dqAQZg5cuna51VP77t0YHwVEuAf/zpr9QGaRTkRdYP/yu9P78qTiMvBGi9QfLTh2f4/rGC3nx71/nX2zYgYf5vPAHi37Z7B+qvdD8j+99UF0tNvMfyT9X92QLo76uf/9K3/2nBh1X85WUbFRmoj6XYPq9+fabIzz+E3z/84R+/AdX/Us2lHrvgqeFr6VVZDOr369eff+ifH//wj59/GBuQxZFXfh274s90/hmuz33+gOCb1I9/XAv2N6q8qu/V6r2GVr/Wzb91v31amV6Rhd8/7z+vfl+JywtaLU582/QVgt9VYw9s/R2OP738BhinAt6MwfM24I9///eVlAVd3dfxsLoE9TisQICHrIwW4/U0AyTYP1kDkGDU9dlCba9yIP+XCC8W1/Hql/8TeMNHLwG0+LHPs6LoYT/4urDj1yc7fg2/8dkvn1Y60Fd3WZJVgEE1VlG+VM+Vy15NF4FFN8BP/jxEH0EZf1zeAC5e/fIXGr8+F39q5l9WgOoXycVgjRMXiuvHIvq0OGOlUfVmeuBVq2iKghHoLeoAGBFngJM/ACf7urgBilwcf7qxCjNAIk9+X3QDcD4vyn755Rff69Mv1Ssn46vXVtLDQODdnNXHj8CbuMiSdPhSRUFar3749bcfVv+5+p9WPZUveyigJ7xBDyw8XM7yCpTSWAKxpTUBDvfCJ/S//vaGKVBTgXYEMMniLHpdDFIxj8JvAF/27EeMpFZ+BIAFoJZNDfpilayy4dNKjFfv9oJNl1tLK0jrfliFURNVYVQFM9DqAXfekQStctWDfOvj+cPSDp+7/uJ33tPEEtS0N/yykjgFNJ66AP8tZj6FwOK6ygD87+F//XyJ8Q/9avNNxaeVvCTfqvE6r0k7722P2HuNC2g435Y/23UV3b9US2eNFqielfAKDxACyARvIf24xHwV1CUo+7D/tvdTxlvao/5sk92Xqn/Lcq9bQvGacqtkzMKF+//2llJgahiL8IkfsHTR9BaF8C0qzxz8p/FhaferZ79fvTf81ZcRQ1Bi9f9jIlmMYgVB2wmsvtuudrKuOa9gBXU1LKC+TlJgSFiBjHktjO+Dwzdy+MaRX6oiA5Hv5r+9Sj4hfpN55Z2xA4horPbUD+ILbF30PtNvSaeuWxLX+1J9I+MPwN0n84AIgFoFubyk0LcNl7vfLE1BQS7X3xvzM1xduFQuSLFVM/oFCH8cRaHvBTmwqltK6A1ukIvRUk73NAvSP3i1WpCdF/0rYEQGigIQ9hM6uQZuguqJu7r8Lp4tgxSwIhwDYG0addGnlQWqYMmEHpQemIYWGYDCD09VqzICGAMT3xHuU695NQaE/5uBT08BFMPvA/B273vaPk1ZrAdKvdAbAJT3hT3DaHoN7LuZb6ECtpZLoT0X/THab66uft80/valepr4Ttigfotnfn3HBuRcV/ZPwlzopwcUUkZv+QMS4dlaP712x9f2+27L5xXH6iv2lauebWT1Y/mtQT17mfHHoHxepcPQ9J9h+F3sUwLSfvQ/ZTX8Tz3pvTV9XMrk47NMPr43EvgPG7xi8Xn1V0eIPwi/pejnFfoJ+YQst05ZEC05+Pb6vBqrd0r48Xfv3yL4jFAUfgD0tXAdSKAlW/s0Cp9zhBZ9DzEwrC4Bry3Iz6BNvreRbyKglyRdlCzCr22lX7rRHTTAp24QhC/Vexq81Qig6SpZemBf/652n/0UBPU1Zu90D25VA9g7XIatJFoONsXibh+9fK7GovjwUnll9NcHmoXJQX4CzJbTDygVMLIMWfS8eh9flos/ntGeRQSqP6w/L7X0YbWMmh9W71Pjh9W3Of551KpGcET6eZlYly2BKPjzLvt+APSjF3ASG+Zmsff12LMMSm8D7D8bsdRQVjXj05JvFfkWxMYbAAUZ2mlpSo03F7UXLqb8k/YBdPJo+LocUrw/2eP8fOMVrxUL7mULbYI+s2z7uuhP1AK9XdSOi+zi93cgv/tXvzr12xOP4fUQ+evLN6p4C8bbWAfEQU1+7Jf+BoO0BhuC69eEAvf+1wPf2zrAaWDyAAuZGEeDOAwjxmfoCMN8jI6RkGQohkCjCCEjD0cwHHzie0wUrykGxeOAZEiMIiKKJj2g7zUdvy7NO1tswUKCXNMMFqJxFFD+eo0gIUL7QAlKBQyCY74XYn4UfF+ag3p7c/DVoQW999lzAeLNz19ffIoAknuiF9nXFwdDpkdb9HVKbeZBRY50XeeDdmRKim3qM4YF/uyHIj84Q+ZvaqNrOXl2t0J5ETxh4F3UjtUUqjUmb0jahZNmvrkjcjzw/Nr1DmU84qc8JkmCrhF4p8DwFMKzmDHKI0D3O8JB2jaP+cPVzfaX8EicIkSELiggUnLmxSJseqlD6JjbS/qBKEUDJ6lbtsasoNPZLK4RDb7tYL48xa7bGtY4SDziWaSh7Zhd7uR5TgpiRpUq5dKWgMXmKOaiq7dF44yymbeOOprlttorLCwURSUcN2g/2aMS8sKBK40Hb9Z+bDfU+hoqM6zeptidBCygpSmObH8ONp6/a7JqgoL+uJVJgEAHAt/eqsPUFzkmXuv87uaWw8vbHd1YeQGnkXVOhcfgF+sZluSNPOWITWEcRV+d4jwm14RG9JPiUhdN3xwLnZmru/DY2WvzWCZoHmutiGM2f1UcetIP3JF4aNIp0gaqG66pZh11r8UiRbQkJlEP7m5PXd0pqvjMRZl1btTZVMBVx9uPIG/tgytQntFIHRpr3e7QoyOvP+71rIRZUZdwpV66SyPpNaKATD2QpKjCh75rYZamL4NNq7XqW042SIl/m4M1l09g7nJchq+vN4hldk5LXxwvlDfRKYfl2ymEjjstxMnbvg3I0k4fhBFvRB6GidPQ8lZEc9VxZ+RQdyCr1txBna2WCLpLw0N5lORhdLXalVw3a1DXuoUSnjPQscNkopkwZicUgcT62f7cKfvHHkIgFGIbLCp5G64eUETDt6igrIOBXM5nUeYH415b3YU48OejSRrNpMMwnMBTN1waTLCpqZznij/4gjtEu5yfBGoMbW6fbseL5t0vtDY+kkvBq81wEAXHaU+Y6omlhtpcEs7r7UPvYAgaTyhKxTe7W186miFDeL9PjtL6IYvculZ71s2d2y6eveZW1sGjOOZ0LcRUtuPQh4ElxYASF5HeI3Bu2FWZi5tGSw2rTg7U8ThdpG19yQ5adBRlJGlb25IUo1bu2nyrdTcxAzY45H4i1jsxpPeMdwXeQyXJGp2G06UAm6eoRt20yRTWiQAt+8WRKLi+cBpL6qZUZ905Jwv9mOCucDWu22sUwmo2Uwcyr/GJvcAPr9G3rjxVWIFSpyGgsIe17flT2fZUItVRKHjaxaXnXMs9Xuj4y4W2Emm4MpkasAq29WevP3vXYB4ON5Zs1z6d3IXjMOybjX/QPLNI9qG3KUQHEYKCi649RxgZMxBUj9pnKHFI/36lIgS2RoxiE5fTbncwpqVB1AZxfQor6hJsWXSTCyzlIekZO8uM5Im675qn4pFEwkZpBRYRLzTpULhoH+bwlp6rk1JeEsOSBlyoJfI8ZPdKiJkQVe+ywXiJZaYYa4qoKSGtKFziXSea5imurO1emYpQFKtLojd0K3bQHkUwVRYwfegvREDO1+uDOFSRImHb1OJLuMf52SRPPL0PJIpg3CqYKlIzd6xZFWfC4DPv6tQlOGulQstwNXbvVLtI6A51aMfcTKNXG4yh8ke36zyy6Y+olo5d6Lfn3uWvUfvAb7uE50UftdyktQflqOM77zzsqczKneA+bkyr3DacYm7ttQxveDwKiqIgK7Gx65q+4n5f4ty2PB7nSZ85VC83UTw3sQsfu+DkI650moNUDk9eObrwBuuhjpwy54Af4Y5VYc48dXPQeUhSQTqx6Qf/Iktoh1pHzRTvA+nr29HrtJmbme0Ib+pj7nqweRUugjKfb+ggeZHok3uxJiyd5cfOo9J9y5TJ5dKlCuldEkFzJ7E11uouPdoMRpPoukf15nQpp5ZD9koqgUjtL4z8gJPbxLC16KQPR4z1GNnhfETgbAKPEyskpABvTFgb2XS3t0ZnPvL7gEPruOXYqUgpRxtEdZiwOW/HPre6LeeLqr8ViMwKrEPR9TWRqVkpZmpSHnLZdMj5KDBbFG+LR6auYyo8yRYeYfH+VPKUDI07+pxOjmapMaAMIbk9LjMLc8PJc+bSPeWkbh/OuYgk+Blyr/z+vjfutukJwURgGmXs9qwnF8E2v0vbYjDoqzIdD60/VBiZ516K8kcCgh8PSt/iMHyIYqUIugPMQVw+t5nKKezNbDzCaxW/9by7QfAmzGPp5SEd9gLfBfEFm/WgeVDVXCMmZZSARnBtcrxcyM/G7dG3iljNiUGw2R07yAjmrk8VyqjEbSMcTrJ8JyB1Yg5TEbl3Nr1AJ6muH4Ej7nW2OE+C5dSG4JxbOhsP5hB2O54GDh+oYkzSdhzM41wLJHnwzbny96E0mV2WsI8WmbZEf5RnsvPsZDrYYEQIzgTzIM7O2WFKdTwcjaT3tNNDlibOPUG51hBehaeykQ3r7U0Tef1mmmbrax6FallRXmQbeTgmTSvmoeuNC84fpfPVQY9oxR6kkvFyanOQSB9CXI7V2k2NePC2YMzd9pgdinPsBgBQz0tqeZp6LDsAWidjTKIPbn+9bIdoDLVLde/NabPfs8OUBA+0ZYhuYDZHVcuU3KRujHU9lev5eFLXXpvXV3Nz3W0v69tpzYSl6RMxnU3h3aNs4rQbtNEfOoYvKwILRLX0wt05JdyZHQv/uMtvSFZn887LJ1zyjGzWHnkShN5uIzkXFdmdbh4ppPzFGtzj5BQT5tzrgCOCLSH43FpWr+iR400wN3AVF0ENdA4NlVQSB1EeNs5SJqV5RToCdhG3rbXBkMx7KGi2h9TmnkgP3s3OUcjlAG1RaUd/w3SPzVwytza/bK0doDS6VxpexxKeSYeLY5qa67g7f9odt7scuZm8aSicpl4DpTPRPSWFkBMk5i4vfdg888UZm8Egmwrq9c7tIu1Sp0luXGaBrNCSavuEU9v2smsCTN/c65OC6xHB3uf+7qQeMrkbNPflxs23SoJjzD5At8ZwXle+D1oAPeOnozsf1v656zm05OtC8ub4ImSKVapX43IToqCtimL0g6sxk1Au8JsI254Ei+H0S2elSXY/5T1ydJkQFiz6QJ8UDanWcW2FbrSTmgMfS72kXzwsWwteb9GSUwd8jQ9gIGV1RxI6xcB1js9L7eJBYOaghbWGylyYu65N0uI5rjAsiQ2QP2GmDo92LzjmoXZS8jjf+ZS1dJEB2e3Cj8mcHOw68HVtuikXJOiNjwvF4oj2KuMbMkCFY5PfivW2OvDYbkPdyhMa2WbHrt3O6HvtMo34XYkJob9stqm+bcSHk5MXKFXRY0JlRdqLswyRl922ILRuvFeyDtotZI+mtL9LRtxJHqIZHVYZiBmX554rizKYPEPXaxgbks0QNPPEBX3KbTpSdffCUd1c5Xup3lWIWxOP+1mA/IQZ9rzsPMiS1tXKd93cqA7lzq5uLeors5BtxNDMagZJD1amqjjO3VSkU91uc3pchwixjEtDSA95faKH3mNlzcTxKjE6JmR3B7VX0kM/GXtLUq3twRPP7siap75FTBuTjzVgmt7w7L3MasTg8NyMk4lwJ5gMOfva7kohl2wMIX7YH83N4HlbIVuPQ+saWbh9BFAYrh9+0tYt0dSk1T2Qs9zYEd/TqndouWK6TgiPs865GDfWbGE2xgiqnik3SxEYitTLtrL6jUHRHT7KzqlnblEL2YpWhV3H4r1ujTCxnq5Dkjy88NAeIH2y1KhtJThKlS0SJRd203HMsMV1m52nq2c19fohhftgTxmPKDc8o5P4GLaD3cN1esEBYS3I2N8SAADs5HMSSWDSnkoeecxC7X6tDGLcKWJObiA11pnEZyNx50fd4FW0XeLyTVhn/Vq/ry96vTnlIJK0oV8f+1HGTXTnFKHsQzdcNfC8aUic3rclg60PbtPofsrUuGespQczoA7DnaGbXzpIn/OjG8C1sRZhjdBvpHm4+CzbENiwZrfbaWLJOrxOsFGwcP/Y52sKiQS0eiRM0PHm5vC4rtGxZ2hha2p9Lm47mw6aFi8EZXcI7F5ADyUdr70mgs/SiEQyB49HYztvJDz24Qc0liNc9pp689N9oZwRiHY5/DRCCtY0N5AdEQfzqHUSoZqGLZguTpDLBIxwL2aGpz15OzN7KjDbNqYYmN46nNgOjSy6hSh2/T1QbrBRxWHlrmfkDtDBblst6WpDmvvUrNwR7UjI5mtzP4xSzYMB0sZqIsRCTLEjA0z2XsVuoUcPxRA4gnL2EWXEiLqLuHMhPFXvY+6sb2Hb8rLMyHpR2Fy36/FEq/Jdc2xzJuYixv09UnBJ7N10J1VPDyvn/EimPWnvcyRdWbs+woJ7FrCk2dHuWp9wLrNvVBMrfo8g0FY8sWAiuvTOwLp0gj+8EuJ09MSw1q7czEUwQXttww7UOXtQdXCihuncHiuZUcaTYMNl1QWy65bqgKPYIfWTU+XiW7Pu3DwmM0Slj1B1fSTKrd6d9+ZB00d0D85cRzJCZxev7PIq11I6baqYSRxirFE8J6kJSsj1GfQW3XwAk3FzR67NhzAqso7AhSLTyNqVR3RQvL3N2q7hIw+tClCkk5IZ1VvRubYElZgUvGevD67erjm6lWp49N0+Elmp2xNi0Ot9hOZStYtmTdvmODoN9E0SIezI3FNwGvRAbd3lirh39k2TPagaHKbbk5NtW9zBrh4OSYQ6RHZ0yIXdiYql+8W4VYSsImvV3oL7Tg+ptBLoY0XjMXRgQEHYzIwyKXFQvPMJ0UCChP3oqDUyu8f9ARQ5ixv41eHVUMxdGUWbfTBuQTns9VEomP0u2pUUQatqIbPRnXq0Sv8Q1806Nbat0xhTkAjZoCadEnT+1RBVy4AH7zYaU8XH0/oWsI6wK+FHDftmyp3CnDlsd7Jr3xqTE/bQ7hjrAeRKorpGAiq8cA8MJjw0RE9uzdyz87nYQpUzjjV0lFsEkUoMQ+abgLMGGFaHsgidxwmmwPznXwmFGdhbsonWRHFfG0nWkIQ+0C2rWH2dXrdIrwGaOBNjtU7PxGnWpT1i+/po2mXfbnvaO43zA77LV313tiMrVTwDmThLuPEjPGC+YJABnttNiDgt3oYKZZ+PLsaGUZUWR4VYXyvpXCvgQHh2txwibUdCSXX/ge76rErn8Uonw2VtgTNhYx5cx6tJV74Op5i/xcOuYJhUUc9lbx3ga7JFZX0uN/b6BKEHyUaG4kRp/BQyXlFoEefftuAUpc+hZHNXXUspvO/7gdGIdenThaMyLCBKhJXadV9ArBnlQczYpztEMIamX2GE8k01lDVkKlPfEpndvlB3pCMwm7LITQGfTDJWmA7Geypt7VsW8gy9wXJbRL1dQuG4SR5vUfwgLhaZlpSxR6eRdiFPQMJirWSl3RIVGe0KKLruFEmYfCg9iruq5tZJ4KIZwVuXWrjtzfloe5XC1HvqPrTZI1uL5wvqN3uRgiEqKW3yGLhxDlm9GOduT25Q0p7RQ+JnWZSj9k6K8tOmBqOuxrFzt4elzV7f9vV8OtgYDpW7rXjc0ckU7Z1hmII1dT9JDln5N/8CQ5HdnEkUDGZhfWbjekIGce1Q1/Nxe1dMDfUJT8PR+/pkw+2tjDq9OQ8D3tQw0c3gXOl66Y23Z8R8QCpsyjenFjF2O86bNFpz6agkxh2PtOlGhycfPbTXsdl6uGCTOqyvZSR2N4f9w1Zyy4274TS44Khb9iemNkcituXhtj2DiZa4wqUqd9M6CHbxjXzcmbo8wzRq2iGhBSRbCR591qMzB6u2PzL6yJ26vAYnfQ5eY1V4GJJzduYavz5yB/mm0YGgl3SN4ZVZi5qyny9bQLAWckFS35Q1Oip2kJoBc+1Cxbc8GL43N0jgsAzfylCI351E6pnDNYoFPzjPSFTsy3W7vSeUlQFWTGyaEi6QdtlZj3tdW2Q2prY65OfrZPHxmtYpiIE2+kQVLBpOUC9O8M7yr7JSINdSviESte8eWJWopizrF5up88q+wmxXkfy98eSEZV8+vCxPW96emfyrXzksX2L/P/su/fVr728PTJ+PSyIv/Pzc6/O/tOQfH166IAN2vD4e6MGx9O1L9f/+cODjXzxyW1bNr78TWB7jTsO3B0iDlyw/knvx355vfw1en2+/vD/keP4Q4uVpfrg8nLxlw9Oit0dxwBD8E/IJffntvwCv39YwDygAAA== -->
