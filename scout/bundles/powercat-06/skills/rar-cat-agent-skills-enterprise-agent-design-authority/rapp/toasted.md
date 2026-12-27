---
name: "rar-cat-agent-skills-enterprise-agent-design-authority"
description: "An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/enterprise_agent_design_authority", "rar_sha256": "981d0a7ef8a5b5887919c6d7e8d17c0f5135ad87b3e5a0fe6e0b731b07ab74c8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Faride Ilanda", "tags": ["assessment", "review", "architecture", "enterprise", "design_review", "copilot_studio"]}
---

Enterprise Agent Design Authority (EADA) — An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/
  Upstream author: Faride Ilanda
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `enterprise_agent_design_authority_agent.py` and embedded as the fenced Python below (sha256 981d0a7ef8a5b588…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `enterprise_agent_design_authority_agent.py` first:

```bash
python3 enterprise_agent_design_authority_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 enterprise_agent_design_authority_agent.py   # or on stdin
python3 enterprise_agent_design_authority_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/enterprise_agent_design_authority_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/enterprise_agent_design_authority_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/enterprise_agent_design_authority/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Enterprise Agent Design Authority (EADA) — An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/
  Upstream author: Faride Ilanda
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/enterprise_agent_design_authority',
    "version": '3.0.3',
    "display_name": 'Enterprise Agent Design Authority (EADA)',
    "description": 'An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.',
    "author": 'Faride Ilanda',
    "tags": ['assessment', 'review', 'architecture', 'enterprise', 'design_review', 'copilot_studio'],
    "category": 'analysis',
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
        "upstream_slug": 'enterprise-agent-design-authority',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2bf6cf323cd65ad1',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.375, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:review', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EnterpriseAgentDesignAuthority(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EnterpriseAgentDesignAuthority'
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
    print(EnterpriseAgentDesignAuthority().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/816WZOjyJbmX9HES2U1WQliESjbrtmwC4QAIRZBZVka+76ITYKy+9/HFRG5VHfd6W6zeRjiIQA/fvbz+XFcf77405i1/cvnF8Hv8yjeSJXfRP7Lx5coHsI+78a8bcAo3WziZoz7rs+HeAPG8rTZ9PGcx/dN0vt1fG/7cjNm/rjJ4qobNn4fZvkYh+OwCaa8ijZDHE59/HEzhH7lBxW4S9s57pu3eyB00/VtNIVPgb/1sR8tm1Me9u3QJuOGbbu8asfNZZyivN34KVBm+AS0jB9+3VXx8PL59z8+vuTg/uXzny9h5Q/g1Qv/XWX6OYN7VZt+tTgfFzAdGJsCum4Brxrw3MV90vY1eBXFyeb96cMQV8nHzb/9W3n3+3T49fOXZvN+fXl5/hlTA0yPN2PrD2McbUK/84O8AiI+bejq7i8DcNU49Q1wy2YY+7xJP73N/MGp7Tb/eI59eBPyKY3HD19eWqCC//TIl5dfN20P5PXT8/7Tk0v34ddPVXuP+w+//uAzTEEBvP5kBrT+9PX9+Z0tIPxBmiebrxedZ99l9XGYdzFg/pN9z+tN9Xd27y75+kb8oe0+bv6e89OefwB939IoAHz/ni3wAZj58qlo8+bDu4weJEbjN2H84dd/xTbM4rCs8mH8b/H9/Y1xBrIKeOvdJb9+fA3fHxvo3bbvPP+12A4kzP/EEkD+Tdx3R/0r3q+R/Q+sq7yJh++x/Ft2fzcB+sfm939p2/9twsdN8uWFi6scVOazMD9v/nxNkd9/iX68/OWPfwLW/yWbSzv14SuHr7Xf5Ek8jF+//v7L8Pr6lz9+/2XqQBbHfv116qu/4/l3fn2V8xcPvlN9+OtcIN9qyqa9N5vvNbT5s+3+V//PTxvbr/Lox/vh8+bnSnxe0OZpxDehby74qRoHoOtPfvz15Z8AexpgzRt8/RV6Nq/Ys3kDn8139Nl84GmO/nXzZUKRLb75/xJgn36mRdHgRdrkuQ2vmob7aWMCqAtboCywyv9uDoAFoF4+/IR+G/D0xMVvgf7SVHnQ+/3y72+USV7F32jenAcMiDYGbbzy90Gs+1e++fhpI42Ac9/nIM38L823jAKGbYCRwzO8VRuWYPrYfhf4HP2maeYP2fP5B7oA94ZtHz1d86UBA1NQ5eEmieMo8MOnr59O+hafpm3iTZts7lkeZn+x6hm3fnny3wAlchAPkHWvrlNbYGaTgvi19Q/y/LkavIUCaJvFffxp4zzjCgAAxDIGkP6kAV745ZXVpo6Bj4GK3z08ZH73pswzJ94V9L9ly0/+fx8CwXwmLpD2qslTecDTj/wRePIOQtBE8eMtrt+1fI8UYFqDOLzF6K/Bfrd083Pi//uX5lXD1/zZvCZD9ZqMP7lmA7K8Hl4TElRzOWyyto7f0wfkwSs8fHqr8DcI+a7L5w1Lm+/ldCnzqho2H+pvKfxaj9ZfY/J5k41jN3yG4e9kn9J8zKbgU97CoT/+9qrob8MrM/j93486fB9+q8bfvpsP/0XU2+vPm780UH+heE/Qz5vtJ+QT8hxS8jB+ZuD79XkzNYAoT3IQow8/3b8H8DVAcfRx08Rg6Jk+z1wdsjh6hUIj/hFhoE1bA5B6On7ZBMvmrYsb4G8kX/007eP0Sfz1vcy7BaR1/MYbxOBL8z0L3iskzECfFA8AW9qfKvcZwWdM30IGQt00AEEGMNSMQHb0XC/S+NmlVU9zh/jlczNV1ceXBsDZf6c76/wn8AGi4dnUgZIB+Dvm8esTsAoM5P7z/q+tqvZ641dvCT2Mz3D0r7DwXiB++sxoAB1g8W0ApDxbqCeyvjVxoPHzp2p8qj0u3VPPt47tifHfF4D/LPW1goGMqP38LOSPm+di/XHzfd39uPnWCb22rc0Emszfn2v+005ACv59p/3efQfxyx9/o8Z7C/AvlMifIPKEnTdzf2SR/xa2zh8BEFqGAlRqw6l+VhMovmEBvWv9N2YDgX18m3IAzU+Vf/jgh2rtmz7/fDVlfOug/3z5hjHvwXuSvKkJivm3IWynEQYFAQSC57dUBGP/+z9V5Y9yfCP6+laOX/2fMuXJAaAiSuwAiz21jRCfjBPKJwKCosj9dh/uIjKmoi0ZIgmxxQg/osgAiwkfSeJdjAQktg0Q0g9IPKQAv7eU/hq2dZ0/tUIjnAB80GibxOEuoCgEiRDAAIm2u3CPYGjgR2gQhz+mlqBm3019M+3px66Ph7ifn4788+Xd4j9fgh0OKA/4INFvFwtDth84cPHor1BfUY8KLtOb53TrhfRp9UaOWwFtIpNWi8NgujorRGdDCyTXWs7reds6VybZ8wkqwBd7v3ZNdluKYEJrRjhEWS/aCzEsHgUfQ4Ja2xN80BP4HumQnCcNPlF5jlvXhjiqe94AEx26oarG52fBk/VM7drBmEpIsWF+cesl1wzPvCOwup/L0mwmlzxbMMRxuOmh08O8D+PpZqldOa4tIu+kWbYex/JkeIae8Ss6qnirhLFqXFiTvaBRQBqX+3S+nVZNgvb36xUtPfma3wX/tMVKJJU77mGIj4pSsWp/QC3hEM+P897gby55epzgq4In0M4U5AFa0at5TNe4W5womfUip6BKXMwiyTnGNnKj40rsZNaVnyeUkLmksERdOE8JwaTyhDQMPMza3GIPs9fvbePcPO8Sl6X7KDo/mUqUQvHbPpdDRBwqcofPUZeUCtk4tNcaV9GXi2ARZjviQ/YGnQM73j/846M5sax6x2GLFGXoFDhrt6XEUwFn65IMtqkLxs5aD0a9JbREseSm1armSDekYwU7rIC3g4IQFyqIu3nptjXoCajj7rq/aNiqayAhttRdwM3IixWXVdfBvoo4hxHX7CwSQ7bnDnOVQzDBIUbTdTJkIDjvTgk1UYPuDrecLBAJOQ3t4vZhfW/0PYbNuHkN7NswYJVeSmRLxays8LsT5Uz1aEo+gfAWqMQLWVlV++DzY2N33j72GnwPycEi4z3TgN6xClO9zw9arzcNJ3VwlrMTGtdXHdYxSmymUDXzYc2L2rOCR3HCO8K33IfWoXCNw4IOg3xaBd0Qt6h7RjVUydUtvxvGaLld/W7GBQRPbnrOHeo2RVDrdmeJib3lGmOI0rlm9LvPHIXwoVdoMyJtsy901kDPO84d0mKvlAY7eORgJW3JNnKFNXiN+obJ08Qqzfc8215iXGdmdZ77EoedAMKTS6TpGHqnnCQ57QxJcm6oQNu8RHOByxelXIVg/v6+pSyct+swX7BDeDb4ypyvZMg0uJfS+oXd54czjCuCRGi21wuSholiJRu+gTOCZtE3QxxpoXCrgRc52OBavpO4nuqrnYh2xN3HDQzmaCW8lVZF+0Zcavll5XSWck62IaneMbsMHsZxx/bhn68P6aZOpW9f0qN6w/alAiNNfSkkXlBgta1Oao0dE/96Pan9LnDjQkZyZF8yyEEr1FPvcJChElxI3TQZMVDtDl94hZ57epzE9HRbveX0uJ1bgb4N5aJnLdpByb2JpOWxHgd6Kk+uebQmYx1Y1eYiJ9k7YtNcaY1xcPncjCraj1MiSZyttsVpdxf6x8DnqB4+jC3JHVIpm00rTK6ihTH54xIkR+M8U9xEHwXxXj9YG+6Zi5cHycotxKhktf0Qs8CYBhcn93O8E8TJ6SwaSjVew+md+uhrLGw4n+l78ZKsg3m1yjjj6/AR5U5Ab+/3taSV65zOlObtBRb4bI5muW15dydvGRU6iR0s+9DdMc62h5ulwN6dCvWzu85k4U29dRarR5eKbp3DMNvNUM4SvtjKuLA8Rzq3sRf7B5K7y22Khvb4qMXD9qJFaE2nnRwe7/r9wszexcYLfdtiloGUZq3cj0P9iKTCb3dwpqdH8n6VPWKyl2O0k6D7YUQ5nWFyQZDdPcH6w5pdayq/ogmtNvdoTmXDKVqDy/uSMK6DPvVUU7r1ZXEg1CEeBz2b5Nvci2JEClR5luOdc9PO9Q1LFQFuqLFPicg+i6l6GahriFvnU58EyC2SbHZUkr1FdgqaEHGTpZUN8qz28fA00xnU7rbX+XJe3AXrZqlie8rmU/YmWvExUkx6PVewWu+30K2RUmXv+H1ZVUZkCzi9nG+GETJQPBH7i8sjjKepdDa4TTbvajOfcRW5JtjBne/3gjkEkICcEalbUUNbtll8QpktsWY5FzcBPXosnzm9fdyitSRYhMarK8NZpnJU3KX3T0yy8IuImQaRsg1HXDDN4SP7ZrVNA58zr7dIaMU96zJnI0qJDK4ptEblRLo/U4eLHxsH17FNU6zXzq0Vn1AQWVLQdcYt1cNVNEB6tWTZe1ASR9a31HplxU4lmXxVogdpp2qKJJGvqZmyDcF6HwQMtE9km9dJVF0VCqMr6ihp9i6H70crHDG5hdxWdEihzR7U9VqaAXEx6CI2yirJbxZWzWeawUnQR7HWYjP8nT+fHG5/UAocNfj8EbaC7krTKTejqAtYfJ9YuLfIDuPJw+GwTHrSpyfc4h5F1U3SclEPssncx7AwtWjqXbpPnNxTrb2DbHt76Gpb62dC9qcgiMmulujQYbVLpZ6hI1uEU7lU+MmrsZGVQe/TGgcOwClNy40u7buS109Mw0q+PFVaFiXIRdUaSdyx24uTrxSd1SdBmqOtk5vZLXJbaFll7SbGp+OQS4LRD9aFE3YHqnCX4xYDQWnki+XvH7oXQIjBJsaNcZAbzFWQzXPHokVRJqWXSO8u/GRxGnxxdTQ1VMr3hn292oq2XcigSk6ZO7e8dqSTTJS6wIYvwZGE+LTgdaRHpN0oaui5s5R6cgmHMZz+5EtC2flXYhfN/XonMWGislZVHhZ8YaRLNlv+dVd0Tn5gyls6McW07vBK6i6o7imLfKJ3hXhgRvNSBxoO1huHftq3WrZC6tsD5/QH64TWnsRfL0c9RrtTey4Vnha6Y2GNp8DTKHwrS/6uBIDdrTfEJowQD9BqKrcHmjKVkJqPPuvhtBDNSLcixZluFlbbg8XQPAj6jb6uj9LEuAsqlwaHIs4QnYSzfIOJQ3YUjw6/W9rxcti2DPLwLaSsPRSWq3uauN7KHP2LwUcnPk7OmqRxEiS3xoRHjLbctXofhVHIIYuI7Jwz4y5OTlcVl5lbz9ga4+IEqVXBVDaMsMkvOi+Fg3ah1Ee2VS9TJBbXbX3pIIvJbc4sZ850MdAJnSPMQu8Dp2a+qZEO1HWBUAnG4BCEhlbi2UIjsNaoV+O0Z4y0FExIlk/4LVUuY3WkamRhq70YQgsfSymfX4wZL4o6KkREZ3SIOTrNdDDQqNxHVFGcDcS4EXm8JicHdRKlY+sLkXlRcBKOQ4Kb/mUZtqFxRMJgjxKoad9Mll5q/6TACZnD7jmfWNoxhoj3yv3Bnsl7apReQCf+PHbrepKhrIuYzNIZPEK5hcJuLu9BmeYko2hBkCI+Cnf7oCF+FyiRIq5m7iBSnHR8do2iNimaWxH2EVOyCz7kAjtbdN+yUN+PWn6X5Di7XemSWfVBECAxpM/d0N/J06LWD/OWqC3nJiReXBjmnM+ZJg2jcCSSy0K39dGSzI6uap3H7+aZd1ywazzyNzzT8FXcHku+4Miw1e7W4eYCJI3Lh9svPsT0DRupydm4CsokUZipGA/mwJ5aiWG80w2Oynh3bpeAPBTOo7wuGW6G4lwdsxbKKiGVoPNou4+2sO6DhaHbYAkJ6azFQSRFAqc7Jp8CpNMflTVCWklCp+iKCxen8wY+nR7lcTaxilXM4y2RJ9vIPN087fRAIDRFnJa5SY1aXeNnKaZ4DnGPCLuIHMdP0JHT7pWUZB6LKXq9ahPyoLP+Fg/R2cP6M833QZieJC8ISyVfu76actbmF+ZaukKV1sR+wbgabTUuyO/mLr+hDzlUMTXMUKS3MXtpyY6dyKMizADJREJwbcOxToOKq/GxPER4fYKjwAE9M2EiXlEm+o0MwwM7rCqEXXjOE7dxLkPYtUl2KHrdJ6NNTVOhBo2zbdxJjcA6UhzPslpv3dUi0cYpp/017Kf9xT9IFKPyXk6Qse3fDnc4OK5UgARdmaouMjC0QzjWfLO8pRfO9YlsY5FgdQaDbdyuJbAdwPdjPUUZdBUPN8vPJ1nHbrC8HpFez8/4fr3SQxx2YyT6acC4qMdhVik8Ukicp3GvMAyKkwsVMlsmJqcCJ448D8NmEMocWFTMRqVg1D8UA4KcpYO7czHf2p5Qany4A0fq11RVd8IiOsUKZbLkxTIS3x0FEdc2PmybTG99XTrIJ3J2qAHsO1c+KLaFWdIUFB6C1LV95ZxfEXLHPYY2eoiXM/tAicScj3xIr2HnjdD5VM9zQqgWpoLlSdLv+T088pprwlC0BRdJXM4iRFncqWUb3Tzb+EzuyFteUdaNw0jcsPEB2pGz9tBlJlgPfd1O4nwti2NGRU5LOgUhszDoeV0yyVJsYkj8kYpumscwd2dQOBw9JMJW2gT75sBfMTEv+Qdq+2HtOXPjhdcM8bc40l61Q809mmBYdA8i2Rv8KI7xY0HMlSAIFhb6MLiimVIcijGTt2xI8O7MlHGVajvaymz3jHCaSFiWPvfPj2xraWQaxKDXTo7KcLKZtEkfLU9QmFouQkbv8P7iaEEcnrXDcMOilpSJPjcUjAjhA+ghpus8wQG3NUI7Z5qxntWlxwx3qalDzduXFXLcA1g8EAuzhQL2yqP98BvFU1f8iFIxIpTSlQi8qm+yaZkevB4zA6afLxxPItUw1KXgHcIhHlg3kpTVZ06XqMpx7Y5dz+NQ7f397r5cUym0fKw5i1NKiaBgIvd6DqHmIWzl224/wrZ9kPf5yt70rR8a1onsTWa2i2u4bSNRGbfOZNpaciD9ceE4S2O3haZ0N+bab4c8OV3u3KJM2VTmO2SXIQWdpwlswEbhIjcp1h+4VPGaadp1gN3d1JtsMjvoLIvstuoY6I/Umec82Hqq/8Anfb3NM9gFNUl+X+9QExVXbCf1Pjb6XrqOc9DFmOMvKMwint/1w84L9kOZBOSe1OcDvJ3gI9QuUIkIy85/2EsV4UuX0z4lX/xH3LGoilL7MrAlR7ai4/bh0KmmQwOI2cNicJsvoWYnEOaZOLETvq7HdV4sqaKWUpGlyl2GDim29+aG4Z3P8YKJWqR+07vIgHUZT83TvTzkwSFwZjkzugbi47RnIep2t+5zWpjHQ7F2e0Fk+/oihmUimQyGTr0/HmR+XfOLXq3HwtUGE+rUYlsPIwI2MoOvKLbgebMjXIK1h90bWSiYS8MR3RTMkSJ5HnfOUGm6ZEbuWvUw3PcFF9bGYbIH9lhAEIQrIsnXSGDbUOeXlCZO5MRPa4Hf95x9mHrTyfSLVWWK7cyHffuofP/kgdYhumlDoFyhq543qnR05DA2i/qo4DDXc04rmkoRRjCLa0x8RdPVJJESHxqwlTEDsBMLd7sxc5xjd3J6l2CLfXDlEnU+2AaSzf22Dnc8tZ55ayy2DQMhHWPAZCw10P4U3sitciwpfo3Fq2Q1CO5ON7mT2n2Axo4zDTMeHTRPKOotqqncUQPCuZnkHM1edeY6muuAZYJwSnbJKFSEfjB5T/DcFEkTmybLTLGYwPG9jprZ2zHBZtiDWpbaI2pS704kfqiOU5YicrYfJ+V2nWRBjOSgFoMeSa4OOa4hqrarjCfCadwShwU0TVQkHmM8ytertrbXqsott10V9S6dqou6E/vWqjExWc86ZniV0Bzwc1gtmK+Bxq499Q7kXOVj4sHpHvhLQXimOE1a6iMjEQzr9mHoF7AQi7qvppbQxlJGe9tirOm+q658QJT9joL7lClVdry7IzeEKK45kdulQ0bLxd4t5UMPH07+6KnTlqB1xN3VZXjaGo3wwA83fpmpWSJ3YSz05Ha7N+0Ra0KURJeEqh4aQpxGGst7wmNJeEjWm1uWfECzmKef55g5Y81dc4P52KL7oVLv5dbYO9kYZPoAwwalIolnLML+qpeON/eqMnoezOwGJW5tCI+vKij3mY06PZ+1gEGT090YbHi/a1kRMW3PtWfpvoNcSJRiEipIRnWVvWQdYgKjbfRSsfQxDabEnHj0fjA4xtpbPGQKEdiiHtFKBa2tPjv95ZzHGl7BR4Id27qjkZsG0tQyCVbqZnuyk/BkE4h0hGFX8dVQvxLXZJ/rlxWpVYLyxjuhxDs7DpZWZ5XOl+DrRCSgR7+u2jnHYsFgt+EFOe6YMcN95U6SdZxcsQoXdBppD/2kIJyz4vnqenI4VeGjg/fYFXmcMAJl90wLwL2wsCsVM4n2MK0adHQ0Tf/j5ePL8xji/Qzov/y4//b6U/f8yv//7gv/28f4bwfBrycxsR99fpX1+X+g0x8fX/owBxq9HWQM1ZS+f/T/j8cYv/2Xp4rP+a9nMF9fj6wf47fjstFPn79vevEHsCIOz/Oa54nH6+EOuPn+O4Cpj19Plr6JeTtFeir+nTZ8O+X/Orye8j+1fz+aBEpjn5BP2Ms//w90NOZREiYAAA== -->
