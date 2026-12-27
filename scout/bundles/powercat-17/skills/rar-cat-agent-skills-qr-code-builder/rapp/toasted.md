---
name: "rar-cat-agent-skills-qr-code-builder"
description: "Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/qr_code_builder", "rar_sha256": "4ec83cb370d4145721b369b4404e4f1db4bd5134a66a665c1d9cec7474c6f193", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Bobby Chang", "tags": ["qr_code", "design", "productivity", "assets"]}
---

QR Code Builder — Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/
  Upstream author: Bobby Chang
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `qr_code_builder_agent.py` and embedded as the fenced Python below (sha256 4ec83cb370d41457…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `qr_code_builder_agent.py` first:

```bash
python3 qr_code_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 qr_code_builder_agent.py   # or on stdin
python3 qr_code_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/qr_code_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/qr_code_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/qr_code_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
QR Code Builder — Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/
  Upstream author: Bobby Chang
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/qr_code_builder',
    "version": '3.0.1',
    "display_name": 'QR Code Builder',
    "description": 'Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.',
    "author": 'Bobby Chang',
    "tags": ['qr_code', 'design', 'productivity', 'assets'],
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
        "upstream_slug": 'qr-code-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'dbc4a267eacc3c9e',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class QrCodeBuilder(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'QrCodeBuilder'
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
    print(QrCodeBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6aZOjRrfmX9HUF7cv7Ra7oG+8ESMBArEIBGJ1OzrY9x0khMP//aaqqrvt99qzRMyXoSpKgjx59vPkSbJ+f/HnKWuHl88vhzYIHhsm85v05eNLFI/hkHdT3jZgTPHLeBMMfhPF0cfNGPpN4wdVvLnom7AFpJsP2pn/uDEs8Edjjx83oga+2dxB+3mTtMPG31R5U4In+S/H/COY00x+OG1CfwDs4trPKzBZMT5uuqxt4o+b2u8+bsC8+BY308fNPZ+yTfuqjF9txszv4vHJpWoH8Fm1aQvu/Nfxjxug5Kadp3jYJINfx5+AMfHi110Vjy+ff/3t40sOvr98/v0lrPwRPHq5DAyw4TDnVRQPgLp6euDzS/cAjmnAfRcPwIYaPIriZPN+92GMq+Tj5j/+o7z7Qzr+/PlLs3m/vrw8f/S52UxZvJlaf5zi6KmfH+RVPj0+bfbV3X+MmyGe5qEZgXfGacib9NPbzB+c2m7zr+fYhzchn9J4+vDlpQUq+E9bv7z8/HTSl5dhfn7/9OTSffj5U9Xe4+HDzz/4jHNQxMDfgBnQ+tPX9/t3toDwB2mebL4aGse8yxriMO9iwPxP9j2vN9Xf2b275Osb8YcWxO7vOT/t+RfQ9y25AsD379kCH4CZL5+KNm8+vMsYWpALfhPGH37+J7ZhFodllY/T/xHfX98YZ7EPwv7h3SU/f3wN328b6N227zz/WWwHEub/xhJA/k3cd0f9E+/XyP4ba1BKoOK+xfJv2f3dBOhfm1//0bb/1YSPm+TLCxtX+Q3kHaj6z5vfX1Pk15+iHw9/+u0PwPp/y8Zo5yF85fC19ps8icfp69dffxpfH//0268/zR3I4tivv85D9Xc8/86vr3L+4sF3qg9/nQvkm03ZtPdm872GNr+33f8Y/vi0sfwqj348Hz9v/lyJzwvaPI34JvTNBX+qxhHo+ic//vzyB4CaBlgzh6/DT6TRN0+o2bxjzebLjMIIvvn/GV2fXt/zvM7x+yvHbrjzVXc/ba4A+J5qAP6btwUG4N6rrlOWj3/Cwg24e6Lkt7B/aaoceGJ4/OcbZZIDP7zTvLlyHgCY6nv9zUwQ+eGVbz592pxebR5y4DH/S/Mtv4DOG5Ck4zPYVRuWYPrUfhf4HP2maeaP2fP+B9aARArbIXpa/aUBA3NQ5eEmieMo8MMSaAVYRN/C2ADnbtpkc8/yMPuLVRvAfXg8+W+AEvkEPu7Nq+vOLTCzSYEz2/oHef5cG4AW0RwCbbN4iD9t7MyfNgAOxk0QA4B/0gAv/PTKalPHwMdAxe8efo3iqzLtUH5T0N+AZMrT5s/+fx9K4+aZxkDaqyZP5QFPP/In4Mk7CAHIzeUtrt+1fI8UUBWkWPMWo78G+93SzZ/L4D+/NK8a+unT5a/JUFWv6f7DNRuQX/X4mmvPzB43WVvH7+kD8uAVLD691fsboHzX5fOG2V83+1feRplXFSieOg+HdmyT6bU6zb/G5PMmm6Zu/Lzdfif7lIKCmINPebsN/emXV0V/GV+Zbd8/+uGXZ2X+ErwV8vYvjN988Hnzp4bqL+Pvyfh5g3yCP8HPITkP42e2vV+fN3MDiPIkB/H48Kfv78F6DcYTKhpQwcMzVZ55OWZx9AqCevwjmkCXtgbw9HTyYwPUeevqxu03kq9+mg5x+iT++mrp+Kl7gBSO33gDf39pvkf8vRrCp0lPjBjbP1XpM1rP+L2FZ/NEsXbajGComYDs6LlSpK/tWPU0d4xfPjdzVX18aQCO/E0b1vlPgAGZMD6bNVANAGinPH69AxULVAJZN73e/rVZVd+h7NNG8J/a/qD95sBgjkB7A/Cw8qdn5/IRFIYfPZeRJ+6B9jB/Fv9T1enRPXV768+eiP4d7v+73NcKBdAStZ+fhfrKHvz9vso+pbz1Pa89aTODlvLX5wr/NBaQgo/vtN878CB++e1v1Hhf8P9BifwJEk9Yeav3OPobUwCTIe7nHMDpU40fdv0Q177J+ONVvemtB/795RsuvEflSfImGhTgL2MIFoctSGwgENy/pRQY+5//rZL64euzhL4G3wP+pAe4hRIkmIDHIYWFAbaDIxzBiR2KBBhJBzgO4zGeIFGABxGBYLhPkuCXCJGIDuNwh+/wkEwQGgP83hIRSKnr/KkDGuEEtaPRCEnikAwoCoYjeBdgcISQIQ1jaOBHaBCHP6aWoNLeDXsz5Om1bojHeLg93fb7y7t9v78EJA4oBXw87d8uZgtZfuBoxSwK0FBBBxwjL5VSwDt1ZwUeVotDHCPUat2KAvWkeBZEkyk95lgzErHn6/Njjsyk1CHXIcSmJvcDKfPNhMhW4D4IfZDF86GN2C0dsXG6Utdke2ud7SmXx+15NeOi1TPHalGpGKxi0PcNVdUkdzt6naJHXj/qcwkJFmpNWYAZBiNiD3h7psewMprMIy+XLVSw+DWgo7whLJ5QOvcqJqg+OrB+MDyDPXkMgikZt2LTGS97yjvrxvXKGyAyp8W4Z24/YeoJWu/mimOmpBPjYhvnaFVPuX15cMjoJQ5NQC2iPu60tjhztEyNuo7O7oFC9cmuF8ntqKQZpHSNPTn2Ei1peopWz2VZL5zD1wOXr/tucJurBHM3SDY69VTubHp7Chr7nuOPWKYfBkkho107J5NUV/OxwvTpRJTlo1vJKylEuUZdJbTESs06SgIZHI0Yxpba5kwvK048MQSLFThxOXL9YoZwvNAecUjVh6gR3GrsVLncRbuzejshdUip4ZXuW3obcWP7WOwHYndGwhgOHhBOt5T4CDW4Pxj42fBzLcaDA0G0YcSpByxxdaiDKubkM4o8Wo6NFxhheRcbMGFYbXwc5W2j4QzlSA577VoRV2UKoiYM7/QjdjEvruiSazjm9WlMWUVLt3kTrH5Kobrap959b43kikj93mraDMa47CrWknSeZk/vAsU75h3iqbdAxeAtZQerQcGmO+jHVrtVTHjZYsSe8iBUIRtYtXU4UW/QVZHSmoXn+23Zl+51JTB9OW8hqkoW4DN9n2WKi5vtmB4MqQpPfHuv9pSaEDRE124jC1s2gcKbo2y5LbEt4O3krNSjZhacbbkOi/FTCcU+0tSiYivpiexcDp880xcEmdjFlkKoe0J3HoaylU05uINgTDif76dIDCT9nJ9X0awks6plQbhErr8VZaq5tNPRyoJLwmOl1doFHNXBeYlvWPeg461l3LRhxkJnm2X3pNsbJYPUjHOCZ7q/d9xdLB+epZKHBjo1jDMbqFJOk97WHD9iW190TmAdPVaWeOGF/UjNBdZXZ2Nvn4wwVsbgnA11matcapFs3jO3ee/k7bXXpSsHx1LmFxNhx/Vu7211LChEV/ddPbMeZu1lqKbIa9g5rSE9rLwKH3MtoIcxvkKIKJ2m0kdNS6gpAjowRqCFFd+2vA3JluwG8k0BAbq5rjii8Mqz07ESx1HOtXa2OJ6MUzq7HnIU7y1jOEVFKKDL435a91qw9Jo/qncSyS/rmXz4xxOj3cpdcO6ThuHPlXc6VvbeMfhQLOX9SKDZMVignqVQdWqc8Gyd74adSOHQaPQ21YGdpawPkaaTd4/CvRR7hKK7m5fszrhT5x/0K4O63XmqzFDe7ndGnmb1pVofC9Lrs5MtdEmGY6zLXn5Z0Hg4eawXHBFV2WKYw9wxFvHPvigk+6BwxMbaK810KRFCHqaCctadZvk5HQe8TmLObkqvkeA3lKGNfACwr2SOBYQhD1MKg3Zy3UTsMY1gjug+Oh7yPEUO+zvTntE2Zlvf8Qs+tfY5CvfmJWBHp9xr/FJHJzyyLgRDDS1KdiM3F0gjZcF8DjsxI47C5O23RC57jMgzq5UbRkZlzZrb5o7M51HIrWOVknqLLwi2t+BoaWd/yUO5NAGuR7nghiifstDx0ON0zyDX+hi7khcTEGPeDuiWZx58MorY6MIEPLlQovWxD9B0LOgxk92WRshakG0qF6GHqYdBWB/KJrimtYOMHesce2heJjLEidJVcT+9gtWWaVA5l/xtF9j9qKrH5v5IevWm7LgKPchZ2kott0Uy6dRFVavbk+AebPO2G7HlhrhkpU/5YgHUlGS+FVo2lzjdSQOnjRMO26uchfSGKiDjXtuajxChL2Fe0CRW7Xi+3E/bNOf2A1efibZ/pLigwvetF17YG7Jzj4OYIhwZKybiuq595fA9MrfHFlIw0dP2ehTaJ0vUCXZSQrZiYze6E+0FJzSBbozCGrChWYwFXQVnxIWFUgeGDb3dfGh90CHHl4ayluDK22tnYpJPyKa72x7GK13Bhlaqeb49xqLSqciBufK9lyjwli3v7rGm71ThKMNxSjADJLucW8n1RrW3LcQNoqS1D2ikJEILLY4pb2kFS5m22mxuURPHOrm4XG7ngD/mkZ6WRZ5q6GLxnlZx8tlMnaNl1yfaEtzTfT9JDceLDoFW2v1KXLjzha9kuIIb8S5CVwsTbEI4KS2MOtkOs3Po4TBxSlBzXghmfb3x+x4Xr6FeH86t5MlIRMWxSbro42DTjWmQ7a4jg9DOhbkPrNjwzxQPYehVW4RmCJvKrk6OfF1MSw5yqBEkUwlh2r7OqgedD90BF9cmdJp8RHz5eLrGRFd2i3AmF45bzIzKKz3JbeTgttUhvYU76SwQFXs4wQYmqj4TKP79yvk5avtyC5uTw/X15Uw82NprLPHMYzxcUD43geWbdcgoyR91mx4iq0T4okmPYg1Xchzk9WpLY7RHj9DuMK7Hx/l0HtbuEhou1dbqab87d0dhVbeVs6BQCPGpAA8w69irkB0ZVb7PmWU4VcmAjgm+yY/t2ZZ7an9mF0/D44NEecqoO/JtmLjbxUGRQ5E94FbcO7jB49WpsxDy4cBGqFvM2UdopTe6OmtG3M3R1j5k8h7CJ3oo/ZUeRdCYe0WGMr3Sm1ct5BYdk8zTZTlOeSXwPdwzNNRbiF1e5iIwc2bN89k9ZvqOlZJQP869XIhHw943BVsPF3c46c3lqPlRaTNDIMO2u/fTwj/ZtMUehkpJwlvGt4vRL8t4FnHRPEgHJ2hKL0iDS1Q/zPUoEPAwMnoo8VYFeA1neDDKDJ6CQ0Q8Uu7RTzkbnAQ+OU95vqxWpQd45928ioeWOjhNXbk/7XaJnJ9tG32cQSGFKiz6+2vhH1SqfdybUhRhOmVILsdBLBv8kFk9bo8ScjSHxbpJ4qU160bBgr6S7G0TI2ufQaBBGwetMsn+YKGmwneY5bAzqxYin/t2K00Dgx3vCnySUEeDRTn3M4wVO7/LWpYibO+M7FhWkaKL3ONnO9azNoVv4shyRxvn0UwXu90iCo+EuzIyjbPuZScHV9gL0DvMlLtbHfSi/Wja5JqLe2G+hj1dznFk+ljeo+NY4WGJaA+HcunaG+0AJqUuGuvc6FXaNHgPd8jTjF5kXXRNxs1AP4zGOsejosoV8xydpQcb4PxuFWJQOHuRI84lWBO5C3es/TIbsUO12Opd10KTmrl53tPM1LhdYJD4/R7NNr2SiafJCikEAlKoaro0jsi0xHpYdrKzl+Fj5Tr5MWK2A7oOwqShgpkuqZj4npJH1664uY0f3EwoPOwRvF20lrbODN+oToO4lTMVj2oK+35WoHYV18Lf8WF2vY81pfetFUO4yd8HVJLuBB4P8TW+tyPbIBFYIrN2HS88G5S+whaxW9W2YXNWkHhy74l7X0Tj29a4eL7RURN8WzWT0jLIo+VS87YKLBmEZJC7de4pgj3Nmk9I6JFAOEzcnokUt/H60RhXQbAwvkVVgurJq+FP9Si6MLnbzZNTTNlN7SFM1hu66aCmvdrQlqSI4nRUZS3qBxoqAGTwHaTcvEhhxzANUibX/RmNmyseofiUFFt5Rew+ulZOHzD1iApW7apiMmhEcyUX/pZuiaHwjUagmHssyDI9ifd7ezyweKj17JElU4nd7f3bjii0+jBocQT638FrMNbUZVaklft9pwh6v6NEVE0UbAzIEyr1fEFXWyN30qGX4VvCWtQIK1sXuR2ugRMUUXc9dy2X5HcyHw+Ro6xtc+L8k0ZyUIFLcebAg7lIp9TFg1jisiWF0jDtQBvB3a+XMoH8q2/HvjPMHnVXHB6xTdA03fQdKgiByzCLEs0NQoCdqaREqOHO+FkKFHWb386LiA6lMFM3OW1Shr1Y2iNo5e0Mdhm1Yoa3XXocmyZIrDbfrXdakF3EOaROoWA8wssSNNBTlOnmSDTICgeHZoWvUwtrMpy0pByZW6SgZ/7BSQzh8ByS8mADEWvaHao1byIoH1s5Q4Fvjp/K/AmaMlsQa2TYoc4Rj/goVvojlhEt7aGYUszJdO9vlPvYXwQq80aaXYIcgcReuGRLtqBLCaUp5k5ucSIUHeH5S3as+PtFKfgjAfxoRohxioeKXIoIkw+Y8iCxYgG7NRKxLvU2pyZbGLMT3TeGrQZxfFH3kYGyLd5BA5NjA5ptZbBpgCBG0S6Jz4RjJIZUy8wU2t3oYy653N492x45+Gqx1wM0OhZwG8rkdFf7R9HQ+Whot/ugzmqTScvOMWWPih6mjee7R9QS/in2+APY0/DEFUlj/UDbSn6XpsBOsvU+mpnDRVFNLwjRYkF3uS8r2LScqX1SqkI08fF4S5XEgQZY7En2SMFH7pbgFN0VV59SCVeOJ665rrR7tXNktiCHPytYZ08x2LKo0/gw6pYcVVidnf3K3Bgmx9vDiMxd10XpnTNZ0JJSHaz29fEqxcXhLlfwUb9hkXm2aHHOrrd0Hx3mtVEXyj2DHd/cx1d0SiKWhJ3Girxri4cKrRGrj6yPNEcsbIdetKAeCCoNkS4aHtEatMKYR9sgv4nYlRZuq2JT6l2G6B2UtsfVd3ZH4+igBrIyE7PvoGJX15OSIBSeSx279IU8RZ7Ot8MKRfsO7e+Q3mt9tevu1clA90IYDaQWriIEwGiUOq4zLNNES+nC+wGahP502IvODlFIsiDhdntr+n1NpworkDtbQ8/hJcd0Tb0sJ9TC+StIu213lNs5OTfHC4iLmTW3ZmHuZ+jRN5r+uJwRsA7BBGKNQiJA3XmFFU+bzlkTn2u9E5h5N0o4UTs0Ym2PTnmPdiST7BmEWOSMOGXnO7ujzIjmhK2qGEsGNaciERtS1KHLDULSW80G55u4VbpLfGNteihkqtxyTcu1W9r34AOicaNCSvQumna8RVirHBM6qlgBojb06WYpZKo5Ge6ZRbI3lZEi03Nt1DDJH01XES40W6s322BKiCfv5/mBiItHAkZuXy19VpWkVgXkDd3pPkSUha6iqS1v+4b397Ps0t7JKebrTWsJ0YZKKZaTuvKq5BDeWK2SWDIa5e4yjTCV1GZiQx27trH1IO9jr9ixUIldgVrxPEM7UJDqDRoqN4ljSZFxjQYg4Tca5ymE6yMMlB/WE+OHrJ2uj4cYVJVL3zQaoURyhqBGdsBOIU7DzoJUO1PO00REhvAwLLWcHmwEi6DHJyLnUAfYvUupEKOdEy3pdFK2tLpjlBDauRd11yGVlZvhyT/ajwOLTAfHXeg+3JJF4vloL0kn/BJWPWZrp5q27GpI5KKsNGp3j3cydwSp5a5iAwt2pR289YJljH3AQKjCkt0P8uXu5vd7IFw5BtubUySr9YAcKGy/l0gFyxZJ9s81ptbeVRDJ+Bo50Q2jxUFt7IAeD2NJ8+ejvp1P7ZUsIFY3Eps5NnSkJ8iKq03hYQKFOnayM2+Xw3axODk0H+UQSVpWyBqiJ/d+lPaXJC3aNTu42wdRKycYhmJamHfIEb4ibfLEKXkLVIrW7UlXknNI6d5Ee12002JcwVL3zI8YC+FRkdBq7Fp4Fq2uig2KBZ22ceccUMvljqy2Q8ktuyP3nNuvHpNgSDMfgqKIoouYRJaZ5yeWbMztcB6PyIXTtUhXTHGq1SClYiwyEMgnrsdGztQDPELOnQf5Vw4W6EO1vEwk4xTwSXNxBIHsT2wcKsKIoLxP7W5ZFgY9J2lkiDTLgF3xkvcWQpNAoUa7hOPpVSZtpaNYRZm0vM+CWiL5iEEukHZ0re06a+tupY7a6d4K6yzDji3j+ep3MOQYKo5u6WvTOU2m3fH26g+C5gi6qmOUkJLs+Qaf0P1+/6+Xjy/Ps5X3E5J/e2X+9nL9U/d4vrD+f/be/O0V97cD0NcTitiPPr/K+vyPGvz28WUIcyD/7dX/WM3p+4vzf3/x/8u/nZ09qR/jFNdfX49hl+nbsdDkp89/2Plm9duJCNg0vbzqFz2PE2/59DTeH8d4Gp86vB+tAdHYJ/gT8vLHfwFrHIZX4CQAAA== -->
