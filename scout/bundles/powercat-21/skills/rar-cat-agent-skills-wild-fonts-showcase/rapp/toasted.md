---
name: "rar-cat-agent-skills-wild-fonts-showcase"
description: "Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wild_fonts_showcase", "rar_sha256": "8737180f5c0c696bcb4e3f31ccf440c51660d733a95aed4b7202f6b95b57d20d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Adi Leibowitz", "tags": ["pdf", "typography", "design", "fonts"]}
---

Wild Fonts Showcase — Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wild-fonts-showcase/
  Upstream author: Adi Leibowitz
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wild_fonts_showcase_agent.py` and embedded as the fenced Python below (sha256 8737180f5c0c696b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wild_fonts_showcase_agent.py` first:

```bash
python3 wild_fonts_showcase_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wild_fonts_showcase_agent.py   # or on stdin
python3 wild_fonts_showcase_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/wild_fonts_showcase_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wild_fonts_showcase_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/wild_fonts_showcase/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Wild Fonts Showcase — Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wild-fonts-showcase/
  Upstream author: Adi Leibowitz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/wild_fonts_showcase',
    "version": '3.0.1',
    "display_name": 'Wild Fonts Showcase',
    "description": 'Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.',
    "author": 'Adi Leibowitz',
    "tags": ['pdf', 'typography', 'design', 'fonts'],
    "category": 'creative',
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
        "upstream_slug": 'wild-fonts-showcase',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/wild-fonts-showcase/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7233f4b22a3552ac',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.667, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class WildFontsShowcase(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WildFontsShowcase'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(WildFontsShowcase().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8V694/jxpfnv6LrXzxejodBjLP4AicxKDCIYqY8xoA5BzFThv/3K3X3zNi79u4ecMCpgW6R9erz8qtXVf37izcOadO9fH7ZhdlGijK/mbPh8fLxJYz6oMvaIWtqMHqI6qjzhmjj1ZuojIKhy4JNnE3RL62XRBuVEzZ9GwVZFdUbAJBu4mbsNv5Yh2UUbrTRz4qNkJVD1IHHuKmH/uOm6TZhM9dl44WbIY02WR2UYwjGwyj2xnLY9GkzB14ffQLiRItXtWXUv3z+9bePLxn4/vL595eg9Hrw6sXOylB4ourvU8CM0qsTMNSuQMEaPLdRFzddBV4B/M3704c+KuOPm3/7t2L2uqT/+fOXevP++fLy/NHG+lW4ofH6AcgWeK3nZ2U2rJ82u3L21n7TRcPY1f3G2/TALHXy6W3mD6Sm3fzrOfbhjcmnJBo+fHlp2qdFgXm/vPz8tMWXl258fv/0RGk//PypbOao+/DzD5x+9HNg+icYkPrT1/fnd1hA+IM0izdfdZVn33l1wDVtBMD/pN/z8yb6O9y7Sb6+EX9o2o+bv0d+6vMvIO9biPgA9+9hgQ3AzJdPeZPVH955dM0U1V4dRB9+/ifYII2Cosz64X+E++sbcBp5IbDWu0l+/vjqvt820Ltu3zH/mW0LAub/RhNA/o3dd0P9E/arZ/8DdJnVUf/dl38L93cToH9tfv1H3f6rCR838ZcXLipB0naeX0afN7+/hsivP4U/Xv702x8A+r+F0UF2B68IXyuvzuKoH75+/fWn/vX1T7/9+tPYgiiOvOrr2JV/h/l3dn3l8xcLvlN9+OtcwN+sixqUjs33HNr83rT/q/vj08byyiz88b7/vPlzJj4/0OapxDembyb4Uzb2QNY/2fHnlz9AuamBNmPwOvxebTav5Wbzrd5svowYguKb/7918mm73eGg8YedwXMbXjE099PGAHMCABXVw+at3IPqBcA7gJb1f6poG/D0ZPDNeV/qMvM7r1v//Y0yzsroG82bQcanmNpOe8X3gP+6V9xs+LQ5DQC56zIQOt6X+luUfARVEoRa/3RZ2QQFmD403xk+R79Jmnp9+nz+UTFAOARNFwLThl9qMDD65dO4URT6XlAAqQBE+M0RdVNHmybezGkWpH/RagPQu/WJvwFCZMCJwLivplMaoGadbOKuqX6QZ88KD6QIxwBImwLPfNrYqTdsQFL3Gz8CZfpJA6zw0yvUpoqAjYGI3y3cp177JkzTFd8E9ID7+iyp/2z/96HkPYjCN0mewgNML/QGYMn5GQBhtLz59buU754ColbAD28++quz3zXd/DmY//1L/SohiE1g8tdgKMtnHfiTaTYgGKv+afVnJSj6TdpU0Xv4gDh4TflPb1n7Vha+y/J5w+6Mze4VWy+ysuw3H6os6Jq+iYfXHDP/6pPPm3QY2v4zDH8n+5SALBn9T1kDB97wy6ugv/SvYPD7nxmk4y+vufLLt0yA/wL+ZofPm7+0OH+heA/Jzxv0E/IJeQ5JWRA9Y+7983kz1oAoizPglQ9/+v7usleXROHHTR2BoWfAPKOzT6PwtaBp0Q+fAmmaCpSap6nXjb9u3vqsHv5G8tVLki5KnsRfX/XtP7UrCOToDRtY/Uv93e/vORGkoNuJQLHomz/l6tNnTy++OQk4t64bUC7AUD0A3uGz6iev7VX5VBe0TZ/rsSw/vtReFf1DW9V6HRgEMdE/GzCQF6BwDln0+gRyF4gF4m94ffxrC3l5/eKVnzZH7ynxD9pvRvTHELQrHzdgLRyenchHkCJe+FwWPgJy0PJlzzLwFHdY26d8b/3Ws0J/L9//me9rroIiEzafnyn7Cg9+f181n1ze+pjXPrMeQYv463PFfioLSMGf77Tf+2I/evntb8R4X8D/QYjsWS6eBeYt86Pwb1QBIF10HzNQWJ9i/NDrB7vmjccfr+INbz3t7y/fKsS7V54kb6xBKv7SB804wCC4AUPw/BZWYOx//6eceibT19dk+tr/cPpzDqhiGEGCSTS1pVAaiYkACUiG9AMfj7bxFg2CGMeRgEBJEgmp7dZjCC8KcZ/CECwmfYbwCSrEkBDgvQXkV+DUKnvKgYU4QVMMFqJxFJA+TSNIiFD+FglRMmCQLeZ7IeZHwY+pBci4d+XelHlaru2iPuqmp+l+f3nX8fcXn8QB5RHvT7u3DwtDlkc5kr9KRyYnI9c9QleDz0/eGt/EqSFtD4PxrIs7vl3x7l725ySV91q9v55djmU9xDLvHMHXj7NahDKcFOSuoFbPai9n3dauM8KoRhy3CDOvMH+EKRKF5xNNqA+a4JtA6SxLV7MGwdw7mp/jvY+lx1XPHMER9TPfDcozQSlcJ9Ca70P5rD5gXzgXKG6PO16N8zzWj1EXmJDkXLR7uCRjbjji/VQ3RSrUcnsiD6f7TRJrJri1io1n17aUPdDkFWtfGiK/yniES7O6GIBFkoS+bFH5VtOya1qqi+UdtsDqkxKeoagiIDEzRAW7jXGK0w6uF3vPb/q8Oq8BHZ0vnjtRVkFCkKoUzUELfN5zxIy9Ds2pvt1vi43XTFoFYTbkrkNtKyhxuU5ROjXsD5aU+6U4cK2ukw+fd73VSG3IrSnhnCnQEVqKyuVsk+bo24hUigC1aHogdm0etLm/7icrLAL2vlx9NFqWm7jUMssqDQ2blPpAYNm4qFNBlrItqzTs3qFb0UJKM5rUElQFRuqkqWUocT1zw6LPVvzAz1Zr2ufVVaMbLBEtb8RnGszrjxQbavXcaH51TYe+cSc2hrPhnKyIvXMDmqWNCdrNuWxxUt+JxU7tSWiKk8Qoc7O70nvIOtW2VeMBxB+vERerdkwR+l1icG08ydlx8GVEDu51aVHiTdBPE7/w1YHcyk0lH/hxMdex244VCDFYsGdsGgReKgJvL+/3tXmEoUTh4xtEG6SqnnS1m2BVoLdwAM01l3FaeXG4nMt8GOQjnHVma0rJKFR7825VB41c9mkoKtXheuwpxfRd42SR2XYeTgrF88eZFFu5SRMzFMiRkSy8gRSWiDPjGMi7HYYUBr/yJwLjA61OY8+w+2aWTL8YaelhDBisOhTNwDFHlk7OYDNcw0swI4V8SoZIkPiDM+oUxp+3Pr9jynMZkG0V4xmtO5Vermcf7On2ggvFBFESbcvuPNO1Dnpe7OwMCfh7+xBOdc5fZt1+HGVl18rRTtw6p314vXfJPsydXbbuskdiPyx50jCkUzktE+GeWhneLeWkaCP5hOQYZ6+y+ghS23ButmjlIn3LyUMQJHvWs4XwhNIgb5Xbg2aLSWZW078nZx8fzCHpB6jCBGY9hzdirJCDS0Yn9LEqa7on/ZFVr8e1cHndPHSCHvj3XA5zKNvZ+yvG+avYK97DXXviXkCG3Z1Hfm5ISB/6bQvdHM44aNbpjKQG762FQl62e6w1GE8dHP+iWPtFZ4AbqO4Sxr2hnR6FtM9DVQ1dGXN3s0+qLlWx9jJQLLufPDqXbfZCKJVo+K3FsfB86U8uL6/8CB0uwyqstKoiIGbrde9cpMOBQSsxqBwtMHKVCdG5VyzGzu1aQ2dBHsa2XSx59saqOw+Z52aMcsrgUOxQkcfOsLdbQLUr8puBn+pIVaIU7xIiphTtVia5QHTRQQ2gYoHcImj01hUfcxHt+cvDDI88TRMWjnhNYePlmk5uuDJ2hB1Z5xCfdMa8nsVL5whbzT2PDnext1vzdlsNFrWoydtp0Pkklbq7uxjDKGowr0c9TqYw76BJf+hamdN5N6knXOIySaQJXxSXi6VPe3Z7HLeuAvGHk3g2F8Pk7luZpeHUgB6kZuP2tkGCMicOPnFZZJqg9kjJ2MDVQ1/mY0k41512H9K17RQ9rhxk7EvrZLuipu4xySKRc3TwV/p4cLQov1oNJsatFcwkdlNjpm5aBKLhKk9v/WEms05h1iuWyrREiXcdOiJtpkd2anlIt4MOYPV4RATUUcio2JXYFungRZbgc4sl7Q8Zl4wVAT8sgpn1sp7xgTjOW2Y3LFan9CeVasRjcvM8doBYReaUvLQ96qwtCDkEe/rR7QT2jM2SbeyHM2YWRrQkmlXJ626cTrfmbstdgJo61+9ZPjgpwy0QzpXsreWY2NPkBK5aH+GzbtyGbTgtuoY9jscyPaaz3HGqd/awXbOCvSxkVSaq3QzMXlp8EsXzDrliEYcfKbAyWTMx8m5ntYWF4UrWFDF3q7pTcOB2fX0/FjZT+EoLkbooasctyijVgwkYxyBg8UbBOAjM26URtoK+a1GXr9i7HnZaLeJRanSpduKXQ1hhJ5AaklurFnOPT0xrGHePbU9dfw/E/WIpsEhcb7WMy4aaT2ei26/zTl8GXWqHATfUjizKiA0zW/fTpa/zdEzLaixc5zho5Vm4LNciCsQTzGthCtYKmMyaq/U43pjU8vEj/ghu0h29e20jeKcYamHrcXa6IUIj0g0MBd/2dIOcWSoYD1lLBQ6NMPaluvgX+rGeqlhpulwJ8KrUkoHzJRmR6CvC4C03o2J4vbkO7jDavjfFkmFdoaGoS4CBzKs0ZYusLrrFjynelFDGKj4nY2JJcWc3wz1r6xvn+8KcoMOeu7J3t4SOPtmfq/PO0RiibiypMFvu7gdt53nDmDQtdJh8HsSvrXTpaPfi4pXz5YQnXLdWpl/e7mho+WeY8HbXeZrPtwZy6pSVJULULP1adrtm2SGTlFGqI+kMfWGWWMXDm0hblXfimC0K5U5xp/qisYezfrxat8t+FDgRBfsHAdMXXmwX3u1bK6ql046m0UZaYTOvXIEqzpztDZSsIRR/s8PlOurZjdpVuwujG6xAXIplSQYx69x7xWkaUWHYzPG1JiJXg8sq0Wkqp6pSJZQuxu7BOsnRUPXcxRsWlk2mRMbTw5JQrE+vyMlf9FasmnPYPoiSPqEHxbqoj4cdsGyjJQJJELaN34sY7gV+vc6lRAGYGawK0iGTPF+yyx3RkgjEOjC1ijR1lEPrqO3DolCUyiUMl7ivd5n2kG1B5jChK7xN6Fc5hNThcQIh4FVtKmI8zjEnYRl228gkGs3gQWc275R9jgpXLo6ut/I27k+sFgoi7blrFfTDwy/CwdLLznlIa9/gvARpFjdiE38XQO2Rr2fYqKpLbfLh4a5GS/7gwnncB5zCsm25MPs1MswLASmqCQ27sBMpaTq6fsnWJpsNtVUXfjWLRoppGevLnH+tQG9PJDkR10FSMvRedvtqGEh5lFxvr0ePXEFV6qYj6jDzxRG7jAds2XLUXfFnS7IdFhFNylZESI5meVUVSBEsAlOvFLqT7jeOpyWCd/yT0Ba9uC+uxP2MqGx29Pijfd1yl6687QeIi045rHvDdVfJ2LozD9WJTR6yLmHO3th1xxPfjhxmy4aNRBQvNKKPcQp3S4SQZvXwPG7hLDAohkwn7trQ51KTb8S1gWQKYcnd9iTt2SmJCeZmTVQl3aar2+wn5VppAYnM5dz1w9Q7wanw5J1fW+xUL5JeSdtgYLt0bt3tJNy0OjiWYo9NyLlx8+QcMSnGDuG+G5j9bhbCZdEFldqCZQ8/CrMHSWwmIHXiijPu9ryR0BJz3N7bbPby2F+Ma3u9aBcKZW6rIJGDVF3s1B9t8X64hUuhErGOHLY3z/CPxjj1N1UeVY8SMYEo+S2bK20C2VC11np73MN3eTooN5ryDJOcLl3rYpRPjYzdDdR0WKGtpNVM2W6dxrAhmKSJ/CpcpCvoDCAox0qpurPm5KWgRQ+SOGErzcPIqDbwEWuGOIHBJr9rD/eHLChgkWs58XFxzLQ9EVs9WQ5TAhNd5+m1xLBz5EgSMynz3Ah7jgjUOydwVCKy1M4bqXNuZFqnRiEDMd2t3HKmJnF7Rk0SypS0O0WfUbyrbhiKmL4QygR0hHXTMbv+jEyOgNKTKcMu2uyN0gmGsDWstKP8bCbZAY7E4tE2J947qSSv5zCIEQfJ3UU6JQHu26uwXxIo7ZPz0elwOLsmMebnuh15zjDe6Fl2CLJpaFqHGKdRL/gsKMVtIVS/VA50u1CalA3FtpUfHkzQheBHmDVSCw2Jl93pvDOZA+jvSdKjIG8RVmbcXeYobEN7PY5qToeDoUWEnoQOnkvLjUOdqzWJKwrLEeSDCs9ErHA/LqiXD76jezU0xuSCzenVFZPi0INukHcw/CJs4bs2XR4jdNNvWSlSzr5ZBFSOMLzP+jjC6IlLkHuKOmPAnWm083v9QkHUoYN3DwnaGXO59bGtAJ1qvJYGHeYlx+eN+8m4rGGGa9gtBzufva6Kypy4B1ldGQFJ/HsBBJfQUoQtmwOrDzGdeldmURJLlEkoPVp12RtE2UUfYDSeBley6CUL1kr7wMNOxkG2cUageF8IiYqCzvBQjLHJObZvbqNsFdSVlR+I4Vzy2XN5QU0RMxbvC3wh2XutXCZ9eOA6DJnVAkGDfwCtzbAtsVPqF0pNUDvLrb1iQjPkahWxsSfM67E4RUezY7dhNHIZf2cidLXRentPwzXl8vzAkDtm3h9CQol6/36BuaU1iQkfWhgL53PgB3D32NrhBb0+RkY5PKLQN7AU7GcxyyZkhFjH0NueFOVK6tiJHMd5Nzk4sVMvYqIujzHT84i4VQuy2y22Ojve3Qh0tJAnPmLPGmdS2IN57AMj7C2/AXtPqSdQ2jlw5A31Sa5iADM3Ghma7PxzeORSsNpeJHsaTWbbxq6+akswTWeFq1pxiMzJGtgyzxGhH+iQVLsQBqU2MYV428UIfPU8nQih653SD5BrNjtBRWIaVQh1ZOvd1XIj2byFXWfKqHCJH018QTwHS7TBnMJIblgT2VN5G2lMdVNX42wt1qn09HtWzYl+3epRDudWI+/EaWxrx4xt9EhDjCk8+n3iTka4QKvP4wPyeDSqbmQwIyImPiV5aUpqbUB3EN+d9ugY4iazcNaatTtUHHPVNEaMTUpAMXXkgkFhzsMwmN0yrJy47Q4PbhxvBTxY4RKil+O4pvXMqVFgExG704IEogUqvu7hbc7LQdRmMrW2WGXCzXnLBQKRAKH0+HEnHnpCXbAZxbxY97GgSVcfbAgogy9B54ziIxoe0KFdOpu+YoXjovZE4zF/8UzO3geRkddsSdMzOS/3K+auB6txFT+B9wdsNFeooQ86DqyMKfvDForsRu+O5kGy+qAzaD+0oW1w2qqohHBtJ2Qxke7vqbRiik1L0NJuW2RXTHE5KMJE6b1eJ+O2LVfhzFwOAvI8pYoGSpSk2GxxRJVuVmOjh7PK3StkeYgTdQ51y5CODuys/XFQhcORrrHqQQ5GnclV3wtuGt92BL9X7X2n3243ftRJOdpOsAcjuQNPBiP5rTa5trmigjSD9R5DxtYgzmKt20Q6kjyFoiN1gzwPjUVcFdDJWtR1QiV6OJwjV8u3i5VpVDTyTa8/uv3MYsbpMLUrwZ+HRw0hD+ZkW9p1gUFHMESERoioeIVG/+zFoAUsIYPw3V3aNsbFlcc7aS7YeWR5+nSH5IA5ZfzVFoiV3xe2CrlslII9XSWdnW0MOTh3EndUskRHdxjxi614wniRjQEeBgdVO7oOvMFVR0RgVfSGDCfaJfOL+FhVa4/6eKBtUTiQHPg+VcfOaC/D6DQzjHfr/i7evHQSjuts5VAc28p4b679jhvXfRrRbDqpjTtvI22ZqFCijlYa28ngD2p/fpQ0s+1vJJkSeZ53aN6B9+5t2te9RNwtaI4dpsfhmVpAGxsEtjSQj72VqfC2vWp1BTHGA0OnOSGZbH85Idu+YgKLTCqEoOqAc5ybeTrd9xDBXEjD34W8Ihjb61V4nm2AvdpR2VrDNI5mas24kdwktQ3342y198VAjy1k5mBLSEUzLV4I13GuiQ+nydAP8yOuQ/pw4qwoWaa4lsdj6Kls/ogEkdAYSTtWzCwxBMhWeeGkCLcQKVyO10dzwI5aM3HTeFuAoeKEoGk2iS/4ZAiumknKvTKI8ETkPsxcDJKGzjgv6LDZlLDLgh4gnkNp3wkj+TB3u92//vXy8eV5d/J+A/I3x+Fvh+ef2vV5GP3/7Ez87fj621Xn6w1E5IWfX3l9/i+l+O3jSxdkQIa34/0e7MPfD8b/4+H+L39zU/acsfZDVH19vXhdhm9XQIOXPP/Z5qUN47dbiibpvDZd365AsuR5L/IK9RTg/f4M8N1+Qj6hL3/8H6HCyoZZJAAA -->
