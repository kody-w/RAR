---
name: "rar-cat-agent-skills-scrollytelling-data"
description: "Turns data into a scroll-driven HTML story."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/scrollytelling_data", "rar_sha256": "cf30fd1c44a02e706b070376c24615dd437407f7c6b35f7288aa1e04e1be9184", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "AndrewHessMSFT", "tags": ["data", "visualization", "storytelling", "reporting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/scrollytelling_data`. The original RAPP
agent is preserved byte-for-byte in `scrollytelling_data_agent.py` and in the RCI capsule.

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

Scrollytelling Data — Turns data into a scroll-driven HTML story.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/
  Upstream author: AndrewHessMSFT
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
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `scrollytelling_data_agent.py` and embedded as the fenced Python below (sha256 cf30fd1c44a02e70…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `scrollytelling_data_agent.py` first:

```bash
python3 scrollytelling_data_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 scrollytelling_data_agent.py   # or on stdin
python3 scrollytelling_data_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/scrollytelling_data_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/scrollytelling_data_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/scrollytelling_data/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Scrollytelling Data — Turns data into a scroll-driven HTML story.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/scrollytelling_data',
    "version": '3.0.3',
    "display_name": 'Scrollytelling Data',
    "description": 'Turns data into a scroll-driven HTML story.',
    "author": 'AndrewHessMSFT',
    "tags": ['data', 'visualization', 'storytelling', 'reporting'],
    "category": 'pipeline',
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
        "upstream_slug": 'scrollytelling-data',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '74dd3cfc29312513',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.8, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:data', 'tag:reporting'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class ScrollytellingData(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ScrollytellingData'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(ScrollytellingData().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/616ebOb1rbnV1Gf90ech32YB/nWrWpACElICAECoTiVMA9iEjOk8917oyMfx+86t9+rasXlCO2117x+a222/3ix2yYqqpfPL2zuVX6/8ev6oK31l48vnl+7VVw2cZGDZb2t8nrh2Y29iPOmWNgLsFqk6Sevijs/X2z0w35RN0U1voK9/mBnZerXL59/+fXjSwy+v3z+48VN7Rr89KI9do6Nn6ZxHq4AT7AltfMQrJUj0CcHz6VfBUWVgZ88P1g8nz7Ufhp8XPznf956uwrrnz9/yRfPz5eX+T+1zRdN5C+awq4b31u4dmk7cRo34+uCTXt7rBeV3zxsARY0FZD/+rbzG6eiXPxzXvvwJuQ19JsPX14KoII9O+PLy8+LogLyqnb+/jpzKT/8/JoWvV99+Pkbn7p1Et9tZmZA69ffns9PtoDwG2kcLH7TFIF/yqp8Ny59wPwv9s2fN9Wf7J4u+e2N+ENRflz8mPNszz+Bvm8BdQDfH7MFPgA7X16TIs4/PGVUBQiunbv+h5//jq0b+e4tjevmv8X3lzfGkW97wFtPl/z88RG+XxfQ07Z3nn8vtgQJ8z+xBJB/FffuqL/j/Yjsf2ENUtWv32P5Q3Y/2gD9c/HL39r27zZ8XARfXlZ+Cqqrsp3U/7z445Eiv/zkffvxp1//BKz/n2y0oq3cB4ffMjuPA79ufvvtl5/qx88//frLT20Jsti3s9/aKv0Rzx/59SHnOw8+qT58vxfIP+e3vOjzxXsNLf4oyv9V/fm6MOw09r79Xn9e/LUS5w+0mI34KvTNBX+pxhro+hc//vzyJ8CbHFjTuo9lgB//8R+LQwwgpy6CZqG5RdssQICbOPNn5fUorhfgz4walQ/8WsfAsU86kP9zhGeNi2Dx+/927eaTHfp586m+xWlaw/V3UPbbjI+/vy50wKuo4jDO7XShsoryJX/smuWUlV/7VQewyQHbPoES/jR/Aai6+P0H3H57bHwtx98Xdu7NVLOiKr+doa1uU/91NsKMAAS/qeza+cIffLcFPNPCBQoEMUDij8C4ukg7AI2zwQ/1F14MwGPG7Adv4JTPM7Pff//dsevoS/6GxfjirQ/UMCB4V2fx6ROwJEjjMGq+5L4bFYuf/vjzp8X/Wfy7XQ/mswwFdIKny4GGO+0oL0AJtRkgA9EA8QP48HD5H38+/QnY5H61AAGKg9h/2wy8dPO9r87VNuwnjKQWjg+cChyalUXVAD8u4uZ1sQ0W7/oCofPS3AKiom4Wnl/6uefn7gi42sCcd0/mRbOoQZ7Vwfhx0db+Q+rvTmU/VMxALdvN74sDr4CGU6Tgr1nNBxHYXOQxcP976N9+B0yqn+oF95XF60Kek25R2pVdRpX9lBHYb3EBjebr9kfTzf3+Sz73U3921aMC3twDiIBn3GdIP80xX7hFBsrdq7/KftDYc1vUH+2x+pLXz+y2qzkULkB7IDRsY2/G/H88U6qOijb1Hv4Dms6cnlHwnlF55OD3XX0xt/XFlxZDUGLxPxgeZk6sKKqCyOrCaiHIumq9WegWeTN74m1iAR19AcL8ls3fuvzXSv4KaF/yNAbhqsZ/vFE+/PKkeQOJtgJmqKz64A+CAiyc+T5yZs6Bqpqzzf6Sf0XOj0D9B0wAt4ECAwk4x/2rwHn1q6YRqKL5+VsXffi48uZyA3mxKFsnBTELfN9zbPcGtKrmvH96DSSQP9dAH8Vu9J1VC8AdxAnwXwAlYpDJAF0frpMLYCbwflAV2TfyeJ56gBZe6wJtI7/yXxcmSN05fDWoFzC6zDTACz89WC0yH/gYqPju4Tqyyzdliur2VUEb2GGn4+T/NQDPtW+59lBl1h4wtecc+JL3M9x5/vAW2Hc1n6ECumZzdTw2fR/tp6mLvyL8P77kDxXfERYUXTo3x7/4ZgGSPasfKDdjRg3qPvOf+QMS4dEHX99a2VuvfNfl84Jn9QX7BjAPzF98yL52k0fjOX8flM+LqGnK+jMMv5O9hnETtc5rXMD/2kB+1Ec+zW6Cv2P+5ofPi+/H9O9Inkn5eYG+Iq/IvLSPXX/Ouufn86LN3yv3w1++P2P2iInvfQQoM0MSSJk5P+vI9x5tXvW/BRWoU2QAfmZfj6CTvaP9VxIA+WHlhzPxG/rXc9PoQZ968AZu/5K/B/5ZFQBN83BuVXXxl2p9tD0QxrcovaMyWMobINubZ6HQn08d6Wxu7b98zts0/fiS25n/d6eNGW5BPgKPzQcTUBpgnmhi//H0aLtv0h6P352Djo8vdjoXEKijR/74Xew9/AwAF2DFnPCzOs1YzvLfThnzXPI+tPwr20c1Ahjxis9zUX5czAPmx8X7rPhx8XV6fxyv8hYcjH6Z59TZFkAK/vdO+352c/yXX3+gxnNs/Vcl5mK8twDiZmibYTqvwZEGhKN5i/ncML+u/8BAwLry7y1oQN6s3DdrvylRvEn+86F083a+++PlKzA8Q/GcuAA5qMBP9dyCYJDSQCB4fksmsPbfmsWeewB6gcEAbHIDHAk81CUIG8F8GqEchEZwmnIxgkJJzyNwmkDogHYpBycDGmMY20Z9hPBRx1+iDAH4vSXGb3NvjWc9MI8gGXqJeWjgg20MgyAeQjs44qGUu0RwzLE9zPHdb1tvoM6exr0ZM3vufSycnfC08Y8XhyIA5Yaot+zbh4chw6Yv+2QoL8uECop+tdzu4hOxWebjPnPzJumnJj2jSWVqG95TTaHX7e29P7GrlqvVqJEr6QSddsyo0nSLiPyWD8u9UBnnNNUSMw6PtNNA8Kb1PYwZlGFJw8u1DsfwUa91Th186ShRqTgkBWoN1k2DeLzhN1mDZNusTrUdrVerOynrlknHO249jDdY8eozpeGpTbCnJdTKy+2NvFilb5itKonIeCFv1/VSOJ2zcziKVkaIbHuls3hpGbYsEumpzGS7TaOqtE6lIZKZoLiMsF4Wou0RNbdZrT1K3mr2eTSi+qokzRCoy3xnBZci74hJl5rMyrpqSSh9uY1xQyX3SpmyfndAlYOS4xgVKKVZZzdzWxdnxL6Zp7U8ra+lWeRwZBvHQVTTfUNPAXvgZDRDMmxcUXRkpUwdTverTXaZIO92u6LTz8GpOpjd2JnCfYru/SUMQkoabQSfRFMwyijZ2mTiDIZ+8W+1cB+Mrl6uigldsdebFmhqVmJBLsANfQQwp/UZvMn5S2LoAlTU2sVea+WW6AxSqEt2v4lWt+O02Q3KUg4xMx08vbgpPomtlmMYMZqFm8thQ2pLWzgRRmFa9+Ohv3RjNYZyk/aCqFijIMPDhkjYi3RZTlGxHw7BtRn8i1XfYzrvt8i2Jia34/P+BvPsHoaji6NTNYMZa2RL7Bhz1Snnu8yYbSbrrL9GxPO9z8bpZqa3Yc1LlVHayzN5VEloV2E7olQzVBBTV2CdeHWslE2yoRCoX0Y6qUySCk8DrCxxvCuyM8GotijgMEwtYeFqp/qWiY9yBt1q3vZVroI05nJJlxATMczYnWqGhrSqYugguBgj5FONrwTOCB9gjhtN62qZ7k487RxOHpjz0bSvjVJYI4ghUZgBEWPSfRKwKPUGQrP6Gtk3F0cd060anaKbWbIXYcsOtuKtRXvQ9tqgZeNJLDwWw24RFO8NhOWJHUSo9modr1RBYYVbkx4aFWMqxfNZAS5odEgxST6etgl+8FjdjZOe2ZPebrO9G+dmrUWJe8gLzqrTqyTuqIY9kkMr0o2K8CNermtiNSKDtGz4EgS8ViBL4Y0pcejeC8vbrcnPaspP9EW7s05whqywBBV6j3UHiaI6YHj+pvC94+tGlBhVZjTyIcdX91ta7EnFu6C6TiknnrKPyH7PHimEk05kcUvxxjnVzTZw+GMlG1NXiEex397zRsGqpg23XJg4zOZOlpfNPRchPr+CAIUpvC/wmI/PeBSPh+V16xCDdR26tA/NI4fGAn+zdKLYwmhRHYZdq2v4hr/FjMW7ai+M8kl3rLsaJfDFq2Uf00p1urCkyhlQzaVWLaZbr7Ut/npEbnFFewFLiEzbVUOd5Cx3FI7rQLWYnuxw1w6LXh7hTIv0ZJteDl4/OJs+U2khX8tnDDTN85bTttc7Ft/AHH6nkaA4+9jNZJODwh33G/9c5+LxkG7lk48RaHu3uaYerXvoOl4gaYXddF512Xcah0EZesgORHEVVZKPxjw4H1K1vtO93SHhbq8S7DY4YYrg7ogYMY2YaNc+j7eKfB8cZosWRXjnSY8wMldi4CiBJsoQCRMPRy+CXU5254lGW0bUNTCYMcR8bYfHSFmsoMo4kSaaRcok6JGlOavotFMc1hCXe0hDe6+tQs9wVyKZnJniBhftTfVv3IgrEuIte9+29lCmtNcDW1DRfWXvzswUGeL9VkHJqNUYj0nmTjCVZkuTLtx2hgWnyUZa3qS0ofRNJxPkKIhCzWoskiuwC+8Pa76vVhlGQCJd7CCpHuqIheUbR/GSJGj5Oh+EmOcyjyJjyzjVB8fgl0TJrdhVGolMxEf7M3uB4ESMm8OuiE2GtePrdbAytx71WOKFVcib/sjH7UEdmzqsIaqwBlrZ42Y5dA3udX0MTskr587Kq9AzGU9e51cqsnYswtxBJ4izrG5yfnc8o5pfcoVHDwp2iTiCbz0CFXMgWT65KSdi4uScNnVJcDFUeGpOlMJSQbSpjTVZAw2GilNIuAfKOtiTEAxt4dwwncDo1zvvVJSXO5c5whBw5+velRDWP+735q6JhdjRsO1+sqgcSdpClU9LQ+PJvR6w+7Bo7s6B2x71ZKgp457z4QVj4xrbcQi2vG1zlNGhiTBibdLdI347XGxmDLYEeyb9tXg+XzFJ4tAxK6FtPB34cSAI+LgnkyNi1KHR0qiQ3VsiXMLo7W4afNVeVbt1HI0ub5K0yQOdr/TbPuppB8Q38pOzUdOnsqQn+BBeazvJNI0oGpHluHXH7zphDWvbM7PTN4hkrKGtU+8iIfQ9Jrsa5VIgq1SIzauAwfnEV7BKlakRh6QVqZJ1FXdaS3DcDa+KfGevIBNuxFMo2GEl811PBobKjsVo4Tl2YctDlhXOkSQRJ+LilIUUOmgiBjtGKtZeAibVC21P9EkcijVrmQEaFzJ2s5bi9mhfwk2KoGhzK0huXfhyqjkhfCoGFmn3MS1jjrRkjkvI7wj5KjHnzCwqG0OhcDy5/lXY6geO35xcd81e+CjVwOjEnVGSl00rzHaSavTkyB6VxuZs5cra47qr3cRghaQArjJ3jBcepM1qm97C+ES3IbZGouy6sXRFKHpzaHvppN5vxDaI+BO7Kwzr6h2mbSqJhErv9lY4ZkmAnQ5SFmeXK3U98CWN62Z/ALNpSxBhuV5bNxxx+SCtpxjZUKhxEvprfBasYjsFyJGYzmniI/SZj1SRzXi2ONHLUkulsT5DeGHCvOurdlwzHDhJn4b+fK+Z1rPGc2PuuBKP9G0fI2x1HQ3BXWdKfsPFhhpCpFpew+lwjXoZmGPs1L1HdPJ2YzcsXSU2CYzIeu7mTicBUrssb/hoxVs1Kwk4epUa8rSvLi6y62kSzB0mWRbbJTP2V2HXqIEkOhkmbYBwzkoVadmO7VlhuEa26czGOK4L0IHUua1k+NCq11F9TbMccsDTpL1W6o6MskBAjSpwWBWyDUPbKklwXeVClAYHAkan4XAfquqkFrYxIEVMnEL0kAQFw0ol3+c93vdAIWZ3PRY5pbjSVtTgkbvlQ2L1/cAwgcIVq7A36nUoA6Bib1f8snVGgRoPl6S4T/dtbLf4WKgqueV5LF1LG052CqIItJscrZl77HZsudouNy1tBSSPWzqYbGNpqxw1NldTTcGgA4GPa8ZCj6udQ+/kPL0asoiE2nYY68g673YqVEVYMrKr/uSsznfl2Jx3pz3N6qZBVsuJwXTckSn+zE4rmRFabbsKsrWg4fJdtspA60pHOWBlg+n2BBLrYg8I0PFwvgGYhy8HbTqfuDUtpWW6PjKXLqUS2L8A4OUTXRs59BZRdkc2lRxtLy5XSPc1ce/NmM3EYQTObIuNkMvbI0IlFuZWZyekCnlI2pg0q5MY1bigOgLjobKzRoVqrSMMcRT6jJD8ogHHsBGNhyZEjjIHMu2QBxep2Bkiau5F0Oy94Z5c7w2GXgiSZsh6ec682EJx/JIdtFOhWmmBdBdSaSybSovBoyxGUQleZU/MHqMM5OajLbJOGIsU23t+xA6rHYR6K2dHtso15Fdn3U4EshgOxoq59MportV+Ou4MMyOgVc3Ra/kONgvUhgiOir/vfGpq2trcHpm9LaYYLmcOOFsep0FZRZKYrNstzntNfFQEr8XVi2TGBiKDM4K3mZxRTPLt2Qsd+looQp/URNriduhZ3nTyMFn18IFGEipj+s3dUEId4HPhIWF3259vxnalR+mVCI/rVcxNquDQXdLvx+tEuI3trKWpmbyWiyur1ErYblA8t8L7HWXbi+qkyyNDXMdkf79lG3Q13icGRq5cuz/emlBRGLyWhN0JWQe4SFMUzdybXSIrk0+caJ1uOqlWG6Lwk7S2QK1z8B4UZuBdcUNutd2GgSjyvo8qFNqbRbAx7ke0gPVzhyawecQFN3aTzAcoPQg3HSWgPQJTTXVMMsiKL3xGO2ffWgo7oWmlA61gTaCMsMwXXjqlbBwoNjZtkmzqBooepXFKzgQP146cw+nEaOnYBPymrXkZE6JDL2H7dnNNobI6nAyBqPhjeO3hfQwhK1ewUsRtD8NlMgfvyA4e3qzWfXWQT+uGyNOkX4a7DUba2jA5U7zuAWa26WUpcofjzu+wnGmyaT1C/HbPBvxeuhwuBb8r12Sje6LbbnB+dSDvvEeQsiDwU0FN+zbquwIXqPtdXSMUUV8DSHMjOQgOcYbsMWXlpdd43y5X16M53jIOLycokAtpUAQWKpKeUC8ZKoIQYGQRRFRlNG7j2zIWaaIguYSJ5uGq2/VVow5o5HET5RH5Kau6HofI+uKAgadxA4zWTTDgdXqUd9JFWBZLKWrSwM8wFVo1Nr4FDiCWokC0WbEGdo47pq9YZa9QGiXtEwU7IpZwXhGiQrGJKF95NVa62/lEyrJZdv4Q6tn10goHZrvXcY5eWdBBRJYJrlQ72lQ4Y+muSTQaDxRjisEGoRu7pfXU1pZ3Xdh45MBcnP1OoC/RfuhOk5U3gOfSb7oOriHGCVuKqaj0iEO2hnrVKaYmk7HOKnv0r21yoLoa9pYbE2DFJl5v9MZ1yjWSkNURDm10DAJOyMumhs7C9oQYrEuia4y8MSUTnVd3qzwPbgQGulNXbdzKSc7bk3mGZbtrz0O+Vgamc1lLFDJ4LGDHiPh9c2LSlSBfL11p8OIGEqSL7kLOYXtiEJc6aZtkSggKWaP7a8H08fGYrqDcauXzMg6MsvAOTYrm/r7eaBiqYvYVTdycudOY1KJnBhOOOLujpzhRBo0Xb/1YWXRIU4XU1f0yWbmZumlNuZMSiGsJKFCsO1a5907enTdXDLl4aA7dHDHfuvdlo9nIjsCEWrYlDw5k7FCOZLdttaYejO5MBcjdO6MFRy33K+kcDOTlaDUnCz1hFkKBIt/IU8djeHZXPUFZpe4GFxyxq+lANwst7lE1xJyNZMIrn3Z2FU3xx7yRrVqHvcPhvFb2Fur0Hb3K4UBH1aAQTdB3wfC5Jq4Zc4BOhVIivXeoLJWj8Lqum+VJYDKHHm+787rx4uQ0Jk1xGBwIMeTUpXuDRhhaJlRV30AJrV499YoMomqaWzCBoKcjudVQFhyJzqa2R+7JZknDY0cFidHd7fUaXeK3jYTabERcVs5kX84ckp6viNgWbudwpOdAWpANqXBV9mBehZqtf4l2SlIMOr6qbU3EvBVyr7VkLarXluOAW/IedaUbRkyQvcOmSSpqApa4W+PT6rhuzaixcH6kd/qkMEk8DreLOlmm5XoiUuoERnZ5xJsRvil497wSqv2pP8U9XG10gb1srZYwZQ4POQZjOYmSLxEk7a2rjLmHEZMshBbpzoA7amXapotRtufuqYO3VeHjttCpBALHwcDU1vnSU5VxYEgH9i7Yqm0ZOqt8K4HjemsW5VoSISNYaZcA9ZaOjcRsYrPmtKfW0yhlCMPpK4/EjniDlO05uysgrSv3Gtw6eTPhRzIXkIAgmfske9fKq1YKEVQsjFOwqzgxlsLgdNUOAVmvbEZfb4YNTY5ghCW7DmCRoijddFR57ni7467ou+s2O/ZonzITau627OruJZSM9TqY5wQGPaOnm6g6bYISbqpchn1t7k0dVNc9DSSKb8K0DImS0kdYUpHoVk8VHiedGPf0banChyZatwFOXzo0VPgJy2SSuXoItfexs78fC0VbVTYBA20vbXFdEWvCtxTtHjvZxlp7G19imCNEZjm6JJlVPg0SR9Hx8og60LbGRNvfR5eDHSDohG2UXDkVd0uK0o62ymO3hzZkSfMOwsonln35+DLfcDzvKf7d5f/88vj/2zvst9fNX68kH/cIvu19fsj6/G+1+PXjS+XGQIe31/F12obPF9n/9WX8px9caM07xrdr8/mCdGi+XtQ0djj/S7GXJ1EX162dxtPb5QHYNF8MPxnNL/T9573+rM7zzgtogb8ir/jLn/8Xd6inINImAAA= -->
