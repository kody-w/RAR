---
name: "rar-cat-agent-skills-pattern-radar-automation"
description: "Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing \u2014 things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pattern_radar_automation", "rar_sha256": "ebf98f34af392520aac948ac4d8d1dd8e92f7cb247fcead99bccbbc4e0d1ee1f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Srinivas Varukala", "tags": ["automation", "productivity", "teams", "email", "content", "insights"]}
---

Pattern Radar (Scheduled) — Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/
  Upstream author: Srinivas Varukala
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pattern_radar_automation_agent.py` and embedded as the fenced Python below (sha256 ebf98f34af392520…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pattern_radar_automation_agent.py` first:

```bash
python3 pattern_radar_automation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pattern_radar_automation_agent.py   # or on stdin
python3 pattern_radar_automation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pattern_radar_automation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pattern_radar_automation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pattern_radar_automation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Pattern Radar (Scheduled) — Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pattern_radar_automation',
    "version": '3.0.3',
    "display_name": 'Pattern Radar (Scheduled)',
    "description": 'Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.',
    "author": 'Srinivas Varukala',
    "tags": ['automation', 'productivity', 'teams', 'email', 'content', 'insights'],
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
        "upstream_slug": 'pattern-radar-automation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8614d273b0009475',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.421, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PatternRadarAutomation(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PatternRadarAutomation'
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
    print(PatternRadarAutomation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOjyJbmX1HHS2U1WYnYIduu2SCxCIlNgEBSVVka+77vKrv/vV0RkUv1reruMZvHIR4C8ONnP58fx/XHizsOSd29fH4xu7RKJ7ff2G435m7hvnx8CcLe79JmSOsKUFhz6ocbdzOHYf5x0/tu1W/Weuw2XeiH1bBRUr+r+zoaNhhJbPo0rtyi37hVsGnqfgB3Gyt0y37Tj2Xpduumjp4zxw4IjjeNOwxhBzjOdTckm6arg9Ef0sdz7LcR3SL4ZkjAw6vITR6GzSZcmsIFSgOKD15RxxugUZAG7hD2P7+KLcdiSH/pB0A7uH3+w9Sgfs7y1k3ypPsAnFCX7tPMH3l82hihG/xSV8X6ZkUH/OOvv7iz24WfgHvCxS2bIuxfPv/6+8eXFNy/fP7jxS/cHrx60d8sMtzA7dhvAsC0wq1iMN6swPPP5ybsororwasgjDbvTx/6sIg+bv7933MgLe5//vxbtXm/fnt5/hljBTwSbobaBRYGQPHG9dIiHdZPG7aY3bUH3h3Gp0vdTT88nfzpbeZ3TnWz+cdz7MObkE9xOHz47aUGKrzq+tvLz5u6A/K68Xn/6cml+fDzp6Kew+7Dz9/59KOXhf7wZAa0/vTl/fmdLSD8TppGmy+mzu/fZYEESJsQMP/Bvuf1pvo7u3eXfHkj/lA3Hzd/zflpzz+Avm956wG+f80W+ADMfPmUgTT48C6jq6ewcis//PDz37H1k9DPi7Qf/ld8f31jnIAcAt56d8nPH1/D9/sGerftG8+/FwuyvPq/sQSQfxX3zVF/x/s1sv+FdZFWYf8tln/J7q8mQP/Y/Pq3tv13Ez5uot9euLBIJ5B3XhF+3vzxmiK//hR8f/nT7/8ErP9HNibAI/+Vw5fSrdIo7IcvX379qX99/dPvv/40NiCLAQx9Gbvir3j+lV9f5fzJg+9UH/48F8i/VHlVz9XmWw1t/qibf+v++QnAapEG39/3nzc/VuLzgjZPI74KfXPBD9XYA11/8OPPL/8EmFMBa544CYa/Q87mFXM2H0wQgGAswuDnrxD6/yH8Rwh/RpQVRYMXWYvnNrxqGbdPGwuAql9Xw9Mfb6sjwNQNAKCn9v0POLsBT08E/ppSv1VF6nXALf/xRhmlRfiV5i1MYweA2mCNV/7A7rB75ZsOnzbSADgDP4KEdn+rvubuR+BxUAD906yi9nMwfai/CXyOftU0cfvk+fwdx56RqbvgafdvFRgYvSL1N1EYBp7r50ArwCL4GpiqrsJnNOck9ZM/WbUB3Lunl/sNUCIFSQDy+9V1av0azk3U1eV38vS57rzFHmibhMDPGydxhw2Amn7jhWDxeNIAL/z0ympThsDHQMVvHu4Tt3lTpu7yrwq677H40f/vQ3FYPUsESHvV5Kk84AlKYACenEEIqiBc3uL6Tcv3SAFVSxCHtxj9Odjvlm5+LLH/+K161dCNny5/TYaieKLTD67ZgBoo32oG4AbI2KQuw/f0AXnwCkSf3rDkDay+6fJ5s2etDfvK28zTAlTeh/JrQb5W/uXPMfm8SYah6T/D8DeyT3E6JKP3Ka1h3x1+eVX0l/6VGfz+771Mf+meIPHL97qB/yThzRmfN//SFv6J6j03P2+QT9tP2+eQDADmmXzv1+fNWAGiNEpBeD78cP8eu9fYhMHHTRWCoWfmPNO0B7j1irdG+D24XzV9+nx9Fv5bb9rDX0m+uHHchfGT+Mur4f2nZgUZHb7xBu7/rfqWAO/F4QP0iMMeYGH9Q9E+g/cM51u0noBS1QOAwwIwBbKD56IUv7aAxdPcPnz5XI1F8fGlcsvwv2v9GrcDFGCsf3aKoEoAuA9p+PrkjkH6dN3z/s+Nt/Z64xbPQqo3z7LtgXo/YGq/CQCwhc/Ki8FyG3YfN0DVGIDw05L5WX3ABlB8G9CajmUYPFUf1uap61tr+FxMvq00/6rBawED5Anqz886/rh5dgUfN98W+I+bry3Xa19cjaCb/fXZXDxtBqTg3zfab/sKL3z5/S/UeO81/l6Jd3D5+Gqc69Xj8GriX9gEuHVhO6YAdp/6fDfwu9z6Tdg/X/Uc3vrwP16+4sd7lJ4kbzqAQv2l94FIGGQ8EAie33INjP2ff6m491L78lpqX9wfM+E5EQAdSpBgZuhFDB1huBthDEqgW9f1GZx2fTygAyQI6JBBI8r3UJyKfBB9hvF83/N8PNwGSBgiEeD3lqpf/Los06cyaIATNMWgARKFPunR9HYbbCkPAzNIn9liqOcGqBf636fmoBbfLXyz6Om+pgv7sJue/gMZ+mboHy8eiQPKA95L7Nu1hyHEhTHZW5IDdNgyixHhMXo/nb1ToJpMMAhKcNTvuij2hdq06oru1fkoiDv2IB1S8WgHUX2OfAkyPTjQcMCQb1alKZoGtmuZbXGUmbwDw0AhHeqLDEPQGaZTaXzQmGosmoic2uawWDV6S/LKHPfYsNdzs70Ktmg2/DAgSRFUHu4QWaPyyz6H9YC2yfVRuDfeYrRUZwgBHxeT6tRzajNNPGbW9dRKVd0nfN4X0qLYt/VgHMgZfbjDIiWcFGwZWXDSvrBOwqrgDn7HD7il9Phy01RxTy1ePC/15SHeUp0LCL+60nYTRoMZ7cbq4t2QC3wYCDvMYtm4CdsLpFtVMoeTIqiqbmUMEXRHR0krR+rbC+8UznmnPex74+AVk7SGsjj3Tu6wFIpvXCerjTr0fCsPXiHV6YNfsUfES+5qGgbUG8y+X1yY3/aNUHDIpLLwHu+OnRUp95vhlKKSdKU6CYIakOZsdoIDPbZapl+UXWkcGUl0r/clqNTsfiQgsW+ymZgLCrk/8j5NL9YYuEYh63e7yEWk4h2rqy4XEeIJVYH1be4IZlvt4oAuvQraBhrUamunelPvqRfMuKVXZdh7x/MS8lAotNcdUffsjOA8HsP0DpUWGy1hlL7t86sMUdOJ0UTBCB44Tx5KnyiviYVfop0kwDAhDa3thNQ+0/hLD1FHomptHuoiw21qdU9ykn3zvPvKnddbmgl2ivZhGUwGRdtX2puthwpJwQn32QevBWaklzLEURy9vxvkrZQZDybwaWQogrmTeH3qj7h7xe1GuLunNI+yqw7jDVbC2YUt1pqqwz2u35ThDju1PcdRwhy0TrkDWyc9Ex64c7TJQsnFY3M8SLxAHpJwBe5oYlNyBUwqJvMhyJ0mbI/EI86GJhdd7UymdDuDbD1RaLIcDycSn678YJ+IixwQcb4mCK0KebutkZOC5/VllRDicVnvgn4Saj52zr3FI2uZObc0clSRxDniVGb8zj/tCrVPzsajmM70basEi0YUdi1UVYQSd//qUTgdgj7Dhw8lCfvXaJ5xllZ62Y8vuVxpgfDo2T3mxgVb+1Qp8VgrTmvCrMN8ERNvyZPk3mH+hNIOl5Qs2wm7FudAC9/b2XbbPpy9iYTSyBcUG0vCnTRlA99HMUdKvUfsjGHvF6p9PtzsFTl4a88g9O4MJVM5FWJj8eqJzDiLD7H7DKtr7puJs69t2THwh3HhgtsFrDxyEscjRj4Sf4BvmSSUVnBGTyJl8R26PeUYGvSGLlzK0IMdrhe4bE/VbujO1y4t6eNRYkMjXS55iTScfINv/IFVhxily44ru6vSme59Kj27kVV4C3nbA79PVHn2HMOW7nPCdbvIRJGTkKrmwDjaUF0V1Vbnszxp/lDpARybiZrlspH5kx64Sn4pZ4pQeXnknMna8nWFZP2qHS+4VWlDXwsrNmuM1DYca+GNBCN1oyzh+GCgk3K06ZWoq6TJW5r3PbgOUUG/eU691HNY7yPPSANFWrQy41xH4dwb6ENzfydxqQblXksXddFz1XHRWIfSWESjw1sXs5lQRj0mOM5Jifg1KUYx8+Fc0V2p7tqRPj7SRJMN9miLVRUmzET26t7gqDVFLDfLDqrzEOtjOwbH1ripA24Zl8QLurt55YiCGnzC37WC1ZhJHl+Du2QdpNsY7Mh0t+daCdu1lMVuE/FUFtTOn80Kq5awCQ1aLsijhjMotZtYMr+bsmOTM9T6M/eAUJnQiYuXUCHXIA4W37Mm20Lnq6KHMlnlF5HkCq8gjnrdPZizUXBhysMGTLiQOcmiyVX48uB1ys7508ixd5+7txpfq238CFhebylJ1c87/HRLOBwPTq5+Ptr4YFLKTXN5KfUup0GhnC4fVo+Cu8bkA1hJ7dYMONKQIU+lOsbG7ud1VIuo4cwcawHmGkmcKIhwIuUKPp2v1f6SoAe1VegAO2e0QVzN7Z52wori1lMOEKIi+GLd1Wq9iIvXXIQS8SctHM/nLXXbdafz/YSZDRw2mXEpedqoQhYzegmyRzPLjntpm91YB5dvaPeIi9p7qAo0ltqILbC8HZFrBj9qMlpgo90qKDKHB/ZUjSSrzg+B3fJZNMekiJ5aZ0bVbUncCj9iQys0A6Zi/JCdsDDZDfg8cf7heLMeSYyiBuyEbKS3h8sdYoOkDts4cFarLSgGZ6rDFj4q15TRrS3CMLBS6ZXPUafMbEJWCfeJZWZhkR3DWLXnrpYpUhrMvLyZJ9Vwu8lsbcw+mU1KrnsfEdo2v9YAPLpdvD0mawENvXHmR3t/2POOSBxHB3kkNDq000CejOO9GQGyjGzBVKG9xO0RrK+GUUm5pYtc64NmY54XFRmS5dT7O+rO74aeZaKxzpE7lleJMhai2V/P+wrTyz1macs+rncKwPgzJO8Hf/TQAlfsduZmH2UIrLzpob2zjomPO0sc1zGm2Tsv4l1d2/t0YIztAQS/xuv9OgWC3XqGSGI7QUjNIUqguTNQsFY7t5oQla2LHHatLWv8sVFX/FiWGWxnpLFV9mJ9MM2O1q7IzVJctgwboqpJS2r2h7bXQgmf7ztDwnCEcwM108ugS9Ar6Cz5laAlPOZ6xYlr1bsJBjadE0g9n+Ip53FPCeaUn+3V8kM5n45dou7ZRq8K6D5dbQoPqJ4J52a08e4WD6C5y0v5cFgEypLqZKse0rMwt/dzPkGzYyuS0T6U29KE8nxQx92C1OfrUkhcCKZ2uSvpQb+Gyt64Jv0uOY+Y7sSHTDPU+eJlOOScxVszI1w42ACW2pnoZmOITqh52rOEh7Jnn7sKnVD0d5HkNdJIcutRktjpwSqzxJWNaKOERh53Yr4ONbcvd2ZOtzw3SjOVxcpdEi7Is0eNx04Zb2nyGIiHhUN6/tCl5XJuTdUY+PFBpnvFD3j/Lsjt40Djuiemg9iU+d6N5by7o1Bx8T0/NvoGFTj+KmumcyEXI9zuxJkaOE/bGScXMX1hGMPGgzr73HHnu8+rD5zF2WRQIVqi7uVlrR3yaMlLZdCJnSnF+W6aimxdWj22vSatbnvGaXCn4YJZaS/MzW8EDNop25ge0N2cjJOCyTcH5Sydiz1MPNG2x9riFGSGIGHsLZWz/X438atRoyP7YE5RoXlnRB+n5GbD/DATx/v5XNf0tX7M6fG8c0Q+xpP91tlpzmOGCsvYVme8BYgdEZcWhcvWIVJWxZKj1Z0DoZTg9qJfD73iGtd2T5r4pY9lKV1d/ZKbpcaMxKk5V/q0V07mynbkwg59sWuPGVfrGV8r50uqm6eg07MkYOw5kCSKLM5dlFz3nNUDQCVuZkPlcCMPElQgEfHI8qCPigLsNwMdtP5rWjc3xyGuZKlwfgKnZVti175jkLEd7FjF4yAoLk5R51oTz1ubyUWOm0674IiZ8cL0gu+6uGAb6lVi+pOHyaE3x/ecVvlZYuyDa+9O10uTXA63Xp8c+cL3t37V+963t3nVXkzK292lOnMwTzdrNy36qJvwygXtc1wKBEeUZB6X3Dk9kNbFC/i98ChuBbIEi4MZjk/AyVSkxL62ysdU7g811TnlqTuqZus44SGKLV+Ybs64vS/u4qJnj9FYiLnV3tAVvtiW7iJkwzhpBJL0qMi4HeQHTog6PQAsxaWobBUV/DKUxt3qGMYa3IN4dNQrNOogadm8ls05u9SyoNFidrdh+bjv11YcKnzlVM/CSJtN3Luhkpels44lC6MTC/aJJ6ooabOf1GRxpEN9Rc8H4gJsZrFUX6bel7tGVEah7LlghwSoXsIWkZvzHGX10YHVqfak6LEe1B5B0DG2svPVF+DttoAkZgwuy4pMAZnyD1Ht9n4atAhqS6s4JaN87feYujKZlkMxUl/g+qZI8BkPpkY4mrd418zoQLMclywsUWddCpEaCx9z3SCRhg5krdqRuLMfL7lqQoxV685jj96nHQphJ1cljEzdewK1G8z7WMFaj/GV61CHIA2xq3K01B0O+97UddO23ZYKDtZ8g0v0EaXbRQI7vDYt6EubNfJs2pQCkY/e9KryqhMD+rhcuWu3NYcbrcmXqFvQsomKB4yKW15pQ6tc+Z5FhJxbCIjCIXIA9SCit9QVC6rzg5sBksBu1vvgQkGBhgeju2YnsNSENpFp2D0PHwxa3JlEvNN7WHYCPbIrvIxSd8xl/+YH/V2vK5U8lofiADbhHSdu9xBL84y0JGEkMJJGSjHXEvQ9nQ5FTkrHjJpPvLwL3SbmvKWThYSSTD1qt0VWYhXPJZQ5dKa+RiR+MRmoUIlw6ujQYHkm1hLGPJZGvZqFHVA1HZgQh+0tFm8n6cHVc+4EB/MWXDSBcejSFmx6LCwh8+D1sT22EJyL69U9cAETpPcS3xNoMG/dE3o/gDbrpqxTM9OgzyGB8xHn5lL9MgVJOl6HvgxIhIhXF5H88x2rzqKmtnJAalrv1VrEdQjIYx9qYYxBdL/nmS6Dtp63ZlVA3lQGQ3rdPRhod7exZiijlXKGVOYumnJJtUPdJtea8cdQOdHsKkPx/jGS5FBN4k5gISOjj7fJuplIrupSaN4N7kKhiL0VlD7cngI8PiS6B3m7m6cTmTPFqIcMmnsnL/qj7cfxAjByWJJVOVy68QZhweSG6/Lwdwel2JbeQd+CPRoqoKlB5aIGX5kDOsI0J68O13ULxuy25zLvrzl/3nlLYvEsgpsp4kaXqe1Slaqh+qw4LYlk8ZVFyohJ0GMW9g/FlXfBPjglKy30Wo9nlPSYtpDRLYlku+fWGO5Wc2iSyR6WdstLp2lsnKsTrWkG0Vi6Ux77c3hUosGlS0HMI3sh971MrZ1h7aG9qtShrh2255s73qUdldBb5RgdTkO3Dc/GoRJzmMttEQoRjOxR3TFXOeose0ZnZOfant1dS2WF0XbEUzrl9OtZxlln0naOLvDHNnNESoNSzugk/TbDcm5gBdeD9pi1RmeeLIMRUTsq7WaS407DUrnvYUW/bQ25xJDaQvOjdEaKbqE6/O4glXZVCcG1JhE0r5VFFg8zHeLrtcYJM4Uilnwg7a5cpUWMziMXwwNT+1uauZ+kIx51EkrJl0qsuvlup+5VbEXRqmETm6+Ytwh+JHkoc6/EdCLonVs2xIPtoDvsSXlJLaQxCn4gFkXiCHdY1vKTjgeKzCfWUSUOfDcyizlA3JGRnHO3X+vFwAMQ7MPdIrErJNikYcBgm8BRCWIImgI3PdriBJ0dO30v5hZZH6T4SM6qy+kPqRmvRoZCMHmFZQMjtlV0JPfUlitO42tfzQyj3Noj2PYFmleKXqVEV5FqKqIAHep1huQm7FK9wM0rQSpnevaECbvm0NU8GpV4SIxmn7i9cWWJoL3AZBa6MdpSJ2memZM99mEGvOE6CaNAoQlzFkfRsSk+cEUtFG3s3EtD3/3rY066G5Ftd8pp114L6XwybhGSHdv9Y6kK/6GVK1HynHQSvBhg4a0ZFp8mZ1m6EQe/8vZwqF1brUHcFexIUTaql60q0Tcy007crNsG4uE3A0Nm+nSFx4hyaIZBmJIGnT4fzfbOBLtE4oaaGeStKuNcobROb6yGH10Vnl0NhwyLDY7aAQvwcbqQjebWeufbQTEx/IxF0bo3NaaHjDuKjltoKSv/gMUwdo/G6zh7DjP09NItHKyeIyeraUKaPKtaqLOiQlXVMAQzitjpfFyK8lE8sngSZWLfQD0/xVpn7Fg2sMZoKdE9dWOlaqzLE5+ucrANdblsXOgYpMtt9Y0HcsmI6zkY+YEXhMn1r4Sp5H1RBiF9CfDt5UBPtX4feml4gHRAoD7BL+GWmPSMG6vF267ZAjY06zmgIoFkwMpsc6corvaP3Xq9WJeVYocGdTmWosQxtCsYVmDuWGNWfMqpyLq5sHtUF62hqQbmMU0KDl5vHM7nizZEy1XNkQPW0btm8E6PBcdYlv3Hy8eX52nN+5nL331rf/s8/6lZn1+6/599cH/7Nv71qPX1sAPQfX6V9fl/VuX3jy+dnwJF3k4R+mKM3z+9/9czhF/+7rjuOW3th7D88noEvAxfz6AGN37+IunlT6RfD+OndHg6Ynie4j9PakrQgD4PZ95OkV9ef1GQxsnQP1V8P90DmmGftp+wl3/+J5M7d5AvJgAA -->
