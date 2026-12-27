---
name: "rar-cat-agent-skills-linkedin-content-system"
description: "Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/linkedin_content_system", "rar_sha256": "4e44f9e7632bf4d517cc5039fffb186d21d87c45d9639c914a79bb779276efb5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["linkedin", "social_media", "writing", "marketing", "content"]}
---

LinkedIn Content System — Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `linkedin_content_system_agent.py` and embedded as the fenced Python below (sha256 4e44f9e7632bf4d5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `linkedin_content_system_agent.py` first:

```bash
python3 linkedin_content_system_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 linkedin_content_system_agent.py   # or on stdin
python3 linkedin_content_system_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/linkedin_content_system_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/linkedin_content_system_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/linkedin_content_system/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
LinkedIn Content System — Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/linkedin_content_system',
    "version": '2.1.3',
    "display_name": 'LinkedIn Content System',
    "description": 'Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.',
    "author": 'Simon Owen',
    "tags": ['linkedin', 'social_media', 'writing', 'marketing', 'content'],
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
        "upstream_slug": 'linkedin-content-system',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '98bb5eb003a961be',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class LinkedinContentSystem(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LinkedinContentSystem'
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
    print(LinkedinContentSystem().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/716abObSJfmX9HcL+VqXGYRQuCON2IAAQKBEAgEolzhYN/3XRX13zt177Vd1V3VPRMxMfKHC2RyznO2J08m/v3FHYek7l4+v1zTsq426hxWLx9fgrD3u7QZ0roCQ2wXukO4Cac0CCs//KUIg42cVnkYiNWmqfuh/7hpurqswd8qnPsiHIaw26TV0D0fuVWwKeoq/iWqu3Lj1826icDsTT82TZECWZHrD/2m7jZB50ZD/wkACBe3bIqwf/n8628fX1Jw/fL59xe/cHvw6OVNeVqxdTWE1XBd+yEswVuFW8VguFmBTU8zmrB76gSPgjDavN996MMi+rj5t3/LZ7eL+58/f6k2778vL89/+lhthiTcDLUL5AYb321cLy3SYf20oYvZXftNFw5jV/Ubd9MPXVrFn97e/CGpbjb/eo59eFPyKQ6HD19eagDBfTr1y8vPT3u/vHTj8/rTU0rz4edPRT2H3Yeff8jpRy8L/eEpDKD+9PX9/l0smPhjahptvl4vHPuuqwv9tAmB8D/Z9/y9QX8X9+6Sr2+TP9TNx83fS37a8y+A9y0xPCD378UCH4A3Xz5ldVp9eNfR1VNYuSBxPvz8T2L9JPTzIu2H/yO5v74JTkI3AN56d8nPH1/D99sGerftu8x/VtuAhPm/sQRM/6buu6P+SfZrZP+T6CKtwv57LP9W3N+9AP1r8+s/2vbfvfBxE315OYRFOoG884rw8+b31xT59afgx8OffvsDiP4fxVzrsfNfJXwt3SqNwn74+vXXn/rXxz/99utPYwOyOHTLr2NX/J3Mv/Prq56/ePB91oe/vgv0m1Ve1XO1+V5Dm9/r5n91f3za3NwiDX487z9v/lyJzx+0eRrxTembC/5UjT3A+ic//vzyB6CcClgz+q/D3xkH0N075WzeOGfzZcQQFN/8/2bIp8doQdA5gTa4w4Y7G/r908YApOW/43vjdcBZGyAT0Fna/4nHNuDuyXDfQvalKlKvc7v1399mRmkRfpvz5oaxAyh0Wn+V74Koda9y0+HTRhyA5K5LQcK4X6pvuQGM2oAE65+BKmofeALw6XeFz9FvSBO3T573P3gCJIFfd8HTLV8qMDB6RepvojAMPNfPASogIvjm+qquwk0dbeYk9ZO/WLUB0rv1KX8DQKRPB87Vq+vONTCzit+c/H16+uR1gCIYfYA2Cbvw08ZK3GEDSrnfeCEg5+cc4IWfXkVtyhD4GED87uE+cZs3MHWXfwPovsfiz/5/H4rD6pmCzwA/kTzBA5lu4A7AkzMIQRWEy1tcv6N8jxSAWoI4vMXor8F+t3Tz5xT+9y/VK0I3frr8NRmK4ln9f3LNBqRk2b8lI8jdfpPUZfiePiAPXgv901utvpHBdyyfNyxtbOhX2dc8LYp+86FMfZDbdTS8Vpb515h83iTD0PSfYfj7tE9xOiSj9ymtYd8dfnkF+kv/Kgx+/1O8L/u/vKfOL/1rEcJ/UfDmi8+bH/3MX4bfc/LzBvmEfkKeQ3LqP2v2W/V/3owVmJRGz7r78Kfr95i9xiQMnnUMhp4Z80zPPgmDVx7Twx9BBVDqEjDM09frxls3b01VD3+b8tWN4y6Mn5O/vhrcfwKlPyfhm2zg9i/V98C/F4WfgCYnBKTR138q1mfQnmF8ixKIblXVw6YHQ9UAdAdPso/DZ2dVPM3tw5fP1VgUH18qtwz/m46qcTswASRG/+y/QHEAzhzS8PXOHYP06bnn9V8bRvX1wi2e9VNvntXaA3TfPPiKOugApGfBxWAVC7uPG4A0HpJXQ+Zn0QETQM1tQMM3lmHwRD6szRPqW8f15OjvBP5fEbzWLSCcoP78LF/AvmCx/bj5vm5+3HzrZF67zWoETeKvzzX7aTOYCv58n/u9H/bCl9/+Bsb7Ev7PIN455Y3nXa8eh1cT/8YmIK0L2zEFbPvE88PAH3rrN2V/vOIc3trb31++0cZ7lJ5T3jCA+vyl94FKGKQ7UAju31INjP3v/1Jo3yrs63uFfe2/JcLzPUBv2I4AL+IhjkdUuCe2mBfhwQ7d+/4O2VJRFHkoSQQYGpB7H98FFLGlfArF3T3lefs9he2JMPJ2QN5bogI9ZZk+sWABviPBhACNQp/wSBJBAmTvbZEAJXwKAYrcAPNC/8erOajEdwPfDHp6r+nCPuymp/tAgr7Z+fuLR+Bg5hHvRfrtx8LQzYW3crY0R6hCyIWBKUZJj4ztDetoM9N+fcguFnZUt7bo1R1PuM0fRCFRGU6cDyp9ktz0xuCpsYurNfApeqFpzSy6goCu6hBauiY+LsaWwqFxcuDUgS5TBNcNjPcXZ7mbdXC8ZunY6H3AW93RSpnL7nRGpLDdX+/putzuXSSRatd3Hr1V85IzpqpZvP3dYYsLu8diCSbPl+Q8odgpKkwvX4tEKWBHWCKd46VCVJJcts2VMy4hsk3TbqlRXjorknxD+4yXWT5ttz6e7IV7O2VnrTmWD94V0S2Hp5JzEHVrKalpt1IIVuwopCE7SsExqtxBl/26NeJcNhw+96lKWQhyteYFhi3Z3kO+5+hKWmOigt34MrG1RSXM2rHxiYiR1EnHfWjuq5JMcNaVKeochCdMNrz8FBj3h9JDVSPxClfeSrg412dIvtxTe2A6ETqQt6nHpBO0Q2PB4swlSe8Y2XiorR/ZtjeFrX3HKZp4YAxd9NeoPZfHfiYf5+2EOderfLKhsC+iQT5zjX06Go5zLRgHn/YObtmXU6wAZe7Vg5R4sIvr/eGuckjA8rzSA3xtDAO6XrDCbfdarnnWHTBt4k2rD6XDOSE4S77zxBE/2hQjqfd2b0euzjKqPOyiKNEefGVGmsg4RKZNKUaPcUYrMR7YHhdmZKlfzPtOZMsDeuHGgS3Twt/lKosdTzfOcABxG5jY6vxhRP2xDSZ9Cw9wYs2P6UyIN5HAlYVnAi2CCY50qIlaCiQsHQuOQILMKXu/sGoW+RgfRmqonq7ZNYLgIYRTW82ckwA0Wss1VVBDoxEqiv3ZUioxi5xzf4luKtrXdcMKfr3TcFKjc/ZKHVvi0c+WducUS1CRXrBCaWlXNJNYIZWRe3qxEw05xvvzNMHbeTeMjwyDIL6EIAjOkghRVT+kbNHs6Wbg+J1AX6Vtnvv76soa28N57jSl83nqjKtcjSHKNNiezZainmh6fmtqWkrT3sxggt6lpu2mciCerFJhakOiTcnpZm7CJBbXA71N2O01QWkb48VBx8juYkT06VKrGLW2N0VCrlJfKw/BccRDtbt2QHzc8S6VB4oqAiBlTgSmIIvoqXbVc7ulWC7GQlCmeMwNpBXac2lETpBE4Ygq1gwLRiM0Uj3J7LEZC06QIGd/5S5Fs5h1gd1BqV2GAx8bSCxsM81C7+NO2CGr9jgTq0tdnAlr1lBcrJvmPDgjtq+CL+Uy3e8whmMXqFMh72g9ul44lbgEHRMV2xdQhEtx7sx8TQ02TbmKj0LzfnfmuvFgxQ+Ew0uqs0MtMU/bu8NPoIW9QQwMBGZ3A29EGK07ZYkqR98ehTwlnZuv1+2qcr53H5ckg8f93T6kyS3DahrVeTa4My0Rnwsr5m/aHn/M6OITKYZRNlEho+Mdt9SDvEqk4O3pcusT9aCZcAftTryqINZw6tBjpjzK08UVajutyQZOY1XWPP5OHuMZbnEuqnMBKQQaVyYGMLnH6ohRnczM5IIwc1uhd/dce22iE4atcSV49xCV91h+J92cx7talM9CXEhZKtuqT2kEKP37hWtlj0Gyo5R0I7dobcf4RVngldjY9bSnQwTvz5xgmvotLfND+1AP/v0khTv41Pmyh3uXbhmYCyW75ejAB6ygzAd2HkjEGIudHXNgMT+goL6KvQk/LMBeLT6y4vnQ8LfpOuWDb3ktxhd5yHMHAbFcJ+8HOB6JqFdHrfTrOwX2NQwF68E0qUeWxVUHtW8gclcz3YW5NYZHM5FamR6Hq6TQZRuRmEduiTq4xqjS3+xGhtKl5fDTLpdzer1oJCRJ/kVTbqgkyBNJX2Bz8VEp9tKMsrIaQbUWxkVMVBUrWWu8ggb/cNPDvMtKnmuYEEuu83263egHy+s9qJV0YmUvZVyiNyRbMolUK437qIWqlMpmvJtPKpSiXZkbqUjCWHI6GyXpQ6oNvHwed9z+wuzujKXYS9UK8ehdV45k+5N7X0tHLneGLak5111sFTIE+YILoP3tkbwJkz7La9FfEe+EH7Tprli8NykX0SuDtIyoVtddCSJBcaAubBK9JcuQPsHTtrhWJXNAb7EZc5yXXM1Rdqe+PcPjzROti3A+d+5dr0uka2TKZNtHg0jHysRB6KarKbeHRFMGWYgfzFpBezc70Q+rb6DJxhoJtLCuFPOUkcKMJcmSUuOYveDba+h4HUMzpOVcl0evKYd9Rj5IvShO3K08JiFelaaLjQsT7g7mCjVe5auTUPMP4LyQtc5khs3Y43xz6ppWCVTRoFOa+ZCLFYRi5LgzNytWTVeOuipKmMQK09CkM3NK5u3oc8CwhICFpSmR+p3Erdlr5ULaiRF+TNhCr3nAVYLpTg9OaJy4UC3Sl/pHZ4rZzUof+qkszMbhb6vehFomqW4iIpd6LUAsxSt71uYxu5D+0IqxZ+pCPfsMbzpn6QoaoLnnykN84s0Iqlyp8ZHrI/IheadXdB5h2ZGjIxE5SbuHzt22I8GI4o4WTnuW6fRsyE86y9e23u7EE5YkCY1U8or32x0aMsKC93Z/NIpQNmTODDwC1iUHC6uVG0tbZ+tTGNReYq4Jf6LqUezntFWCiS/EOvOp9Qj4kA0VXhNqZu19+MYdq4ZNKPuUS61K6Bre4mnutFKfbu/hcUboThKxa7C6oYa2/Sr4yF5bMr9NTfVKznewUgXXB9fxt9GxIE4R+L7IpnTcnhBWw0Wm2gr2auC+khQLc0diybUokbGtI5Fsm7gPRD6fpeN6Skf/NB5vI73vQamKzU0bruIy0OGDSFfFOT+cG4nrqLm/7y1RneOctRgztPouhuUywwdxut9dqnZuj+PpJLNy5B3uyAHWTNepLCa2DrLo9tzE+ThDNIbqeUgy4/RatYEOQc5S5xzU8ISyCEunkTl6xsQV7FJDnb7ucslnV6ppUHrSW1AMGmrhp3svtph9QaQuPSxb9UDz3n4ig8G9BwqpLjN0lxe9Z244gTUXc36wayfeI23Lbw8ek0D3W+dzHVS0y5Gq/Qr15lmAkcoMHEG7lO6hIoRU0dtLo80pn9fXek4QNKzweqfGs32zlEuHyoWaDyizXmY+haXMJQ6xtpOOXjcKZ65FEqMPXUvjTaZo1jqgvU41TzxC3oWg6Wma6kQWM+5H1JKwmDzlN9/ok2Kve5NLkpe+tZkuuehhy0fkqQau5WaObzoRbm3qEKJ3Yu/BZaoYJbraFpUQBc1acH1ijX6YLVRAdqrO6pkhNdf5zFoYNGzLGo0ZH5fx4aThgymjrEYgXsDYDTMi+/oqtttyblWbE27LFMbOySd28JFtpLvH4RpRsmDRaA/K2BupKTzwozta9XFZljZY8rUbJOk2VSTCup6RoHUc3m+Ul6sptWJkNJs90q9tUh9AD8Fs5YY+JoqMlvFMNIhctqCNN0SKgseLkwWn5DbFbJLAp7EWQ2NsrrgYl4ObAXK83pMAhajB3enYrkG9IO2Qipnb/hEMeBOjnnzj0mhAd4jQnXPL7m6R3NUPa4/eHUzObNsP513OikNuxQQcmQSo7tTJ9Nk18IWfRYJFfBpV2MWYEhy7RSuhdWKbtDtCiR8WQkGFJlql/wgrzuWkXXyB7fhA6nywPkLJsjCE7LgDcjreD2RzqKvYQ494rl747XoQbMWw9DEmoL3wEIPDKt3vl6Q9dhEDtpO5CnxNkxgDnzXD1YQogJHmiNzRnEL2y3JxymTZ8+fmFLrn9IwVSiPEN0iWW24+I76hJnXs1C4cG+oxNgOlmrt8B7aVCO6pIZckNRn7+XKT6EwQo/xxxFEPgQ334czRGMQ1Lx3MSUeRY+donnLR9lFUnC2yXtBESbt82ygzASkkwsGhuj86dAjzWkWC3Q/FBMGCmvmSMfwMib60xxD+KrJ+FFzNKStMngmv2MhXW4taDJ90d7ESQm6Ku1SUou1xQb1s8GzXLSB7gnDvrq3NogbcdT6YlnY5TriWySPmQ4rnpFLt2uMAMHHWkFiVVKLdHrN5MhCCUGn5bbKLSQfbKhkWDXM7kdpKazY+Oj11WLy0gKT2qCVLtmBLDsXmVhzuB26nTA/aKePrfJyzWvAvK8Up9b4uoBDsmuciqGQGAZulbbyKPtujOugfMwc7MNgch/0jOVVDpSjVASk8HfW5SzXXxR6u7ceCT5fL/GCQ45wOt123U7jGskfsfMx7naLTh3rPZiv3K2599IR8qJO467bIWrdTgpT3OooWy9cDAwGNi0LMiDd1/ZXdclFoDMdM1x8ifuHrpDQp95hx137l/FP3MAywBTikKj8fPWfyB+h+LqmrwAkBgi1VfL3CYWZMApF1MxRcK2XLBRVDjdE+CSrKB8E1ApPd1wbTB+OQEFqrLp47kIqyTZbTMuh3N1mmXJsp/naiDl3xQBM75jVSFMYZStidx2Q6fSjucFoZpzCz+gS/HOMU7CXPVOAE4+FwAHtHX1xwDav9h4U9SJfv9l1ZhAbWh3WGE92+OXDNFic5P9FRdV/GAXKCmjGFHvr5OkSYtTwCHibFuWnzYV6yaaA0sK2bTYgk43FPDnvDW5JabhCBmy3SMRfmrNLN2crQo3uF9+p4bkvQfKuFi6Oa4hy3YbDSWGvCXEp7RnYFq3Vi0N2gkGu/JRXTgu4pc8vd+m6ZkE7UNur11sCkQr09BSVqI2MNZxU+2+F81NGigZBu5UxXp6xjrc6j1vq8IuMcsiY4SUQ6E6vBFuwhjKHEHZJCvVsNxdeLyh+hSWzPCFVHN6cPFSpX4bDqmCJ2E7IeO2tQdhk83KKlAFupcIztmSZIHKwopla257s37AnxLPQxlWXkqAuQdZmJikwu+JaOlArxnBvkWAk5ssM+VMb1QS5UvHCQF6mJSmh5crCs6AjVeuFZ/s7f5kGjkm5rj/6ltYPTCWOosMqKk4yzh+5i1YInZkpAgX3BgdliycN4oHkdVwnUG14/XH0LGpPCAq0XcJyjGpQcMVEwcehujicPLUlXgiuab92qOrE9b+979ho1jjThmaE7gXtLruFqDIdslA3W7WXHmUQcjbARkMAsXRpnCRzrxsoXgxCQeH+KVBSKT91V9fa3lbyAXoYz8QdUPdwuqxal9EnR1S9t7ad0VdForZB9au0c6+Jt4SCiqWOUXeW9XReTFpotIRy06ohh+NiEeG46SDHevTHUqcBLMB/Th4sTHfCmIEYRshcpqurlsD/0Fky5xi4Qb4J/D3khP/EtcRoTY2/uIiwP2xRrZVWe4518G1M/89Cbaw3kOF41+AEz+77XLSSl7ntpPXTpthiNo80jlAgWyDslrqxmFbuMY3JMZU02THvfLWXptr1dBJyWjnpHqmCxPpxHOUmfBygVty22fADr7mPZlpVtdEmkGTtB3SX8ITK9xXUPxELXcOeeIfsClqZLMxPbqlabwa5NGO9Wpj45rj7x9rreHlAU2cZ4r8WRZsY1TCKS1cdL7M9wqOvDPpA9VGqzsTm4WyHaRVSJy1O0IsYxgSKxfwCet93HdmSPs39M+6O8xc9NgI2gVcATuNTO3YP0SS6aeBnf1RbDaA+SJCE43fInDr9undXbI7bMQwmyNVkb529inNJjg17wh8cEJs0ZW9PgWc/JSvxSDVvzHAmjro2OKu72JweaagFlsZZNY8i3d7qS90UZhKQV4PntSE71xRl6MXikMIFCgLmsEGmmS3YYq8VDVmMJb/p6DfYXnqAeEt4JGsRAnJUhbV3uEoyxjQE5Msv27JMdvId86GDE5xPTPjKKTjKozrdtIFdgd36OgnpP7MnL8X43z0OU2XI+HeMtSRcXrMiDHqVp+l8vH1+e31Dev4T8wxH426H5p2Z9HkD/PzsHfzuy/vbd8/UTROgGn191ff4fkfz28aXzU4Dj7Wi/L8b4/UD8Px/s//IPn86eb70JfX2+DN8+Cw1u/Py/N9+98Xrs7qdu8bUEty64nbt0eH6z+PhSul0evl+/i39Ce//S9jzb/4R+2r788R+i9OB1bSQAAA== -->
