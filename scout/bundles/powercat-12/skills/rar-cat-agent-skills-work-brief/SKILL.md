---
name: "rar-cat-agent-skills-work-brief"
description: "A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_brief", "rar_sha256": "a9152652d050b5930383b1bc7f219ebde4ba3d08fcb8aa9b6ca23466e8ba0f1b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.4.3", "author": "Allan De Castro", "tags": ["productivity", "automation", "teams", "email", "calendar", "briefing", "multilingual"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/work_brief`. The original RAPP
agent is preserved byte-for-byte in `work_brief_agent.py` and in the RCI capsule.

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

Work Brief — A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-brief/
  Upstream author: Allan De Castro
  Upstream version: 0.4.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_brief_agent.py` and embedded as the fenced Python below (sha256 a9152652d050b593…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_brief_agent.py` first:

```bash
python3 work_brief_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 work_brief_agent.py   # or on stdin
python3 work_brief_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/work_brief_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/work_brief_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/work_brief/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Work Brief — A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-brief/
  Upstream author: Allan De Castro
  Upstream version: 0.4.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_brief',
    "version": '2.4.3',
    "display_name": 'Work Brief',
    "description": 'A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.',
    "author": 'Allan De Castro',
    "tags": ['productivity', 'automation', 'teams', 'email', 'calendar', 'briefing', 'multilingual'],
    "category": 'productivity',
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
        "upstream_slug": 'work-brief',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/work-brief/',
        "upstream_version": '0.4.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8e7ed66b052a95fc',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WorkBrief(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkBrief'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(WorkBrief().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8V6abPi1rLlX6HP++Dyo+poREPduBENmtCAQEhIApfD1jwPaEASfv7vvQXnnLLvs293R3REUxVVAqVyZ67MXJmbzW8vTt/FVfPy9WWd5065YIMF47RdU718fvGD1muSukuqcr6/KKqmTMpo4TZJEC662OkWTeD47WKq+mZROEn+eeE5eVD6TvN54ZT+wgicov0MRINy0QV5/hBdDPOT80U1BIs6qOo8WLhBWDXBLLkYgiBbtJ3TdO0rsCIYnQJItC9ff/r580sCrl++/vbi5U4LPnqxqibbzPYASWB/BD6qJ+BRCd7XQQOUFuAjH9j79u5TG+Th58V//mc2OE3U/vj1W7l4e317mf8c+/JhRlcBHAIfeFQ7bpIn3fS6WOeDM7XA665vynbhADMbgMjr88nvmqp68c/53qfnIq9R0H369lIBE5wZzW8vPy6qBqzX9PP166yl/vTjaw4AaT79+F1P27tp4HWzMmD16y9v79/UAsHvokm4+EU/cMzbWk3gJXUAlP/Bv/n1NP1N3RskvzyFP1X158Vfa579+Sew95kRLtD712oBBuDJl9e0SspPb2s01S0ondILPv34d2q9OPCyPGm7/yO9Pz0VxyD1AFpvkPz4+RG+nxfLN98+dP79sjVImP8bT4D4+3IfQP2d7kdk/0V1npRB+xHLv1T3Vw8s/7n46W99+3cPfF6E317YIE9uIO/cPPi6+O2RIj/94H//8Ieffweq/7dqdFDi3kPDL4VTJmHQdr/88tMP7ePjH37+6Ye+BlkMyv2Xvsn/Sudf4fpY508Ivkl9+vOzYP1TmZXVUC4+amjxW1X/j+b314Xp5In//fP26+KPlTi/lovZifdFnxD8oRpbYOsfcPzx5XdAMyXwpvcetwF//Md/LHaJ11RtFXYL3at6wHx92SVFMBtvxEm7AH9n1mgCgGubAGDf5ED+zxGeLa7Cxa//03O6L04UlN2XNksAI0IDYLBfHpT66+vCACqqJomS0skXx/Xh8K18CM/q6yZog+YGKMmduuALqNwv88UiKRe/flfyy0P+tZ5+fTBw8iSzIyPORNb2efA6m2zNjPw00AOsH4yB1wNVeQX4exEmgG4/A1faKr/NnAwWfxi78BNAFV3VTA/dAIKvs7Jff/3Vddr4W/lkXmzxbBstBAQ+zFl8+QIcCPMkirtvZeDF1eKH337/YfFfi3/31EP5vMYB0P0bwMBCSd+rC1AwfQHEAPYgWoANHgD/9vsbjEBNGTQLEI4kTILnwyDhssB/x1Tfrr+gK+K994DWUjXd3OCS7nUhhosPe8Gi862Z8OOq7RZ+UIMmF5Te9OiC38oPJMuqW7Qgq9pw+rzo22dD+9VtnIeJBahcp/t1sWMOoL1UOfhnNvMhBB6uygTA/xHx5+dASfNDu9i8q3hdqHOKLWqnceq4cd7WCJ1nXEBbeX8cKHcWZTB8K+emGcxQPfL9CQ8QAsh4byH9Msd84VUFKG6/fV/7IePMTdB4NMPmW9m+5bLTzKHwALeDRaM+8WeG/8dbSrVx1ef+Az9g6azpLQr+W1SeOQhydvHo3YtvPQoj+OL/y4gxm7IWhCMnrA2OXXCqcTw/IfKqspuhfI5IYABYAAXPcvg+FLwX/jv/fSvzBMS7mf7xlHwA+ybz5JS+ATgc18eHfhBVANGs95F0cxI1zZyuzrfynWiBo4sHqwDcQYWCDJ4T533B+e67pTEow/n996b7CFLjz1CBxFrUvZuDoIdB4LuOlwGrZnjf8QcZGMxFNMSJF//JqwXQDgIN9C+AEQkoBUDGD+jUCrgJIhY2VfFdPJmHJGCF33vA2jhogteF9YhmD+YmNwCTziwDUPjhoWpRBABjYOIHwm3s1E9j5jR5M9B5i8Uf8X+79T1XH5bMxgOdju90AMlhZkk/GJ9x/bDyLVLA1GKursdDfw72m6eLP/aDf3wrHxZ+EDNIyHxupX+ABqRiU7SPBJ05pwW8UQRv6QPy4NE1X5+N79lZP2z5umDWxmL9JKhHh1h8Kt57z6NNnf4ck6+LuOvq9isEfYi9RkkX9+5rUkH/rd38oet8eVQZ9CedT/e/Lv5lN/Anmbdc/LqAX/FXeL6lJF4wJ9vb6+uiLz8q/tMfrt9i9YhF4H8G7DRTGciUOS3bOPAfw8Ax+B5MYE9VANqaMZ5A4/voEu8ioFVETRDNws+u0c7NZgB08NAN4P5WfgT8rRgAC5fR3OLa6g9F+miXIHzP6HywObhVdmBtf56YomDekuSzu23w8rXs8/zzS+kUwb9sRWZ2BukHgJo3K6AQwLDRJcHjndP7yYzWfP3nLdb+ceHkc61Ub8SXdO+oPSz1G2DGXFxRMhPy5wWwLurih/EP0pvbuQucaVvQHP3Z2m6qZ/OeW5V5uPmYfP67BY8aBeTiV1/nUv28mKdUQLnvA+fnxfsW4LE1K3uwu/ppHnZnn4Eo+O9D9mMH6QYvP/+FGW+z798b8cYfT5533LmzzC7+hU9AWxNce9DK/Nme7w5+X7d6Lvb7w87uuS/87eWdIt6i9DapAXFQi1/auZlByCsMFgTvn+kF7v27Ge5NFLAXmCyArEMjK5RYoT68gt0VjcEYhbmI65EhitCB6we462A+TIWeSzkO7RKeg2I4QQSU68Ah4gJ9z3z8ZW7Oybw86uMriqRRHwkDj3ApCoZ9mHQx2EcIj4Yx1HV81A28749moODefHr6MAP2MU4+cvLp2m8vLoEDyS3eiuvni4GWpkPaijvGNp0S4VlMaVGNjarnMAMuT+5oX/Q7oY9jqTSEE3l+lLXHkxZF+4Gp0uS6LwvxUAhhvQ8D2x70fH/MdgVabiuEX7sdRtLEwaMgf3UKExuCqG0KJWRQXgo9TSiuMhFHTbixH9N4l1P8zeFCSa8907vImd7DqGASwS12CzmDDU42KBodA1fZm3V0PMC4CGGZndD8rW8RRrLRgiFU3rtWSZBMnK5Pp5QbTUP0OahJXfWKcTq3qzEdbk1BnsxdZYv3mIwP65vA56Ugb5B2tPuDzwsSU5zuvFldbvfCD0c0X1HwRKX0rkJXxSrYQkta1yLFuPCZR5e7kaCm0zBCy7t0WUE7NauK8XThCkNM7lpdncuLDMMNpUwjImaktbqNTVlQEc5cFToJSJwVe7U/XRNlf8nLfKnFjSTxPLFKcf6SHJZK7uouwzaOzi6zzansVKrOY945nyehP6OUWSBYrWzk1tyq2ywUgujMtolBaDssKBvCR/3ifofVS3lgSw5yrkUAT6FreoSZdDk0UNMhTKTNASrWVuPchAus8zeXzijvJgqX/KZi2ZY0VfgkdndRKwBwdnzAYj0fNEdZ79Qld44g6rgUO2TKB4K4MJnBogA6H1WEqljRjMoq+x2mDDWlHIYI5Bx+seC+Oai5oTBqEKoRekfkNOSbOj6N29jf5HIrtf3KrC+74zmpEccKzb0N00uFJGT8rKIpJ2eeztkJu68OGLQeD77jD2dkW2c9tKKgsodIrLydGYQ7BHgOhSF98PQrWpzIlOblgQ04PeDahgmXY02ep2N7Tm1ec/QTvOaqHNMLUs2VYctPFR5ZfHG8H2qNvBjelrFECrGcGqlHR7iflrXssbIzHNT9DWqupNPfjG5JB6CxhOGhJ02KYXtv0IceN9tIZ+Q0PVe0h7CXRluVinm5azto5NftzeP5DUxMpzHL3FuJ2ce8ukTaJrNq7ayJ5Xg+KJLiHB2F3Qi3zED081IVw4g+CsRyw9NJ1nPOeqxi7bJuNvKOSayKDMyy7tdsA/sEcXdWtqzK2o4xdn52yagDQ9v6cZI7Uznq1cVmFW59biQSDCZhYwnIXh1hOtlFVkBL6rXadDv9ZmtXI7yocQixhlWE7iXdoMnVOFmmLsDbfaoKjRBAl7g4NucDlaPq2nW3JBet12YrYAVy9hBhlZ8NJhp1w2jIDkX29xWP6G3LTORartk9N50iC+7aY8251/F2HZGWWG2Sumf8C250wcotl4wmLr2Ns3cv46oZi6xHD74k5v7goLvDKGGBUJGCxBG3VI0za2klG3u1XYlnWY0PSclCVtLe+YRWMbzW8vK+XycHDmVLs2jL0ziEEeS7mLbmRfpamdIGZU/DVTNiOOsy2y09TJBJx0hqTarwDLO2vZK4CRFsFGpX9qyKYEIly6R3I7PqhE8Sct96O2FFS1EwbkbNPFR2yW+8U4g6aVWV5c20VIjYiF1tRXLKtvb1jg6VRtxzvr0mXKVefMf2pcjCTjvegX2uxvOBugSktbOpM7uieXHDZ3dLz44Tp5S7oNKvHG0uI8SvI+eUmusjzZyo464slcvFYibCxJUCp9GGvw0RmsRDdUQw2rpAF4na6SF6C2qMuVJbH7GF7NI37O7G2pS8hpZJEJO8lEFZmJeSkzHT9iq0qX8HTTJuzaY57wUR6Wv+xOppVnvbJllxfJzIy2NzVetCOu2NlUI4S4aXxUMuwVLoRGDyXFK7YNIOBaTU67VWS0FucGelG5q20fH7Tff5PrpdaJqOd4eVxzdccrHR6NheQ8zuu1vSpZmY5PqVllDY7JycMRmeO1iyW0J9mC032dmO745zMHxYhDgLcGYUJm60NHOe2WkJSUlwTtb2LuSItNIc9IAKJw/Gux3QJ1p7IjaPpW6oeRqv1sZG4FcbdT0WF4eU92ImFrqUiVlip2a296f4dqZjojnh9WG7LPW72WFdOU6rOEjDejywlWftzHpLDUJcyTTcRoeoEdBiVxf6an/KJ71eu+HmbNDZ7XQ4bzeGP+WEMEJOFG9ZveU5x9wM51a+B+dAt3cp3ymYkcawQVslWlQ5RDs3O4OJcFJXy16bwqGJKkguz+s0Uuo+NVnzOEkBUWh9ryiWdEskbspa0256RKkPxxPi5Pvrmp/Moll7q02zuuwYYX80xmFijvImFBj5cM62hqsNRWiPh3s4wbrluPHYlqnS+3zeepJ2CChZ3uHcfUfhPAB96ceb6gz5xzvn6a6boaIC+nFh5Irfs5rnXM1MO2GdHslXd602NDyahTT2RtIYmRIPOCanXeyl/L5bZ1ulDI6r4o5lGjeMdsDXK2UpdWBeZ0JOOOz3OO0f99fbZgNtDkPGxEY9EeOuQnynoohJEm7jpZUpv/Q4lCeSCc+PrncRJKvD10WGNKdSrTe5AqGxqDGqVvSpjXvdVYzc07hL766knYTj2rkVMI64R/7KM8yB9PyUQvn6iPa2127znmRUXMQj3ttNhaPa/tY+NPcjIxoEUzAHukS32GY/yVudkqOSloZI1flrUJJgzAu2Lh6SieCOF9km9NpJD5hhE5KqjIqnBRkciT6rTdw+lPMr1S0H0w+H1CwUJNFbc7V3z2xKWlGQLnXhtnHI7Q4pyn2n1XZ6zfSzA59PoLhyiZUKvOonS43hyrGtXOCSHKmDKl+1e5niXHtKswSMeg4dcdu1P+qDIRkVNtQw03JRQMHoytb4YrP2EHFKjMCoeHivyUKmyvpW5eVr4m4lQmJGPLWMde6fGTHuVpe+IupM5ZdlpId4LmTcVaRUweXUtYgkceZMle9ZGBZvXO9uVjcxghm9OgzXC4rmJyf1Ao2oEURhbUWQicMZQbC8UVONpTd6ndNnYWPs2uN10HeX3jzXthTyvbNGvbVS3/vq7u9C4cjcTnYRrFeWSCuSmxmdiMPtjimHrc+IOl1JiAyAO5nWbmlalrU8e7dTZ3PbpLeEjYwMIU46CLBo5acMMWCx6q6PlK9YpXys49G/86Pka3cBN26C3/faHaQuZS4PBeBrmDXibNOfIgI6ZjF5LaLTFo+1K3cRxXNnS7RumWclRY5pgQR1W6Fx3wpBcArLFWu7EcOesnutk64QnMyjP9SNT/pr9nRyRV+g3D1uXse1X+280waXNHNSzqu9pOSpLh9ML4Fjnjy6N4eipPa6z5vjYRNcuSUuZ2eLLu5iyQg2dgp7nrxeYbSBsvXOKJDJtvyIyAJGw65iYl7sS+jTdqYM2iTXVE2bFWoRPWZFWLQxidPRsWLNOttXhUdKFEv768aXsCO+EqJpQ1wjvOcdXZGMMpDwyjywkHZKhFHXTDjX9hYceIGOQOLK1DEGkffqvUUL83IRr23WBZFzv3gg+1OSuZHHS1fBSMmTG4WWxWt1jNvz9by3fXl9lsCuE+a3puq3nCMXUdnLnrnf2yKyWS4PO2NYlr5rDf6RcRB1Go/3NePWgzAhRRMqpoIQsXVeav4VIbDSry3fTJBcKDHfoVdgwzryNGonELkz8oNZAL5HVtBWlk9rVb6wbXDDTE6ucCo9n0MS9taGtzlrrSuGx8Ft3JN1y8uhIa9xXSaTwlo4dtbu9Wm9yXPv3pwLU6ZwiHJGIki0krMaWpqWqIAfiI0WUfQWMQqQgjudHBwKZ5t1ovQUGm1okAgFlp5iC1XwYCPBWrcSLvfAk1ZE2u5X8qaY1kYNQTlMyNZQ9uVewYnutCfPZi0Z1/E69Ui9Eu90h5y57T0se/NAWPp6GW+XsXKO6G3r0UhVSGeOK1kHHaLdbgsfsli+8iRMMVThLctSL0arJT2MjM5XRJN5hUT6liYZ1o6TrUN6XY3l8n538U4tSouFa0PoXTO6lcvS7WbleQGvZBxGGz10W5JOM53HUwL13J6jSIfoODZgVdjrUtNz4mC/6vloZ/nU6MB9Ce0syp1wh75Nq+sWgR02dw7wSqH9AzGieJqxmd+fx1g4R0kAscMeg/RuBfvYXTS0080GQ7wglgrT9cqu2WLdTRlwVa58kyzXU6g6KMmlPdSPV2zaXexBpjY+SndjmIgQP/qVjcdn8pyEx7N7MtqQ2RssZAhuBFlrnGPFMQ5C3hcFQrqk1xV10W4tEhGilLg9ySkby0kj1h1168ai6yKMkVrZqre9aK/3uaIjIXzOBjwnoC6cpsu+NPBd1G4osTG9kUKIU6PcwW4EtYaY0i6lqGHlydtmYIyUQ7aKqWuzpcjKaRIY9Ur3NvHhWOsKBdmy4uYO2C1pyZ1zg7TdKmC/L5Iwj3foSXXKKPJ3uuiJzUQaoO6QhFIH2q3QPsB2AmnVrL7dLxXQEyTevUk3OFVNDN/vawOFErSEjrYqDfyduB38Cwwj7J6EYVelkPrgbM0Gu5hudje22wvSeNGAgC3u2UgIYn0kIFuM7ky7pjpIb462H9418hgdtUPkhpeSI5rK3Ekdzia2VF27EA0rQAYmFvM3YQ0L+N50t2OElr5M8KuDg9CrbXm77ZvgCBnJsEKGLXfvnCVprByLxlhu2xE8NZCKClv2mI9BJbhyuYNc4dZ3GASHwX1t0oEFVdZwgnOUjJO1FOyIcyTcmJPQbIlrx/qThgiIzifIVu98P+LbFA/3feAgke8fxUN9Bpsbc11HCMYFFytcZowU7i7MVeetnStvRNaTiNtSsqJxc6LzPUmkhHUK7xilSeWZYUc1pa82DFdwirKH9TEOA96Vz8Z4XMXMfQVDScqe7hK/v4QZHrt0b6pBkg0+PkrbaYUc262nLCu1hkuwLyO4ZdhRG91CdNQxkXR3g65NL/b8GkJhZrl2sZLv7STieKlh1ZuvxRScZbtzgCR7komxKcNyCdvYNAQowL0Yy4tVUD3TkoHYT3dqoNMj17uhFR/cNjuylnXbok2MuJa38rDMrFXKudp9cLvaqiyhGz9I01xWVhTbHPbV1hUN5sIy+J5dwvv4btyRUozKeNmybtvpntPejrkl1Z5TXS77lFZCPnRvnDlSYPhWC8+RoGLNX52y3DE33KYLRie7st6j9Qg7gcWfzZJqCa2CYnhodX5XYJmn9yTGixi+K2HlXLSKnPJlPDKORud2V93Caw2nDXRdWVusTBKZukD6pbPH+ygYlsV1Yolo+8vaQCIHLizrqJz6dNuREKiBA4ZBIsH38iQgYn9MEGkz9j2JnsA+ifMvbiY01+RmB6vOpq9NPJlDABK1KYL80NsreWdQQ7q9lU5Jl9r9uBWE2Ow2Meh2Nj561xZbpZATo1dFFiMckvmiC+7GZF6tmPZQXYeUlFWoUkeHo1DEu1U8wrZeHFK3iANOcrZeEB1Hbae3HbthFHbZ+jtNCNSJjM8w2BFB2mWtlZ6gDCTf9YciFfhLut0RsRtgBIvSUrlvLAPqNtGWFvZ5tb1vT5dRCzfX6tAc2HTfN2TsQHROIfmlU5GuoPAttAk1f6MrnLpqAp3tw3tJ1F3PH4Vh7U/HnXuPTv5IsQJDTIG6dFd+UPuah5xDC09dJSTcuL9DiiQSzopK7krn1z552OM7JAppocXYJd6V4bgPziZeQsWgNuPuFHLhjbyvx6ZY0gbYlVBLSKw5kSOM0h/c1WCz6lKFS4+17fokrq+b5YreE4a79rkdb2Caxuuuk6K4ulUxs7vtb5qWOPsM3sqrqQYjM4Ne5RRbyhIVczp6hfZRL+wpAjQsase3/FJwKPIWj9rlTLACvfQm3EcqSj6o+MnNt3DHBS62vmElnFN3TuzI2NY6jPOZPnLPvpBQ++Wq3CI0SbHlfZQ3BJnQoukvxRYVnFABoXJCyJwwdSQNXJRZ9Hq8o0hhNCO0HoJeYLqtqq3XL59f5uOQt0ONv/hhwfy98v+zr7ef30S/n1Y+DhMCx//6WOvrXy3+8+eXxkvA0s/v5du8j96+2v7Xb+W/fD/jmgWn5wH8fFI6du9HN50TzT8se3keNXTJLelm/95PnR4/I+vmE+b5tGM+fp4PON7On8HlQ/l8AvH5pejzLsnBde/ks5Fvh2Tz9/Wv+Cv28vv/AopZZuprJwAA -->
