---
name: "rar-cat-agent-skills-power-automate-documentation"
description: "Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_automate_documentation", "rar_sha256": "0ebd4585afc321f16c2b575616611f89f309ca9c326f6c57621b0058de42b3e4", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Mathias Salomonsen", "tags": ["power_automate", "documentation", "audit", "governance"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/power_automate_documentation`. The original RAPP
agent is preserved byte-for-byte in `power_automate_documentation_agent.py` and in the RCI capsule.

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

Power Automate Documentation — Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/
  Upstream author: Mathias Salomonsen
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_automate_documentation_agent.py` and embedded as the fenced Python below (sha256 0ebd4585afc321f1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_automate_documentation_agent.py` first:

```bash
python3 power_automate_documentation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_automate_documentation_agent.py   # or on stdin
python3 power_automate_documentation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/power_automate_documentation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_automate_documentation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/power_automate_documentation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Power Automate Documentation — Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/
  Upstream author: Mathias Salomonsen
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_automate_documentation',
    "version": '3.0.3',
    "display_name": 'Power Automate Documentation',
    "description": 'Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.',
    "author": 'Mathias Salomonsen',
    "tags": ['power_automate', 'documentation', 'audit', 'governance'],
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
        "upstream_slug": 'power-automate-documentation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '409d6c26962f4e0f',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:audit', 'tag:governance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PowerAutomateDocumentation(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerAutomateDocumentation'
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
    print(PowerAutomateDocumentation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16aZOjVpruX9HkfHB5VJXsCKqjIy4IBEJilVgkl8NmB4lN7MLX//0epKyscrfd0xMxH6+qIlOCc979fZ73JPrtxe3apKxfPr/IbpukbrM4uFmZl0UTFi8fX4Kw8eu0atOyAEuOXV00C3ehlUNYL5iuLXO3DRdNmXXzisXrlFaLtGhLsMbPQrdY5G59DcqhWNRhFNZh4YeLqKwXYR/W90WUlQNY3qRBuEjbz4u2TuM4rD8uqsxNi098EWdpkyyquvTDpvm48MuiCP2Hpndx4LJbBEBfHboBNNRpG0JBmIXArNb1su/UAe+KGOhZtGXnJ2HzupDdqlkMSeonD1Oahe9m2SJ0weeyTYCHs+SuqEPgYB8G3+kHQXg6n85b7q8gUuHo5lUWNi+ff/r540sK3r98/u3Fz9wGXHp5ROxrwLjS7/KwaN1HWD++ZG4RgzUVMPHxuQprYHUOLgVhtHj79KEJs+jj4r/+6zq4ddz8+PlLsXh7fXmZ/xldsQBWA/fcpp2tdSvXS7O0vb8umGxw7w2IUfuWwQbEuohfnzu/SSqrxd/nex+eSl7jsP3w5aUEJjxs/fLy4wKE88tL3c3vX2cp1YcfX7PZuw8/fpPTdN4FRGoWBqx+/eXt85tYsPDb0jRa/HLQ+PWbrjr00yoEwr/zb349TX8T9xaSX56LP5TVx8WfS579+Tuw91nGHpD752JBDMDOl9dLmRYf3nTUZR8WLiixDz/+lVhQRv4V1Gj7b8n96Sk4AYUKovUWkh8/PtL382L55tu7zL9WC9qj+J94ApZ/VfceqL+S/cjsP4jO0iJs3nP5p+L+bMPy74uf/tK3f7Xh4yL68sKFWQradu7hz4vfHiXy0w/Bt4s//Pw7EP3fijmUXe0/JPySu0UahU37yy8//dA8Lv/w808/dBWo4tDNf+nq7M9k/llcH3r+EMG3VR/+uBfoN4trMePfew8tfiur/6h/f11YbpYG3643nxffd+L8Wi5mJ74qfYbgu25sgK3fxfHHl98B7hTAm+6JUQA//vM/F3Lq12VTRu3i4JdduwAJbtM8nI0/JmmzAP9n1KhnjGzSGTGf60D9X97AtowWv/4f320/uTFArU/NNc2yBqrmpv/lDQfDX4LvQe3X18URCC0BoKeFmy0MRtO+FI/ts8IKQGpYz5Dq3dvwE+jlT/MbwAWLX/+V2F8eEl6r+68PaE6fgGestzPYNV0Wvs5u2UlYvDnhAwoKx9DvgPCsBFi9iNJs5ow3TAf7gTkPhxZBCuCkLQEvzbJBmD7Pwn799VfPbZIvxROdscWTDxsILHg3Z/HpE3ApytI4ab8AikjKxQ+//f7D4v8u/tWuh/BZhwY44i0JwELpoCoL0FQPt5uZH1uAGI8k/Pb7W2CBmALwE0hZGqXhczMoymsYfI3yQWQ+oQS58EIQXRDZvCrr9kmAr4tttHi3Fyidb82kkJRNuwjCKiwCQK13INUF7rxHsijbRQPy0ET3j4uuCR9af/Vq92FiDrrbbX9dyGsNUFCZgR+zmY9FYHNZzFT5XgPP60BI/UOzYL+KeF0ocxkuKrd2q6R233RE7jMvgHq+bn+MGEU4fClmpg3fK+QZHrAIRMZ/S+mnOeeAvHMAAEHzVfdjjTsT5fFBmPUXMPI8692t51T45WNIibs0mFngb28l1SRllwWP+AFLZ0lvWQjesvKowX+YkP7A+IsvHQoj+OL/T1N/MU3NAWQEweAF5shzC145GqdnYsGedi6A59AKRpuHQY8m/jbufIW0r8j+pchSUKX1/W/PlY9yeFvzRMuuBvYYjPGQD4IFjJ3lPlplLv26npvM/VJ8pRAQpsUDL0HwAK6AvpvL/avC+e5XSxMAHvPnb+PEo7TqYA4HaIdF1XkZKNUoDAPP9a/Aqjn2X2sE9E04t/4zrt97tQDSQdaB/AUwIgUNDArjETqlfCYnqsv82/J0Hv+AFUHnA2tBPsLXhQ06dq7aBsDEo3qaOQo/PEQt8hDEGJj4HuEmcaunMWV9/WrgXCp9Gg7fx//t1rcOe1gyGw9kuoHbgkgOM9oH4fjM67uVb5kCQvMZEx6b/pjsN08X3zPd374UDwvfCWauo0e9fgvNArR43jyKcEbKBqBdHr6Vz9x08zzw+qT058zwbsvnxZo5LpgnrD64b/Eh/8qqDwI2/5iTz4ukbavmMwS9L3uN0zbpvNe0hP6JSL/n009fie/TH4gP+oOWZ0A+L/75xPaHZW8F+nmBvMKv8Hxrn/oP0Hh7fQbt+A5eH757/5bAR4LC4CMA2hmVQfnMtdokYfCYfYzwW4b/0MCA1d8J7+sSwHpxHcbz4icBNjNvDoCqH7JBDr4U71Xw1iGAUIp4xqSm/K5zH8wPcvpM2TsxgVtFC3QH84AYh/ORLJvdbcKXz0WXZR9fCjcP/7uj2Mw8oEhB5ObTG2gXMGy1afj45M9wWKfu/P6P52L18cbNnsXctMBEt35AwltzuPGD4T7Ok3YB4OSB+IBen1QETnlul7Wzye29mm18Hs/mge592vtnrY/uBTqC8vPcxA+gBz/fh+yPi6/Hnsf5tOjAifKnecCf/QRLwa/3te9HfS98+flPzHib9//CiHQGkBlynu5+qyD3mbIKFOrHhWnsgUlvAZ/JvLk/SP+f3QYK6/DWAfYOZpO/xeCbaeXTnt8frrTP4/JvL1/x5S15bwMsWA4a+VMz8zcEmgEoBJ+fZQju/c9G27fNAAzBeAV2w6EX4ARFuJGPoUiEkD7qESuCREgSQSKKjjCY9l0a3CQj0idWJIp4MExQQYijHhbiQN6zkn+ZJ5R0NgidBa5oNECi0Cc9ioLhAF55GBwA6TSMoZ4boF7of9t6Ba365uXTqzmE71P2HI03Z3978UgcrBTxZss8X2toibgQtr+MlbgsYGpkIZqVbyJDH+vC2qeY6ncrl1jelPq8s5sAqbz1aXtkzHHYsiFz0sdArrJTtOWXZ4kqHI1hDMZU9m5G3q77rPW6cTvAtHbUVqslQIAo3UNLwofw3Z1QJ4relK7sWdZBS2sbPd3MoxStoWCtXVvzts/95CB5Xs3taHXCDzRsXlOgTpuwaKNeW8Lu4o0WZRi1veI2ngVWcjN2qDw6QeltAvlo2np6t/Um4HhDbjEjvKmNcPHtqzkUrXgYlWsp2eTFn1KugxGWcl1DpWzmYqQdlcOsLEmqhMqXEqX6KiRQOyAhnp5uSkOiQRpSPYbTHJxLwUbLGrVzWJIa7AZZQkvNLuCVfTh4vO27bnPYy+u8TVu51g8Qnu2ueHrMPISaILlllfFKhcRVQFb1KYM7nUAUYNHE09JWKq93E6KPrhKlEWUd0It17fVpE6HOZh0iWJzbvGkkl5OA1x7iHMVD3pi3yYpKmiOnO8dY10NEGvmG9B1zClbLKwjgqC2XpwPt3gIiKeHuvMmA7rw0zuOG0N3+7ApTIPOXARuK42U/VmiO18rhbCfamCTRysDIzZnKJrSAGC5TEAtPyr3ejWbgpZqT+Rl7Fnb8Vl7eBxOD+D6VM7+KsC4fEn7SciwbIT7jnYAd2XhzqZX7fXdKD4w8LLlkY/XmjZvOpjdcqnh/0ij6cBsklzwhcoKbw/lwS729arj2tDlsb619qZFjAwnQPV8iPXuUcTyB+9vAySaBSBSNn1yNlhkzvcDTPSIgKIF5/cjg0tDtTJRmKe9c6ZHoaBC9idaJckg4R7DTqVL1EY+gEhPsYLMRUn7Le65NMuL6uj7fbPmQqpuJU9bY4TbxZHNF0R2OeMJ+kvclibaZlEralYGLFb2vjbXW+4SyWaulxKSVYvl6jYTbZrBQmT7dD5Rj1MFOAIkrTWRdX+X82rDIuK1XvFrudzIvLJOlhMn7kD0baGuPB6lgFHaH977M29nJr65pv9eum0u6ckZa8KXeUQTT4WK3cDCapsJVDQ9Qj5UVhmF3fKkudXjcTuss1Y0bNZH78yUw0mRbFfvKXJWCQ16KdTXZKOPksJAyepDTZBXYdrxlK8MwjbKMJyOmPNDma3u8i8bIJgd9zC9xPQ7xEtJ3KBMf19aFuXaCTln6Hd9JN9WpPNK7CoOy72Utbw+pTdzJuJQn4XwquYI47o2rFVebA50FspaxvC2eUjW7AfroOdRbjoLOCTSnpGCgkg0IHfV8eT9P+yw/e3s5ukjw2uEHOxtFOGEDXVxRBcGsr/Z+Y4qcarcX+qrrDIVypxDZuohLXFfHozQNZGX4ygiKCXMLCee0s8EycqCywfY85HqznoqT2edb5IxNJ9D3wQDzXpwOobnyOoeANkrU7Lc32xo0+6Judi4bFKI0rkI8WecnLEv5Fg5zbaO2TSneUfPk2tJGGPJx7UD2urnzKK1qeHLMiknS14kgjOh5Etz6VE4jtrLphonsMNM5e6CZ9pS30mijRXEYWk/YNpQp305mMCwFRwZlaLH9gUjj6MJpw2WMkvVqJOq7JrA9XSS3iRP22IGS0ZI6KsQlQNObJh3tTB3MDee2p1qMKWGDXjokc6W0M2QAfZXouahQbolQwCwlRhCptQ6XFu0zSdaGmK5HLUb0gZZqJkE9xdsde/68DAQyha/9dVxKlp1zlaA6qiMrNLvfcaO7390pa92zHsbQ1XhiNpIAZ1YWX/XbpG7C004KCWh38fce7kdW7wrRSkdU5kJy9+MSHJojl8lbLIVr8jTacXFTfdFDqYi2+e1kJ00V7NfHvXWyJPM0VIR3FFMwgKBEwaRJgkDpjW9OCKZzdMS4shxr53Gl6rEanNGz6GJ5eblXWZ+OGWNQKbytzfTEEDuHajC6R7bLbKxP9q4GBocu0lG8cyJiSznZIYvQeswT7Og41yb1Bn2iDAJzzmvZjCITOY9sKZnQYOSnvSx7hWHsaY/2xQxJe1XjLtyabpnNZTrfyk1e0MQJD3VeK9tuu6lvI8DQ7HKT1tb5smXcU0017fHalCtsr4SupUbHCTrxJYJ69ISPoevE6Gp5PFHiJsmOYyiFuJtO7toQcYc9HgVrMk7ozqUlONe2GNcDjL8MxbrWOyTmgvFyy3H5MBTTPmmbSyQvGSMy1e1qCVoWIW8JcpHUytlj+DEaSRrSBgwAnQ+ZN9oWc5ZD7K15McWMPTDxFmvLe1FKO8ralSJ+SFqv4A9Su8MbCInXMhMvb2rYxIVxFm7VntzumAN7btd4WEtxzJ518WorVOfY7R7OEG7PSMvjAXNzM7nm5rne40uWuqI2OegbYi8xtzxIQfnLZ3AWlZtaT68wpYvZgWTwU8OYS95M6WpfF5ik8dV5u9Ej6yB0lral7+FapypOHaWzUR42JEJD7RE9lcn9njBMG9lXiRyiMhC5E7dmCPa6P4letkYHTsGPISFdq1GK4FRT8lLF08yI0gBloVTfQtC6rGEIjC0uY+7ljDhNdGKVwbrenNPYOlsleVNrvrIpdn/ws+3U9ZvlXkOT7UFQdCbPoYGIrEQeS8HdxLiwL9e7Y5ZehCJjVSEfDpYq75GVS06bHMd9D1uFkrlU1upWX8UVtXGKg3xbteTGGG+ssolT5HhOW97O11keK2uSGEvcUKo13HEjRC9PN19WueWhxbtsT0l8z+p0VQdsDktEtz2gns6rMRGs4y5z9k2uwelVS/SLe11V2YEvlvJS3DP2KHQCHK/DFEG7pEn2I8VURpJOqzO7Js9wvbRZWFqP68L1AB0cBdRqnQFRk1VumNTuaq4MK7N0o79pe2OrRwbk7wztfCPkVjIYO1GXeR2vk/1utfY6Ra7sMGbLoeTSzIoZ2QmGZDAybLND7Y2xLhNBNQ736oRtG93YsAp1oNHoWjPx5XDGQK3r2O5MXE2YS8V4sgzt3mJi3KG2hGJ1nZ7j7qqjhSHENX8wT0IT2+g92NkVKu0VpzxCx96KJFOP1s5le7mFVuclyr27mLeVuBe1xM/PmqzuMFmprWVFq1afajbBICfbBtPQZlSMI54l4VE5H/ONYvA+nRSuLJa7I5/UHiGx+a4ZFGu4YdemuwSTXmhtYoBRx+Wv3lJyzyU8+qfB6SuPhzGJI6UrElKIeDLU2JITlehRs9v3uZlqkj80bpMfUEej2EqSQJh5jN7aUKDSGRZRQ+hX6z6NLh3eI7y1tfeXum8u11UwdCKXCFuuvcp9o4zjKEvLrIoMhOaclUHwnnU6ytotM/ztkJXk4Aijh1c1b536XMswPRWobRglm0thBKUb5bd9eKM2DTPCN5gbrdveGbLIs/pzAu+q9fqixSZDYsP6EnEaOGJ0Fn4uLOeAO61phrHtgIEoWCeN7hRFunL1u3Yg2TLfmdtppRP3w3Yc8nhL4dNm7efY1pGulw2ib/gLN4WldrfF24kzg9Cc8L15NxQfP0IMKPb+rKyhNArgO+wfp+FwExjdPqo9dhbb60EuMwqjbldLXcHxsUEduh5O5HDZ3JX+Btpyc9yNh97J6gq7JsyIt1cvig8wLt830lqe+GwCx8LjhUqGMbjzbpHbIovvS2JX4ytte5UVIxA869AUZ5wQ/Rt+lAbcGi1KzA9D50p2ZPaFgAEMUkldJ06Zg+iELWdH2er3sLF26CPuXHfqcuMicHLxg1jWW4VkBzJGiJO30nLYTLP7LTF3y5Rpeh7bSI7Nw0gynP1uHZiIBVo8J/v5BOCFUukQCH03HSdEhKy9bfXb7VbggzO4PrZRUb0hti7RrgbsXuRTxiy13XTyxXXf0ySWOivHbYNEWmJ2cUZJlEKiNoO0btp4AHuLU6iEwQinO4ZTUcTXzBVZCOa1cxqr4+4hv71uZP6sbtyOPYXYQHk7iIpwTLGWI3I+bdM2hYsIjqfUXl/Uc3F0xwmGoBuy5yTO24yxXeNsLCLhIUyOLkKwy8Ah1GOYnSlXFFVvNV3qfFXHmHk57YVpG9CS5J+05CbWgTHoQadSvci0g7Ocil3L1xW5tENyI1yZ2AldArpi9spo2pjfjnwFZgKSbDIxHvF9y4Z46sJ7cR+ARJtUmVmiTuqwr9TLHIZcgx+JdMnE6bg8hls2FQmZphSBUPRpNUxKzqYIHxwqlWxxTR1Gb12fTZ7RWjr0Ye9+2cRXdN9xh3xa9/hl8g80DuEBOHVD5pYZLlDSwhsE21iHo6AeC46KmaL3dGsbe6t9d8maU80gq5WdTcqSnHp13IvsViNqoemE3iNbN6EDISbsbFlUUb1aNkG7HY4F01Dn4bjVjciLcR1iO6FZKSsikcpd2LYBeZFsxtnvWpVTagdr+mlYKmRztvY9d2dLrO0ksYW8BJxJsywuWU864/R66aXZUrpt9GS8jCjBI+z9asijON7P0XVV1OKm2jBH+CJsiGXKmzRsUL010Pi59bOMNCaJ19jQE2POG11b4yz+UvbKeMbBnMeVwlTRuzYu1FRCViY5Lc09QlIRmwtl1LFp0xwqeURuWI4olCDCsKA10i0Q4W5odhrXs82tFqmpdOsUEcwx6kfLZ2tD0C9R72V2Fwqr3cQ7NCFgPm1s5aN/z+UlCHQejQk+SImc9ErJj+zyMMUQFwRr9O4gNVZzUsgko1GHAeMR0+C144gkATuREe+YeV1usSXR0FqNnhBj5RWwxHQuM3me0XdqI10MkqqjfahoDTfuT5ZwOrkjasoGErb6jo7o0iBYk2NZC0HgHjtFTbhlZOAJE8AnV3HvYLoP15LBXRGE6AAeiOhqE+IGN1xayOZRBXR37aCauusKRV/aIoE4jo7ujsUdJ/Dg2BGlGKhau++hZjBMsqVyT9vwHlTfxDy1sFtnLi20WGlRekZWWWIBIKD5qzK5dm3fBQc9IJf1bcseyUyq1aUDmYAqET3YXs8KMt7EROWGZrWaBjOjdT6Gc5s86nrWMuFATjfNnyT6QKwbwUzsKq1EZLPLQlulbUwo9bipaWR3JyfUNCEspQa2OR32k3Sha4ff3uAJxTU9SHzWxHenaDCqlh0Jiko5zpqqvWxodR2vIPFmF8c7C4jD7EkqLTGOJGgzH/EJddwAD+Fwv0W48zmylYM3RUvEgninHQySZKP12iLukjSUCX3KB+yIwbqrnZOVIBJ+qlC1z1kisYZWmLjic9izrOXZBfkQ+lUn9/cLDg53iLisj2qijlSWiJbdi3Q5Zq4tExFmBje1cWtnaWq3ItjubIkKnUsOqIPjas4uheMeID60xlWWddB4Oq7gK94UybI8ek129HOyTSx7V8l2fSLWF9pzuEjpecSAk75GcoqU6DyWKleslTW1A6jaT5nkLOPbqeladyg1ScGSZNpUo2rXueveVQXQX56tii2IwngFMNXSfawfLk1J0WdacLGD4JB1hkeBSm7LsV+Gyq1TE5w8TUxW82rO3UvB9zk3ng73nbfZuHR0XAK2w+gdzEUnS8woD7uKW8TjYxwTz9POMYs0LJs7Z8GrCCv9Wx8jCoHvSk1UIOsuHnJtT2WiBJ3Olwtcj9Kpy1LTro4XbijhWKcd3YLVyL1oy8opSuW2vKeyrB0yrxZLlDrbYKLx+vjaD9SwhLZ80vFscjsKehDYVAXO/nhfVKw9TmIp6DYH91s99tNhOPJHWMVSPfH3y+6y9HU5LgGPgZ5Jc2wzTTUrb2CekbUg069hT/ljhVzRlXNlIONyc41hQgTfEeOwPO6gO3XpqxF3+3gVkeugpRElp9sCYiM9YA/7tUTclodjF00r8tpv0zjFGWElkRto2AngMDRxNLERsBZuezO/qeRVqf0zlEGoF3c0tDfkaEVQ6aS0QRXUWohrPTs4d8jvoxgtMG4QQwOvoHxQ6kk2IT7qhT0zVoKFHjL3zmvaHZZGO79XIbUt2KjUhwArfA6cgQED3diOoFX86DABL2+OmH7YrC0sUPjaNWEk4Je020prCV+lDtVfd2jqXrlDSYYiYWjXbZrTNmHRw+gUelxDdNyWCEiDuoIai7TVeOyjQu5ExcXW/RRuNoSh7A3xRmN7XBMP3XnihdXytj2QqZ05uuKrXBiKkY9NZEdB7AVXdiyKp60sYhHjeNauSHELEwrorhb1dSwG34pZo4ZEtwornOKCPIRGIzzGDMP8/e8vH1/mJxlvj5D+re+ozH+d/197SPD8e/7XR8iP5zihG3x+6Pr875nz88eX2k+BMc8nIE3WxW+PDP7x+cenf/Uoct56f37fY37EPbZfH6+1bjx/+fEfgjM/WPqH7W4XpPMDp3j+gsXTH2Db29NKYBL2Cr9iL7//P9abyJObKgAA -->
