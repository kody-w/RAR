---
name: "rar-cat-agent-skills-power-automate-desktop-assessment"
description: "Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_automate_desktop_assessment", "rar_sha256": "631123141f87a01b36c47f3018934f3615a8c26d465e5417e82d6aeaaa115d38", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.3", "author": "Ricardo Calejo", "tags": ["power_automate", "desktop_flows", "automation", "assessment", "governance"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/power_automate_desktop_assessment`. The original RAPP
agent is preserved byte-for-byte in `power_automate_desktop_assessment_agent.py` and in the RCI capsule.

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

Power Automate Desktop Assessment — Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-desktop-assessment/
  Upstream author: Ricardo Calejo
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_automate_desktop_assessment_agent.py` and embedded as the fenced Python below (sha256 631123141f87a01b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_automate_desktop_assessment_agent.py` first:

```bash
python3 power_automate_desktop_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_automate_desktop_assessment_agent.py   # or on stdin
python3 power_automate_desktop_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/power_automate_desktop_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_automate_desktop_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/power_automate_desktop_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Power Automate Desktop Assessment — Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-desktop-assessment/
  Upstream author: Ricardo Calejo
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_automate_desktop_assessment',
    "version": '3.1.3',
    "display_name": 'Power Automate Desktop Assessment',
    "description": 'Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.',
    "author": 'Ricardo Calejo',
    "tags": ['power_automate', 'desktop_flows', 'automation', 'assessment', 'governance'],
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
        "upstream_slug": 'power-automate-desktop-assessment',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/power-automate-desktop-assessment/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2d647f38e23113d0',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance', 'word:assess'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PowerAutomateDesktopAssessment(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerAutomateDesktopAssessment'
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
    print(PowerAutomateDesktopAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8V6abObWLblX1Hf9yEzH7YZhcAVFdEgIUBMGgGRznAyD2KeUb78732Q7r12VmW+qtfRES07bCHO2Xvtae19hH57sbs2KuqXzy/H2LVrr1is7dRPipcPL57fuHVctnGRg9tM0/hNs9gXg18vmK4tMrv1Fxu/ubVFubBzbxFNTh17C/t5D+xalHWR+G7bLIa4jRZ+H3t+7vofHbvxvUUQ516ch81jb1nHRR238R3cqP3M9+KnhLCLPRvs+QTw+KOdlanfvHz++ZcPLzF4//L5txc3tRvw0csD2BuuV1hPzJmft2B7auchWFdOwN4cXJd+HRR1Bj7y/GDxevVj46fBh8V//udtsOuw+enzl3zx+vryMv85dvmijfxFW9hNC8C6dmk7cRq306cFkw721AD8bVfnwK5F09bAwk/Pnd8kAX/9fb7341PJp9Bvf/zyUgAID6O/vPy0KGqgr+7m959mKeWPP31KZwt//OmbnKZzZvfOwgDqT19fr1/FgoXflsbB4utpz61fddW+G5c+EP6dffPrCf1V3KtLvj4X/1iUHxZ/Lnm25+8A7zNhHCD3z8UCH4CdL5+SIs5/fNVRF72fzxH+8ae/EutGvntL46b9t+T+/BQc+bYHvPXqkp8+PML3ywJ6te1d5l+rLUHC/E8sAcvf1L076q9kPyL7D6LTOPeb91j+qbg/2wD9ffHzX9r23234sAi+vGz8NO5B3jmp/3nx2yNFfv7B+/bhD7/8DkT/SzGnoqvdh4SvmZ3Hgd+0X7/+/EPz+PiHX37+oStBFvt29rWr0z+T+Wd+fej5gwdfV/34x71A/yW/5cWQL95raPFbUf6v+vdPC91OASe9f958XnxfifMLWsxGvCl9uuC7amwA1u/8+NPL74B7cmBN5z5uA/74j/9YKLFbF00RtIuTW3TtAgS4jTN/Bn+O4mYB/s6sUfvAr00MHPu67pUhZ8RFsPj1f7t2+9EOAWF9bG5xmjZwORf911dO9b96T2L7ar8z26+fFmcgGbBnGOd2ujgy+/2X/CFj1lrWfuPXPWAqZ2r9j6CgP85vFnG++PVfyv76EPOpnH59kHT8pL7jWpxpr+lS/9NsoBH5+as5rp0v/NF3O6AhLVwAJ4gBY38AhjdF2gPanJ3xMG3hxYBY2qKeHrKBwz7Pwn799VfQHqIv+ZOn8cWzBzUwWPAOZ/HxI7ArSOMwar/kvhsVix9++/2HxX8t/rtdD+Gzjj2w8DUcAOHupKkLUF7dbDGIFIgt4I5HOH77/dW7QEwO2h4IXhzE/nMzSM+b7725+iQwH7EluXB84GLg3qws6haQ/yJuPy3EYPGOFyidb83tISqaduH5pZ/PfXECUm1gzrsn86JdNCAHm2D6sOga/6H1V6e2HxAzUOd2++tCWe9BMypS8M8M87EIbC5y0M7T90R4fg6E1D80C/ZNxKeFOifkorRru4xq+1VHYD/jAprQ23Yg3F7k/vAln/uuP7vqUR1P94BFwDPua0g/zjFfuEUGqMBr3nQ/1thzyzw/Wmf9JW9eM9+u51C4oBMApW8d/2+vKdVERZd6D/8BpLOk1yh4r1F55OBfjCXfBoDFlw5DUGLx/3mMmbEyPH/keObMbRacej5enz50i7ydcT7nMTBPLEAiPevl24zxxiNvdPolT2OQEPX0t+fKh+df1zwpqqsBlCNzfMgHYQdWz3IfWTlnWV3P+Wx/yd94+wMI9IOkAGxQwiDF58x6UzjffUMagTqdr7/18EcUa292Bci8Rdk5KciKwPc9x3ZvAFU9V9ZrJECK+nOVDVHsRn+wagGkg0wA8hcARAwcD7j94Tq1AGaCogrqIvu2PJ5nLoDC61yANvJr/9PCAMUxJ0gDKhIMTvMa4IUfHqIWmQ98DCC+e7iJ7PIJpqhvbwDtma5jf/je/6+3viXzA8kMHsi0PbsFnhxmdvX88RnXd5SvkZrzYi6/x6Y/BvvV0sX37eVvX/IHwndCB1Wdzp35O9csQDVlzwScSakBxJL5r+kD8uDRhD89++izUb9j+bxYM+cF82SwR8NZ/Ji9tbJH17v8MSafF1Hbls1nGH5f9ikEVdE5n+IC/qfu9X0T+/jWaD6+NpqP3xoN/AdVT698XvzxRPKHJa8Z+nmBfkI/IfMtOXbnqnzr058XXf5OFD9+9/41go8I+d4HQGozA4L8mZO1iXzvMXEc/W8hfmOC2fMTaKPvzeVtCegwYe2H8+Jns2nmHjWAtviQDYLwJX9Pg9cSAeSdh3NnbIrvSvfRZUFQnzF7bwLgVt4C3d48loWPw1A6m9v4L5/zLk0/vOR25v87h6CZ6UGmAu/NZydQM2DMaWP/cQWsAjdie37/x7Of9nhjp8+MbloAEwTm0XGeFWKHj47yYZ5xc8ApD3YF7exJ/eB8ZXdpO8Nup3LG+TwYzaPU+5z1z1ofJQx0eMXnuZI/LOaZ+MPifbz9sHg7cDxOh3kHznI/z6P1bCdYCv57X/t+nHX8l1/+BMbrpP0XIOKZRWbeeZr7LYvsZ9hKuwVMeDnKAFLhPgaJuXk206PJ/rPZQGHtVx3olt4M+ZsPvkErnnh+f5jSPg+qv728kcxr8F5HR7AcVPPHZu6XMCgHoBBcP1MR3Pu/GCpfJQBaBDMNEEHiKIrhKIEG1MpGUAcnXWIV4AhK0TgR4CS6tCkXIz2CXPpLAl35FOaRtm/bNoouPZwC8p4p/XUeC+IZFeYRS2pFYx4a+C7pUBSCeMjKwREPJV0awTHH9jDHd79tvYGafTX1adrsx/f5dnbJq8W/vTgkAVYKRCMyz9cahnR7ZcrJWJr0nQyKyIQO53U07Gsnli/LDIVlBdtllaE3aeKrknSasvX5vG1vDLMKLc51dGl5EqZIyE77wMOY4chcVElRV/quNnrpVmw6bBX04yrPvU6RKceH4dCEx31eYtat8IRTG3flsfEsoxZOMSssJRXZ+ZVzusanUb/WvUZpNdI7G1O7Zdy5B/vs5dWa0v16hYVHmFL7aNPrmGSmF+c2pZGSwpY9Bkduu0tFJbrJ5mXizoKP4HFcjwW63anKTtaxJtHl9TaucIWIVkJR9Yl3KIXsztmijnNEvLM24pEfUzq4C3Sh7ie6NImL7Y1tfblT/n4b4VvRqCZZLGm1vI9E7qUx3Rl3eUnvUaTIRr3mMkeM74eyuNaBhHA1ZaIn+7ibmpVyEfKMiohNJXtT4FBcYZK4aJHZWFk7Mrhx1+lknSyopdfd6MCy5ZzqWKiPpwhKx0veqtQujbb89TqxnY1RlwuKlzIrNbqz2h/IlhoG3uJyKrYqL18u97h/L/Ul15z7BOdgu8r9q6XW1cGytq0lcUbjyObRuvalbEpYiPByHhGZBnOnkwPtGQz4dnm2J9mnDRme1vDdk7adMEIjip69bbyzJ2TXKEzST4EftxtW4Az5OqEbahCoUMs1nU7aSYyYlUXTQcAez9v8Yh5E1iI3hz7GmCxMGCWEW9PZdgmVHYXbFS7W3Xq357p2ncWpehe9bSNdqms83S921hwvieRYFekdVsEZhjYw30aNb3MH7IiGXiEpZAh3wzHCJ00mncOquC1pGL7jEyOGDWdlOu/6iSa1FKkQ9QEr4MQx4VUFj0eBbfb1tUYdPkLk1UCpO8jNICTdTorYBuv8klyXOl/dzuUmODiM0SB+pi+dbIlY+TEKiL7fsFWBye1uO+laaV+5geBLmoZ8eNVhtLZf0aTk0TS939Obib8dLCNlpUzW1Ut+FX1NHQhLXOZSyeEV308xP9GDcWxyVVQF8eCoK9S1EL4AztNPFzYvwtU2pG6R7uxqQZT3nG+cfBW5MJB2WSPkqB/Wetg40eZabsQpURj7tj20R4yq957PqH3hlHV6lAxEhQhk4paKxeaRL0eKFwMFlL7j0eF+C4V+OnA1utt2EaJFBe5V+5A/3UU6KzSPOe1X1/K8t7yox1Id26VNg0KKYEvWxrJMzjm4JKJIrbZPpVS8njpDajJMZRxHWIkhw4wNP9AV+Ived0iWOWmGng43PItRx6vcPFad9MK7I0dskShfW+tB1rzw5CpBhfbZiDbkKqok5rKT83aH1/TkigcqtRQZFKaxUXmW4KD7crdkdx3utZutUjamfEi1GsOuJdqmImVALH4deS4bGRM24mbi5kAR5TnN7+ywVnl+xKw7b9fX4j7uVye6YfzJTw+baVgytZimu9EwcjNsNCyNDUNJreXa0lRfHM/hhl0HVUkOy+EWJBvJhP0gVJz7qoh3uz20Bw68DeOxopB8o1Ywt+yuK6qQ6kK6T6ktrevWaMxk8Fl35aD28lxZQLOhYVxS4OqlBYmwbn39orsIpl6G01IfO9TSlHiAqw3eUwO7FVfoyQslU1WlM87ZmieQsXHzqQHa6Ua2Kfm9uTWVLczy8Wa0d9Jd0dc9a+EMXY5XSUGvRS3xubLXM1cihsMZNAqdJwx8oKhC5ZR+SDuvlCcO12njjqkthZy7bXs5Jciu2+vcMsarCKbc0OTzdCioix16Ie2QB320epnw2mFA8muaWE5oXJrgGNZTDqPOmuG3BCsO2GYpbLqjq+BkXNw1tHTLRLYMA6stk+p2J2FftGspZTpGO+XwqqUc2tTKg44YUo1EtG+jtwt/mNYF45mFH3AXVimMraedYrVnN/3I5qpBCsSN8lHWH48NYwTTrjbj20YZ5bvD8EgMoaawz8TrBMKO3kR6ez0qfY8MYZHvhsQm2SouL6R7543ytowG+eLwYVctMc1Gwr3YoSVmku15QxFQpu/2tHb3oMLP9Ybt+4HSWN1nscJhc4kNsSQYbhw/SZUxYQ2XLo+W6Eeu42MWBHq0NnZCsD324p3cXIXd9QSlN4wY6cpnrn0lXCxIHPcOvb2tsFtyieEQh+E6JTsDro5un99pmNfdGk8D9lRc9G6rhROPNgKoRA030lDJYx5DG/coptha3QwulCpJUxXqkdB9npQZVF8r2PXaCFfN3IwO0jeizkEku0WwcoegoyGFW/rswTt/J++UYmWYI4472XQ31/aGKuIoya+3UkjWbSZWssQpptJvqRFW7iimJ2vAcyW6POHmvoW88jRdZZuWLshUBzenoS/U6WasuDTlI9GsTSRDAytmhL3EsTZKnw5UF1EKGzEEgeeKg09be1gLoC1RCmESWbQcifB+cezzdOiHHNr68aCuocktkCBzFTJJZfe2up6Xic4d13Wqx6HmKYU9afUtMtxwNbnobqx6lpZhmj/cODtkW2k/LAP9yEyF76UhwUj5JJ1SvoZyb6fwOaK1MFWgdrystxlJUBZWaewFKjJNZOCyVDgrh4mC9mD+eIw3ZEqGW/4uxNfYkIcuSk+uHiV8zJaKucWcBk8JzhGaMRhcXidiz1rH8sGs9vL1jHuHezhFhM7csd3GtfkLQQbNdtzmnH5MqGIot76ZuQwl1MzlGJMcMmhenJJNhLTb8coUBpshq5KJyOiOt1VSAEpDD8SwrpKz6feQ7h4wqTDGmx6sdxsfMbytyzlVjl/QaB/J0d0pylsNmtZ06+xbPdiuKMKK0+20azalLMykx/1VkYmo5EwXs8vLwF3jwrv4fEFEqiEqKX2abkJ9SOJsEmFHvuvEQS4VeNiKfFms68pa3i7IJhbCuz7KU4sLoYQZOwyv69gL/dsByw9VKHOny5VvQgObPO1CrLX7XRbuSyo2z2FxuAprTjOCHXJGRmafKCSF5Y0yuKQ+XNMDQtQDgrU41CKlQeWGGjuNLFnYhKASSTZipZ0OvYw15bDO0GJHR6UtmmDM4KI6WAIiFy/sDm0q/IZ0iXc/5HITCbEIUuSgBgp0OZ/srrsKMBKFYCYr1/iUAKIlNlkY04eMiKGVp0STESTbdXZCY0t19umtD52Tf+nOurYf0x53+qvHs5poslYh4xQB39fReg2OFkhAYRHiqYS5gYZ0y2KDoNUr13Xv66C5b2qZXPfZCid46M72wdqAjuJeULY3OVDZu9v1Nbd0wiUFQSNOhjsh4IJimOip1AYpP6FCnxpbfDiJerWjO3YN04gJzjpk6nHxoUjh0T6w3HJUryXHaIpwXir5GIzXoOY5LNJxlpRUMm2YXZSmaze+EBVNXNPb9qS4t4OYFQinnG9soByXUV0gxKWMm+yoOJfkMikX9XSDd+GpCD0dXSbGmMSyOtZJbJ9Tcyv7Eo2f5eO426+lomDZpWIzbehjR3FyVpuEX2aXqURYV+1v1VhCiWneiu6g6geMPiSWQTortz1qHgJIBO2Srjno+a467BirJrBQYYRDAKdsTiF8mhkbRnSIZbwiiEGsFAn1C9VNCtt1boRrExW0PfNXQd3WQWWco5zYb++eWDTN6U72Tb0GUztwt+sxprpaORwIQU4OSJ12liYZPMpQ9NWmFJXO77F0BD380Gy9Y2jo8Spr6l6yycOw1/CjVq0kQnFJT1f1CrrTJW7bKp0GdrqF8Ny3zDBupKKqJE2g1r16yntX5g8aHfhKSxUg4U/7fLx2vhAaUgbbI89WHdQeL7Bd3zvaXml4n01wLnh5W9bmvTnzHURQY3rgshrM15UFnWHDgOpOwY+tsrn5TD6Jw5oO9q21WTptdIVMyqpOjU+I4SbEUE/vK8NKEuGQc1gB5K/NLThSUp3asIOJldeekU6BXo5kui1MBJyYg1uK2jrIoMZfwiG21yyju1sHdShsBYLxmz7GEB+6bStvWANZTY27wcec6FYdeuqSmLDgUq0Ylm2XZd6rgUPzKHa4Fhyn0XrSVuB0xwpDn21XUZ0zmTeia2dcQZHFWWyJ0AO/x+x7vRTOeSwSJ00UduoqxBj3lsB3xAnRTZAzCuYK8s3WJTCg4yFBbtCmaNHr6aDd8eVZ7yUlYM7XaqmSZ0XqoxYMeCt08BBOWELnQVgHmhyEEElW5BqEgIF7xOUp+bwqQYZcacpvz0efNzcuCu0mPPNofIkQ5yhRLBQFGDZmjZhtgexlJChI2TMD9E53/MQTWzjR1jublWRR2KwowBm40wWcqowC0sq4cSUHTt2p7WilFkSXK99cFvrG79yCN1UsakYCbVZAPZU1DTecQdkIjXFmzH60zQpZixo0ifnlRN8idxTGydrU180pBQ49cPQVjf0+hLfCcRvKqLeHWPJc6t7NhY6b0LxNBYdQDjZd1+HNM5NWFtQeENkG0+VSd7krMl5bEnaDCXMUU6bEwZPpg6tn61zONdWGsWMBpWuh4tDTnTZECejBM1xnI9hqdvrRyOVyPxITtEGIRDvAYXaXTXXj0V5cA3JdTV6B2FJnCWygEsrUlwVdMGh2SCL0dA3h5ogEUdyFK0tdpfU9uuH8AQwLXXdTKBZR8AJZjR0oHy1Tqo06bp27ha/248m1G7pNoCMjS6yFlgWO380LXdCa2qaBn2EWFbUVLirqgVAMheiyYev32LSjhpphao30paNc9ZiGXLnLhuT3JOfwtL4euz0rEulkSzW+SiSZdyKHOKzGUN34OTYmxBCcsdojG7y0KWKzHMxcFyy8GEVvFSQxWuEpQ1Nwt2sI3+Sje7e677iVGdXoVNimmJvaMkkcJwhRmuiOJbY00b2wPB9MuRS3pmTh53UmsvWQ7uotVDumSfbYsb1E1/aI1OY2XDMETN6bOldPQnQ5nUmDMFOVMQZpleyVWoV3Q2ze+UMFDqWJNOWnvbn26yDWC+WgayRutTotVXtihJQt3rAMcUMhVCb5i3Skk7wRh+46uVtRJAhqiK7EKhi3UbW7JbklDNzBglPUMYtSFXzldKQ6T3fY8RagVus30Q3DDb7Fu0FlSN3UazNTBhiresKgp83ePMig4/Yaq+23nFxxGL/SoHhzrJX9dYDl27FPnaEqYPEMkURvFVjiVP1dugj5gPbWmEJGwAsNX/SjYyE7/HIrRJIcCY+GlPo05nIHJS2LJroN30f6sCqPxrBPMMqNjgFz9SwbZe6W4iR9YbLDVYMQ3vb9m8DdqD3KOV5aOeE9pbRq3O4SVN7sLkHtEPKyJbJOu6lLv8GTY475TJYWfoPIQ3uVNFhFomBJFvFEovU6pG64zwuKkXNLu7OtWiTQAOtsvXPvK8/kj+nhhGMQy0ralNzRHIlqVbTgqjIjGgEH0oSHlwRWEaSQlImyNpoDed1LoTUOKkh8WSybi16j0H5pDlcYIQ4qzSEBoF//4CZpc9okrpcrpXfqdmR8F1XzfId9dqqgzcXMmyqkApM2RU86UP10cXM6zLRAh0TZQ9rTNEru1d7yCM9XFddH95Vu9aNA0WxrZpdjNEKXWr3SfJ7LgMxIDxyOICPj8SWXqmGoqusrGHQqLJUC3txSlGhj2pVmzuvQTpcnbn0z+M11ssOMsrdy5CBUkG/YG7tuB2e/oS4YAdnK1bp1EcOGq07jknSVZJ7WZLhNhwKpeJvTnteKe3yjNujFMyD+4tHufq1TggPrZtt3bYO3FETU0LqQ9Otxv+Oni3eHgkC3iJvOmQyL7+RjD7FHXBik677eFdiyT1EyR9m7HtFOLDc9PLos3i/9XdIH+5vhtXW7b6waZ2lC20DmKl01PAotSXY1nbd7CmNb30vyIqHJ1BVUceqmS20eoiVkRZKEYEcZHw+ETLPCBiLI0IZFKeK4g4prJc47xKYIw8on14fi3NVlmcpnIauLDK/1QjzuBfcEp9RoIOdL6OjCeaClHRVxB6zCtb7jNYrkWB+mtg0PCdgSD+gYNgaEV0lqmY7L1YnQIWcseokpJYU2O9pnQ0i/S26I70d2bV7OCEkydYTY9xBeZVWg4zilBGx50HJGL0moJk6wXXKEuYYoBO6XKK0kKnSOm4O085crXUZhIQwGdj15qzg6uwzD/P3vLx9e5kcPr899/v1fcsxfp/8/+1b/+QX829Pfx9MX3/Y+P3R9/h9g+uXDS+3GANHz4UWTduHrF/3/+Oji4798lDjvn56/j5ifU4/t2yOy1g7nnw7+g6+eD4YeyIK0GBpw/e3J/3zxveBw/onC01YA+fUZJECKf0I/4S+//x8zXx0JTSkAAA== -->
