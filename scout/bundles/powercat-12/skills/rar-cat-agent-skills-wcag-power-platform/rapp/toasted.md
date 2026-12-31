---
name: "rar-cat-agent-skills-wcag-power-platform"
description: "Points to \"WCAG 2.1 for Web Apps & Power Platform\" in \"CAT Agent Skills\" and doesn't do it itself: Makes everything the agent builds or reviews conform to WCAG 2.1 AA \u2014 HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wcag_power_platform", "rar_sha256": "cf954b122dacbd6c08d58bb8db86d9caa7d13b5976d1d8393f84907470fe8b08", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Mark Christie", "tags": ["accessibility", "wcag", "a11y", "power_platform", "power_apps", "pcf", "power_pages", "web"]}
---

WCAG 2.1 for Web Apps & Power Platform — Points to "WCAG 2.1 for Web Apps & Power Platform" in "CAT Agent Skills" and doesn't do it itself: Makes everything the agent builds or reviews conform to WCAG 2.1 AA — HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wcag-power-platform/
  Upstream author: Mark Christie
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wcag_power_platform_agent.py` and embedded as the fenced Python below (sha256 cf954b122dacbd6c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wcag_power_platform_agent.py` first:

```bash
python3 wcag_power_platform_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wcag_power_platform_agent.py   # or on stdin
python3 wcag_power_platform_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/wcag_power_platform_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wcag_power_platform_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/wcag_power_platform/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
WCAG 2.1 for Web Apps & Power Platform — Points to "WCAG 2.1 for Web Apps & Power Platform" in "CAT Agent Skills" and doesn't do it itself: Makes everything the agent builds or reviews conform to WCAG 2.1 AA — HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wcag-power-platform/
  Upstream author: Mark Christie
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/wcag_power_platform',
    "version": '3.0.4',
    "display_name": 'WCAG 2.1 for Web Apps & Power Platform',
    "description": 'Points to "WCAG 2.1 for Web Apps & Power Platform" in "CAT Agent Skills" and doesn\'t do it itself: Makes everything the agent builds or reviews conform to WCAG 2.1 AA — HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages.',
    "author": 'Mark Christie',
    "tags": ['accessibility', 'wcag', 'a11y', 'power_platform', 'power_apps', 'pcf', 'power_pages', 'web'],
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
        "upstream_slug": 'wcag-power-platform',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/wcag-power-platform/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '958e1274b7c575d3',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:accessibility'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class WcagPowerPlatform(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WcagPowerPlatform'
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
            lines += [""] + self._checklist()
            lines += ["", f"Deliverable: {_SPEC['deliverable']}"]
            lines += ["", f"Source: {__manifest__['source']['upstream_url']}"]
            return "\n".join(lines)

        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )


if __name__ == "__main__":
    print(WcagPowerPlatform().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16Z5Pb1prmX+H0h7U8lEUiECC0dasWBAGQBIicCMulQs45w3X/+x52tyT7jj0zu7Ufl1I1gRPe+Lzh1OHvL87Qx1X78vnl7rTZhorbpOuT4OXjix90XpvUfVKVYFaqkrLvNn21+fJiUiS7gT9Bm7BqN2bgbsi67jb/YyNVU9BupNzpwUTx5WWTlGA1RWobMgrKfqNmSZ53YNwp/Y1fBV35Uw++N0kP/ndBHn7e3J0s6DbBGLRLHydltOnjYOO87naHJPe7DWDZBmMSTN3Gq8ono6dQ30Uiyc2XAd5D6Oai3flNDfZ2HzeqRIK/gFYBaH7cSBTz3Ny3VQ6Gi8oP8l/8NhmD8lU0zylHp9s4QKuPrwPvij1pfQKWCWanqPOge/n8628fXxLw/PL59xcvdzow9GJ6TvS64ZshwI7cKSMwVQOlgDU/vtRB+zrzGVg53Ly/fXia4OPm3/89m5w26n7+/KXcvH++vDz/KUP5ao++cro+eMpZO26SJ/3yaUPmk7N0wDT90JZA9k3Xt0DXT287f1Cq6s0/nnMf3ph8ioL+w5eXCojgPD395eXnp4W/vLTD8/nTk0r94edP+VOhDz//oNMNbhp4/ZMYkPrT1/f3d7Jg4Y+lSbj5qko09c6rDbykDgDxP+j3/LyJ/k7u3SRf3xZ/qOqPm7+m/NTnH0DeN7S6gO5fkwU2ADtfPqUAxx/eebQV8LhTesGHn/+OrBcHXpaDkPg/oNslUVlXXf/h58128+vbWBw4PjDgu5V+/vjq0d/A/Nv0dzZ/L0kNMPR/K8S7voDCNwm+m/Pv2L36/1+45UkJgvO7x/+bHP6KxvYfm1//1gL/2YaPm/DLyznIQay2jpsHnze/v2Lr15/8H4M//fZPQPq/JKNWQ+u9UvhaOGUSBl3/9euvP3Wvwz/99utPQw3gHzjF16HN/4rmX1n/lc+fjPq+6sOf9wL+epmV1VRuvgff5veq/rf2n582hpMn/o/x7vPmjyH8/Gw3TyW+MX0zwR/CGCTZ3/5gx59f/gnyVAm0GbzX6Wea+m8l8W/J9P+n//f0//QsybIKzZIafd7QgqY8Pm00IOaT4lPQt4IKkvKrfYAa3R8S9Qa8PXX6Bq0vZZ64rdMu//NtZZjkwbc1b+4aWpDpFVJ5pe8AdLWvdJP+0+baA8ptmwCTOV/KbxgGMm+AAbsnoPLKy8B2YKFvDJ+z3ySNnS5+vv9IhMC2XtX6T62/lGBicPPE24RB4LuOlwGpAAn/m4XLqgw2VbiZ4sSL/6TVBlBvlyf9DRACOHcDcP5qOu27kn8AwHNrWrmvCtXfgfYcBcRyQCJ480P3rHBdBfa3HcAMIPeKFDDXAQd92gjVG2jCtip+yJI8qyJQ0R88YIo4aEHIv5k3ALAF4HN8gCunDb6UAGgggF45dj+818VO/aZoBTqkD2/wAym8ACn9jdeTXBH0ju/0zmYCDiz9YP70lgTesszm3c2bz5t/DYjNhyLx2qqrwv41ZPU/G/HzJu77uvu8231f9ilK+nhwPyXVznP6X17j45fuldju/WsCTcgv9RO3v9TvAbn7E/E3lD4j7g9d359WvGPo8wb6tP+0f07xiRc8QfL++bwZSrAoCRNg1w9/eH7Hx6sVAv/j5tVNTyc84dTFgf+aH5XgzdzPTgZIUxUgc3lOni8bd9m8tZ7d7tuSr04UtUH0XPz1Vd/uU70A5AVvtIEDvpTfPf4OYi8GXdcz/LvqD8H1BNITkW9p/hnsZdVvOjBV9oC3/ywiUfBs8/Knul3w8rkc8vzjS+kUwd+0d7XTgskeGOzZCAKsgTwMzPn6BhQBE4nzfP5zSy2+Pjj5W/roeiCZ074G6xvEQOJznkn747MulyDQX9NQD7R6BRzoHJ0h75+S9kv9FO2t5Xvm+u+F4D9yNWOnf/Lwq88bUOQ/bp5F++Pme/39uPnWSr22uuUAutRfn+3AU0+wFHx9X/v9lOAGL7/9hRjvrcDfCAE84gbPeH1T9wdwnDdP1U4P0pOu8ECkyhuKZ8iAmOwWELnFX6gNGLZBMyQgYT5F/mGDH6JVb/L881WVN+8B2b6F7rvznkvexAQR+0vnVUO/AzEAGIL3N/SBuf/1H0LvGXNfX2Pua/0DG889IIPABwxs8kLigLoQDPuO5/qYtz/6h6PrHn33iPmE5zi4DyHugcAxH/KPCIGER5TY4yi+D4Ojuz8Cem+4/epVRZE85SD2cIgfIccLUX8f7o9ICMMO6qGHfYAfMOwIEraHuL7/Y2sGAvNduTdlnpar26AL2vFput9f3nX8/cXFULDygnZX8u1D7baGu4PxdG6trbU/zvbjxDmF0QhwMRFw2wpVsw6rOany6mIBT9G+rIju9aEv8ipDlWmdfCI5H+Jyq2wPx0W+JiVHJI9+z1FsZ7tX1M7Ww9FHxlQ673TteJyJ3Ywd0fKA+Yk2cW6uBFZXW5ly4TnmQYWY7l8dwsgygi6SZDYdExW0vXFIHO4x03koGV2B7dT4tFtLhyxDZAgTQcxhzmGYulRPFcF7mEANCb8Yd7U+06aeosq9T7XwSiGXs65H2cwIpbPd6x2fceldSy5jnSxbKD3dPPM6nujRZ+mTdA0ozbyPKfwYp61aNTi0vZ3zq1bP2UrH6IjIh+3eFI2DEBdSEJKNEJYZ9Ogt/ui1t0A43rybztpsJmryzGJGfRvRGxXDfIWZh+C+k9gpQVVP6vees0vHm9GFVOpzc57HsKKknJgrGK7hBztxt1ysye0itTqDENxxERx8SjWK209KJ3lKjzVD2qkmZYSNv3e2Rxs7RZIqSvN19bDyAEs4ISW8LNqXnVRcR7Nli/0pWPG73hygsvMWqzFwKQDmdz1D4UYUJuIgZwoxJSG8DC/hjbIO91SwIHrobxCzH6Laus9GZUe7MQOjD/5cIvdgWi1kvVgzdSr0Bis1XU2u29VdjsNsxwxidXIl+koWmwdhZgN8NwYTPMAlZNsjZ1VKpBy6i2PeMvsgCOJNk5rDntbBuUQl8iyvZpriUqN+EI5TTuuW82f2qFeEk5zlgbpA82nUS21OiSB8BPKBKO3+tjvAO+mIr0F8kGoR1mQVVkkm3kUNW5hsyLSe7sAMG4r5wIXh7njhM1PnsijBkVwKlCm6EQJ/V40wkUc4l70Hdco0jnEp5sLeLExKDrpy5M0jyQS16QSnOGfmdeDZdHa466OStUMvNUJ+daP5xJtnrzLEbC1drgnx9rhtkeuRI+3kMaxciDHVWafTTrMXo8fuvV+n97EVGG3WnUjJprKNveWQP0imZUOaIRZVvbkhtkfCUet3R5CQtsGjBfnBXXbS7rhmJ1XBa44couGKL7w/MJkayIUx03cDOQtQLWZ27nF4OczKZbFMIhSWjj17LHntIv6snS4TL6AkKelX/nJ1LJYLb76jrJSJUxdwftCn867izPuBXqgyE2qdKjjHSwfMDBqULCWZ2C+lydsi6aX11dejFh8YrHskqUwtBgWUGUR6icwblWdwZTYGn/N0ZZ4t87qcbHefwVxcHwxOdU+Ug7eMbQGdiC0tYujNyAxjtr0bPee60oaqiCh1pK/wcL7TOXY5DUMmpUlBqOxicCV22CcFeZRrX5woljrn/o1k2N6UyYUppklRDa69JDfe0YYQDst7yyoFcygbdmWno+ZkbBw14mzcTKz34vRaBlchqdz2bFYmSvLnU3nHkEfCO6h6ZLEllRu9sLbKOR3h3nEnn4BA4d8OyMmKECKNUyIt3QpkjR498Cq17Q5mUF4PN7Y5I6f4PtHnQGR30w1BdIeseGGVlJN8mzONp8iHD50PmiqdE8Y3Ai/C7LLjLy0jo7hkiblrzGnHyFcI4jvK0I8c9HCv+s2/qfF6M866MAy92xST695ZtbGKg7lkxQWyBiNjcKripqIc9LwNdDWWZ6Zqz4EM0fLuzKK56DzELMAxcyzuEY8cxvsSbY3JS3agzPjRSiqnsz4YKdXxTcrSgQtr4w3heo8Pdy3T6v50PIiEsJbHizouwxgfLqe9CB8ZqTqGHBwYvSNrI7e7NMFuh+kn38xsdhdnOe1WOe6vgQlNR6wao+l859wbiSjbmzQW8q5rLH6X4/AByRm7CcbJ4uH0rEaOWSnWrjhk3KMRex3gyT6tQ86mRzMbHF9eJRWSJfomrTbih828XKn10LSHm6uXhrE9HUBxcIKKRDR/C9K2L8/OhdThcJ0Q4iTMRsYS/A5PsI48ptyp2sVhdr7crjbRspqCaK7tEId4oY8HeBJMdW7gGlK3RxUcY72LyhBRPFzznOls6+bpbEHSKNPwXYfKDntctbbtyYr2JEhl4GY/wOFlXUQMMonSKond45bLeHAeWLLltOW+o8pd+8gad9Uhz7qJ2TnXhotEaLcSpbfnsWxIWpKRmdDp+eES8R3kwZE9kyMOXzJzLtwh3zq0bia7MVx3ED1KCAINR7NFJcEq0SAUH7Rk66TqLjUk5BBNpojX61eGZrc1ER+ZTlNZeodcyCZKGZxN3OZ4X3QzbhT0tDBn9Kz4Rycn79c4EBRsBklUnCKSNKKZDBDMhjFDo0HPReW2dFmD263I9JnqfAZUBIXrHHS6KRFPYRTDIsoi0JFC9GD0mHvUNhDp3IDxIPXkLveIyjWv1Hm47MkBdign5LaNP9/QijOWg8tZ0ewYcUYVVz9o0fByWxeOejRtmeoVLdCYiujD2Ch8SVaErwQVf/LDaEkZKtca16gyVBl6WTEeWWod8Iq5HQJC5j3dG02WztIiSqKTdRUEllEzB+9c9TwhM0B1w+0Qe4SKuQkE7hTb+bQoUq1etp0oqVecSZmAVCwiAs2EyyAkbrU5aFq2l0RAZRRlMtoFDa1l8JUw8Ap11zAyV3Jefrg2x8qBg6WKTud+Fu2J030e1xj3ED6Hg0uAny3PVOttTj0i1nLE0EPxSmuwFcniruCIlSZ4t6jtZjHLRAAhwsFqsWsTOcl5pS8uBWWR9zpSHsh622uZsjsdWo1US361ZNEniqYi6N4wnSU2zv2Qay4PxUUFY/SNm673pt7vT2m65uKIX7FbxvuLei7PKrdQaDWopNxE2MOnOF4ZTIMgREV9LBF06ymPuO5J4R5No4LYqcpoWHTJjjZj7eQxYXoZclzzbtjkmqxkFdMK39q6CYmqHPSnYbUmcMaxSdTEToSYS7Qnc01zw5iSFlPtTst72cvOHb+OqGAPQc5tD7sH31Bb2sTmPLlRNMdOmhvdTxfDbK/29aRaMp1clfmqZgpc1m6BbvdxTWINvESTbNmNtp6jYdUesNtYqW3JyNRqYsRZjEUrZJ3A9cLv0RxfUIG769Mpbe/QHnSQTFIYWnC7SnvTCJKEHBnnWGR50WOHFjQW+8RQhSs1FjrLmRI4K9xwVY0g4nA2BZk0kBp1EhMULdIW3VuiqwROXUFT3p2Z1q5a5oyQjhpC5C177PmTPCJaYS/2dn+gWE10WwU/4mG6xNtkNU+Mw1sum5WreNylVAQ/zt3+9Oh6ZVm7ebdyihDKEIYGFour9YXdGzQasATzoHkvb2Nj3+BifG3R2BWvLqvcsCRwrAcBVwiViY/YAD0VVXUIyRCagccNlHrq7VRvZeqyTUXQOl230Sw7mpiFUMvGnHUXq63p8UDmRHmIKuvYviFykW7dyOt86uRmH7h0cr8qE2VkoNM0mEt+PRsnecFRaMnPp0nNIt8wMKpKBuFC79focCS9mxa7QHfyiGhnZbnx1N0iz2RD11ifBVh0n91Wis25Mhd40rzn0SBGiZgR0qvIsQ6dwEoImxSPuwJEPY4TbxhDxSRzXd0anZZv7WHP6VtiS27ruT5Wqqbzp+4i6FLa81kQGTo2Dbkd25J1d6SQPvS7KzjalqkyCHNgGlg8OrxICoFlXtYz3W3d9T4y1yCuRYg/DfMQoAt5K2uxZ1QbSbUpcx8eKXAOLhf8cYZhjZMOOs8w4ik3WMrRbwbBcDkFshVbCl1rSH6fheiztxN0odTOlp3DhJEQfFvaCgqO8ssC6jRFMr458j0zW/OQrWMbNogIwf0x3G/DcCDkwSXG7MouLYZlqd0g5gFaRivYOT3m9TbR+feiP8EjAnfH2Uw4rwcnDc43iKaR9N6xOoXd7qWJuzMia8EL1kduiez89r6Dr3d+GPCbLN8ryDphtwZ0vZUWBwXtj6fLfMdnFzLY6I6Bo90JPbkrNvC8VvnUoJVqe0SkRumC+3lGRM+DoIWE9rZzghlBDUIhZrzqEkfYJVzIyO3v++qysz1+S4kU4zV1K0oWwc8KhexK/+7h+M6u6OMqgP7/UBZp36vcWZsQplrFbvFvV6KGKs8RJYyeTjnWGvjpGtKLi5L3FrmHE6nL4uLCgbADJZjII/gS3bfeSdJG20uZWsbuWoC7+iBUp75WtQhqEN4xDlo6sDbDC4h6K3Ji12VMGMAMnMZbcTmRlWJP8/ZItDPfIsv1aiFwRK7RPOMNVTJWaIXyvk3yyYCl2Te7ZdcMMs5066EX4MFJHl54qUZeGQej2iVRDfE7S0IethRHpnnfk3lFV13kSeGOYl1/tI+hSZ5IiMa9ncvIeY5he1yYz5CHCjc3CDgTtwZ6ioYAMgdsOrVu/hB6JIOcpUchI032aT+RFcdv915EoPt6O5qcEl/yXldSO/Tls8si8Ha77D3FwpD+PghTo/VYngySqTvr3fWEU330oQeklZe8OcVN9sDpubFxrNDzg4WiDQTFvbXsuKuc03N1vA8YiIS+xCAcF50RK3WBF/fXtUyS+2GfnYb7zBjDgC0BrgbKxQiK8iZZDWqOF7+4W+vIuysrHJALvuwJaQTNU+vGTpDx3hXl7VPVpBlt3YPIC06ox+jqsi/K2H9AcUCI5/OgUX02DwIskN1oTvEpwSEYQNkObrnrMfRFjKaZaZP9hYcpWL90UI7Ze3lbOmmKo53FrzgBST6xRS9UoDOivfPLg99WXbEy6ckwCQO7kLzuXy+DPe9ai3Tl7ApDFXeWjGJy9qejfakuLl5tHZxbaY1A2dWDqLNxHtViNamuryNkkdgVZUUun10qROlLNA/mJHgWWuPTPlgSCwtWEFnnBSMyAo6FemtoSSPhlmOK3anphJ5uFKzCnW5v+Jhttz6P8KBbOCAOsLJVYj1bMR4iHrkjf04DUath+RGEw6ynZBKFO2VLPqvgcjk/guWmEBkEjkbEhdXw/sxA6Bj6jyMUo3qKwCJ3tkoAhlDomNnAx4a0eny3JrJrnJbIO45nujkHAhx4FLE3SxGf83mauBUhk4NMOftkf73vuH3TMvARx/Ub2QW074zghLTnGGWAWiIPYMf1I3NXHxzn2Mj2IINYbkufgTWMMi4q0RfZ3dkDY1T9BXo85l7PK5ywK0qfRP483qstrEmoleXysueZKr9uj5VZ7ycEtr2DStJFCOk2hEi2re0Cd5VZJb2Od1SEc09rUg05jv4JtD4HI6rjXXQpADbKdbnKRuCTIswedc8cJciBsCC6WSUbXc6V4aCeLWG5KYG2a1VbBlEg1KlHkSkfTSo+dqtRenoIa7bUePZhOiq2UpcTBQ+otz1jgrgK+1FDHF1c4MQbVBxCiqDu78KtIfcjFtduICV8t9/ex8deOe0R2r7AE1tYE9TOu4YOTLhkRxt0NIVzz11kINB8VRMhsqwKPajJViKxdW5O2EIuF0sRzxnS+5UHHwnn1pyAQCzSyAGCGO0R5/deq7sXTj73Aerd7ldsumeDcO+0UZHu+xMjyIQ9hb0q6/6WsK0wuyKL0Osdp8Fa8Hh4s9trcYWHWJemdukcalAjkU4M6r0hmst6DtW4r7zZIjJjn+vrBBqjwC+2typOdz7RdMgJPT7O17alnY5Yqgso+k50eqwrcT+Ao3sJ4bu91J9bXnr2C/vaI4+1sYOdWIJyCPNVH+H82azFtmGQi4L54CAlrA8IdxXRcrG2NvNrUB44ZO2m9XIBSXiCCU0lZ87T7VuDMqxTs75gha5yiVQEHDQNu6BBos6ptZSU+JAceXnHuuItzA9xv1Vv/uN61uSGnjCsrrUSQN6SKLY/F5J8nyq2DvQtWTPxqN+L6iRlga1JjhmWnnyPKmU427s+wRBmnVtwUEDQwt8RSOVYlsdeIQfz/RtGhtcYgfiH36xbPpUl88ZahyDeweiRsxAoQOWwDxgo2xXl7hRqPaWuk3Botqo2hOBo31pWFqUPkn02/Ph0ZdHtaT37EyrA7SH0bmLBanXoVw8T1XAhdMJ0WFdOnHoIOjCFhhEqbsLhhJinsa+HQ2idYgQu4zEbj48I7S4nYlXECRmJIn1Y8mL2qeiFhHGFiDsKbMvBHCFT2xUWxWweHxNpUPgRK/xbn4mJSNVOxR+LKw4cYfWN4wwEkqQIXR4s0ujp/uowwZ4Ylyi83i4Q1k81HpOjmFAj3PUlKrbeAMMUUmCg/o7bc8FjJVf6WJmUg2tdkHMpoD6/et5VEgDMuC1KGMUQkii8KouhI/p29YVq26Q710WTwMDT3R2legUp6YNNBFvU4x2bUe71EZd2fLu/SgSzDGwYZVUexGlBtGdkPJ4DGSapOcJIkvzHy8eX58XK+0XWX1xXvF1ufKqX52XB/7M7i7frhW9XzK+3SYHjf37l9fk/leK3jy+tlwAZ3q5funyI3i8u/vXy5Ze/uPB87ni9K/r6euE9999u8nonev5268XxvKDrkrebebD6SQN8OaAbfF52/etNztvA82cBzxcv/LHm+cuA5/7AfYr8fnEKJEU+7T+hL//833AeV0JlJwAA -->
