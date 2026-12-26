---
name: "rar-cat-agent-skills-generating-podcast-script"
description: "Turn a topic or a pile of source material \u2014 a newsletter, news digest, or set of articles \u2014 into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/generating_podcast_script", "rar_sha256": "cff2750f901c300399a635eded262076a53d362e5158e3b205d386850349e558", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.3", "author": "Remi Dyon", "tags": ["content", "podcast", "audio", "text_to_speech", "ssml", "news"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/generating_podcast_script`. The original RAPP
agent is preserved byte-for-byte in `generating_podcast_script_agent.py` and in the RCI capsule.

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

Podcast Script Generator — Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/generating-podcast-script/
  Upstream author: Remi Dyon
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `generating_podcast_script_agent.py` and embedded as the fenced Python below (sha256 cff2750f901c3003…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `generating_podcast_script_agent.py` first:

```bash
python3 generating_podcast_script_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 generating_podcast_script_agent.py   # or on stdin
python3 generating_podcast_script_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/generating_podcast_script_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/generating_podcast_script_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/generating_podcast_script/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Podcast Script Generator — Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/generating-podcast-script/
  Upstream author: Remi Dyon
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/generating_podcast_script',
    "version": '3.1.3',
    "display_name": 'Podcast Script Generator',
    "description": 'Turn a topic or a pile of source material — a newsletter, news digest, or set of articles — into a two-host, NotebookLM-style podcast episode, with multi-voice SSML and optional Azure Text-to-Speech audio.',
    "author": 'Remi Dyon',
    "tags": ['content', 'podcast', 'audio', 'text_to_speech', 'ssml', 'news'],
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
        "upstream_slug": 'generating-podcast-script',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/generating-podcast-script/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'df5bcd321fd51546',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class GeneratingPodcastScript(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GeneratingPodcastScript'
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
    print(GeneratingPodcastScript().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916abOjRpfmX9Hc/mC7VVXsW3W8EQMICQkkJIRA4HKU2UHsm1g8/u+TSKpbdr/2290R82lUFfeyZJ58zvack8r725vdtVFRv31+U/0sXqzGIn/78Ob5jVvHZRuDu89vWlfnC3vRFmXsLooaXJZx6i+KYNEUXe36i8xu/Tq208WXDoURHAzI/b5J/RY8/vC4Xnhx6Dfth3l647fzXLtuYzf1m2+T4rwt5lX64mNUzEMPRes7RZHI+49NO4IFy8Jz7aZd+GXcFJ7/YdHHbbTIurSNP96LGAA5n/fyws69RfHADhCxU1f7C80f2o9t8fFc+r4bLezOi4tPQE9/sLMSYHj7/PMvH95icP32+bc3N7Ub8Oht4+d+bbdxHh6fK58fRgHzUjsPwYByBLab7VX6dVDUGXjk+cHidfdj46fBh8W//3vS23XY/PT5S754fb68zf/ULl+0kQ8MC2T73sK1S9uJ07gdPy3YtLfHZlH7LTB+A+zStDUA8uk587ukolz8Y37343ORT6Hf/vjlrSgfwIv8y9tPs8m/vNXdfP1pllL++NOntOj9+sefvstpOufmu+0sDKD+9PV1/xILBn4fGgeLr+ejwL/Wqn03Ln0g/A/6zZ8n9Je4l0m+Pgf/WJQfFn8tedbnHwDvMwIdIPevxQIbgJlvn25FnP/4WqMu7n5u567/409/J9aNfDdJ46b9b8n9+Sk48m0PWOtlkp8+PNz3y2L50u1d5t8vW4KA+Z9oAoZ/W+7dUH8n++HZ/yQ6jXOQWN98+Zfi/mrC8h+Ln/9Wt3814cMi+PK28tP4DuLOSf3Pi98eIfLzD973hz/88jsQ/V+KOT84ZZbwNbPzOAC08fXrzz88qeaHX37+oStBFPt29rWr07+S+Vd2fazzJwu+Rv3457lg/Uue5EWfL95zaPFbUf6v+vdPC91OY+/78+bz4o+ZOH+Wi1mJb4s+TfCHbGwA1j/Y8ae33wHp5ECbzn28Bvzxb/+22MduXTRF0C7ObtG1C+DgNs78GbwWxc0C/J9Zo/aBXZsYGPY1DsT/7OEZMaDXX/+3a7cf7dDP249NEqdpA4XvfPb1RaVfnzT/66eFBiQWdRzGM2mq7PH4JX/MnVcra7/x6ztgKGds/Y8gkT/OF4CxF7/+rcyvj+mfyvHXByHHT6pT+e1Mc02X+p9mhYzIz1/wXTtf+IPvdkByWrgARgCqTPMBKNoU6R3Q5Kz8QxVQTQCRtEU9PmQDA32ehf3666+O3URf8icvY4snkgYCA97hLD5+BPoEaRxG7ZccVINi8cNvv/+w+D+LfzXrIXxe4whKw8v8AOHurBxAIQu7DAwDngG+BFzxMP9vv7+sCsQAEy2As+Ig9p+TQTgmvvfNxGeR/YgS5MLxgWmBWbOyqGeLLuL202IbLN7xgkXnV3M5mEvkwvNLP/f83B2BVBuo827JvGgXDXBLE4wfFl3jP1b91antB8QM5LXd/rrY80dQfIoU/JhhPgaByUUeA/O/B8DzORBS/9AsuG8iPi0OcwAuSru2y6i2X2sE9tMvc5vwmv4o66AJ+JLPBdafTfXIhqd5HgEE+oqnSz/OPl+4RQZS32u+rf0KMhCA2qNU1l/y5hXpdj27wgXMDxYNu9ib+f8/XiHVREWXeg/7AaSzpJcXvJdXHjH4Ku6LZ3VfvKr+XDWfjcn/p+3PrDq72ajChtWE1UI4aKr5dIlb5O3sumdrCNqRBYjLZ/p9b1G+0dA3Nv6SpzGIr3r8j+fIhyNfY54MB5B4gFrUh3wQRcAls9xHkM9BW9dzethf8m+0/wHY48FxwM+AEUDGzIH6bcH57TekEUj7+f57C/AIitqbrQECeVF2Tgq8F/i+59huAlDVc6K+bA8i/uHPPoqBef6o1QJIB4EF5C8AiBikHigND9MB90RzjgZ1kX0fHs8tG0DhdS5AG/m1/2lhgFyb460BCQ76rnkMsMIPD1GLzAc2BhDfLdxEdvkEU9TJ94h6+uKP9n+9+p4bDyQzeCDT9uwWWLKfSdrzh6df31G+PAWgZnM2Pyb92dkvTRd/rE7/8SV/IHyvC4Ak0rmw/8E0CxDyWfOIwZnjGsBTmf8KH/+VL5+eZfhZ59+xfF7wrLZgn4T4qFeLH7NvlfBRNC9/9snnRdS2ZfMZgt6HfQpBRnTOp7iA/qn4/VMN/PjKp49Pvof+tMTTGp8X75uiP719BeXnBfIJ+QTPr2SQfnPUvT6fF13+TjU//uH6PdmBU3xvJoeZQ0HIzPHZRL736FFU/7tXAZICEMzMyOkICvB7efo2BNSosPbDefCzXDVzletBYX3IBnb/kr97/pUVgP7zcK6tTfGHbH3UaeDHF619KyPgVd6Ctb25kQv9ed+Uzuo2/tvnvEvTD2+5nfn/cr80FwkQlcBs8/4K5AfoiNrYf9zNbDTbbr7+875TebHYnELFXHDnitB+s+EDt1cDUHPOhXHzYFuANQSsOKvSz3k3dxUOUK1pQI32ZuztWM5gn/upuQN7b8/+GcEjdQHneMXnOYM/LOZW+sPivSv+sPi2T3nsJvMObAF/njvyWWcwFPx6H/u+rXb8t1/+AsarQf97EC9a+fBQznbmAjer+Bc6AWm1X3Wgonoznu8Kfl+3eC72+wNn+9y8/vb2jTleXnq1k2A4SFGQJ2BJCAQ8WBDcP4MNvPsfNJqvmYDjQL8DprpBgFIEHDAw4mIwjDGMTWKE7/keSqIwRdoE5mEk6hMIQfuYg8KEh9EkTcAYzvgEQQN5z2D9OrcM8YwG9XCCphjUQwLfJR2ahmEPphwM9hDSZWAMdWwPdXz3+9QEZONLxadKs/3ee95HiD41/e3NIXEwUsSbLfv88NBStyFMdtRSXuYwPUTQwLmlL1DK+awfxLwbYxTHDF0gmwTo07X81AlcLDX9lrNY8zR4h8oemDjH+ICQqW5jAqFCOV6q3L5flVJmK5P081JEGOjoHo/DClpCt4COj0etmQ4qqUT22jNuZoW2hpIKfDAaTnGmL1kyCEhWDaLt4d61VNDN3bO22zyQtQZBhymV/HVecjcI3x+j413PpGt6cZIxjfYpZNlDoArrXbrdR4l8vYyCJvowFsf1UCDr3WG/k3W0uekyv44rbI9HlFiU95t3KsVsEuytjgl4vLNWW3UzpEy3ioiaOY5MccUvtje09WWi/eN6ia23RjXK23Lp5cdV6Bm2jHrB8Z4TyyY1R8kz46k86bZusQLV6lHqxAGyLoXb2kPNO3Y8MHwvXgyKdBxaKK4ktrXIbhLG1RgkiTmerRNBWwzfDRYkXNoSIVaIf46W6aBraEcLYx/f9nuHxdaOX0kmdUnj1JDujFgEhn8yV02sLdU9pmg0c8SUUXPGnaUd8ymVkUqDOGuj5wWzqVQLExLH2fSJtyYan4tMB9dgeKKZs+rqdeUa3HFwooBSEYrGacnFouXQIpq3jnf2CO+aVNZxjcKN0r2i8bBa3cPbmoKSo7pROjinRO2kxoQ/rYaLN/SV3LFh2PMEllmquFc5fmNeV1CYIaW+oxrpsFW1k9DkqF/qp03LCFXWw5K5j3S1bfPtQbbi3V43ZAshyyW0gcarD9qtYuMKJ/uKsFG33ZMN7bsun6NHXDBu8NBCBASFI7/lYlexuh1P2ZavdE1srvCBgZbyjTS4G7vy9ymiCkKsXkhAKqgQqe6Ns/oiPQgj7gln3ImR+Fz3zl4KVHu8JzvcNTnbjM10q6twemJju9cSaem1zbkVcEFjkkgvMzS4UhTpo+hGKClEitwMnTYsj6gXfqtZycXPK822o94NRMaHucONZe/ezuJT5ghJJnwWCcGGR8m5dqqkGk00IlGOG1y/vDvt0uqwcoCCO2fdg3uEQy0dEcjmAsIu5qs9OwnmVYF5wTXY86j3nXeRjzTnpicrd/o4Jjbnkz0aLSoz5TrcWuGJS/QLf9ioWpTTbjRaethcUoU+MaVkTqf99uRt1xQSK3A6hPTEHsJ4y3sAEFoQfnovu5NpwO2SGA3iIrXK9nI7SpowGhuFI7rLFDalfqb13QbBJ7pimYQmTpLAjcPV6MzSSQLWTTOV2qmlxKZBhmgZOyjGWWGGfZlkEBJSnFqYsoTfpBXYfGeXJqJLxBQ4PR70BMTQSjYhS1iz0iFExfa8aY3OUmB4dJfwajxkkH09kFS6d0eKlcqVIox6aLg1m5ZbSK+Dw622EGyla64gT2MuWxMU4EJ4pgketjG5t5uNr8jmgc5jfTgPhwAV2Ft384FxMZV03AuJjmEgu1XOGX02bK9yIlRqdo2QZbpxm+4kqzE+oN1ta60sZ20oewjDHB5rklpwkf7IstwJYl2lmCyk4kxjv7bw2FLWriPr1L2pNQIOg3B11EI/CPcOg9/G8cZC8tKS1soePjeHAO/tHEH4fjAkvj7ybl+c+ORM6fc1vl9FVx/2+Og0hYWb8wolurztZfeTsjZzL0W4y8HLr8dLdPXq0tBWm/3RzgIKFvzofBIwAYujxBITKZA8dZwu6nKbrSvozCZ3sRLyjI/x257rm3V66eTIiUsndOAtvtqQsKqmJymzlr0Su7124wYKUYjLNaSgrRYfjqp2d/SSifyeGQKdRm7Ocbeh1POV3AjTFScMjUSvTN4fO7ukO2+TyV7AGXVfElYgxm4Xce4tVE8kvQ6ME8FIGxYSDFU+T3I5BoYTyaSmNcFUw/hyvfMswxLtKcF2rS4dCePcbFLVFoyKE/g0XUEUAzuMvqn6AtclB45vvg8nrsya40kzy2XAHQb1uBt5VMl3nHiPQTJm06ZNV/TZhwr8Oo0lfULZCE6G9mDJ5ho/4/o15+OtMjINiyTbM2Nbbt00g1Brkr+lQfdbVLqS74e0shQz4ZlNWBwOXaqF9FYc5ZvhastyPwTKsUzPGqQ1WFCJJeLwjtiAwqMbtEdvRmuMtgqO0btd1MRVCropbuc7V8wNGZxpKFJxGyhuJUaaLn142xDKOYxc2WqaG3xh+sHUFbqnb52FSvYRbdfropP1lG4KqJMngrzj49ILoHt7vXYcs7aGix2uj5xb+8PdGnhRTfS+OskOpXF1JwtZ6k3BWOobS9xZOtmOBZ2SRsQWks/mE1+EeXjaX4/pPRTcfU4S3UEyCLnbJI1Kb9rKP5A7dWeV7dEZNzvEZ4PmvD0i65OZ3LU7z8auuduv1JU5gZZiH06H1i/M/u4atudfWnRJqbl7aTJeuaMpt7aJuqXaTAvZweQ9vTIj1xNtCyZambaLNjcF5e6v+hMXW7fR9k387vcILoiVZpHmCWO2N61Ycl0BX/hGxvDNZseGJZQSegntTRMRfYMQRgioVUMqWad6HI6MUnhnpQYFwA270UEOQ3XnGBlCo+2ZP5w2Sn7F3bbahs4F2vS9q6zPFhtNipgeqbN5uIYuT2+xerkeFfkw9DjS+u65pMW9e+LwSTO3lEJGhkwBCbfLai8T62wziTEeK3LfRenZ1bMbF3Pl/rpGrfaa4gKIlSHoJVTH233DaW1RM2LalBS6PcXWCEuhRSlRt15JNGgvgKCJl4oB7NsucV5OydZdIYVsDilrFyI/jIzeq6EhnyNM35lWppBnHDfMNLFqoh0x0xfHke0JqTpbwKAnfWwqW8DHmkqL1L1EI9awobmupPGMF6cNuT6OhyjRpizCpIk74Ntbhm+MDi/J7SQkfFus+CSiNKMsNsTkg5p2FOzR3NegFxXaiuPvh8OFQpvlREvd/d44K4PXhc4IL1QgXQBrTerhZHXXrd33zNIhe1M0ih3B99sWklE9NPXJYrDE3B5U4HiJyNObvA4Zo8c9Xt/znGQhsbneo3qF72/apRbP1p49TE56GzseETGq320NW1yVcHIT2gk9b0Uzic9qQdz4rc1dCULVOs6/6Yrspl3b9gXRM458p/cWweFUOYWrA3NagsrZGJkvnqj73sMLlC1pX85u0snmLD3b34td7JRNeHIUCWK4brkZ1xg25s6ESmMU9updLqchHjTGWLvhoPItzO7R6baMpiNt1HjJVVRAXCqEVCpjOdoMpnJBrjDCfstU9lEXr4Ot2hUH8bAuhJsixux9k0iZwng3qTxlx0y+rNmc1VMzRJfn8EIP4UWM4bi8cTB/tycTv0Lpaq2OSmzBEnJK8QhwEGYsTaFYDiwZaiq505Ul47phe6OrRrOx4nJJ/NN27SgjtoYuK40gVtJmv88iuQEbitrTnfrk9GwFSUUrn7Z1I68PI0lcffXq8Z0wlSy+RLMwOYC+5Tpg58mqLsR0X/ElccLF5oSiowS0kPZdMt3QDehHq1gvrtY0oP4mGW+HHeEleSOs/FrOxSIJTAS1V6vWTlsWsjivjFOdvVCZkq1S6hxK/PVaH7gI0ZwrvyYNZB9gzAaPMhuWEX5JVqxH02QYEQoZ1DeJB7023OaRGAuYW8PrOhVPWaM3vnAucZ8zPaetEYesILJNtba6KxTigvaVduSl66E+2tW1MuxtirpNmz17MZsYza71MhcS5XCmHWXF2+J2yUn4Jog25cUQWvywGe8QaBNN5MJdD1xO27fpDpMbfppiBw5yLRK3HMS4xXEQ9KE+4KllOxrZSMdT3cJBVyhJoN6FIA5M+hrwe8ulDuaGXNVU4+yXGLZNo3C5KfyWE1cqeqJAn8hN1+sy4hyLLaEjdE6C/HbVMO2+ppm8ko/ACXBJmQh1tS9aAvIBb5RCZLGrvic5nttEwVLduPnJdFcYHSe7fczCsKX421u0xUP3Ml52Yb7eQs0g4owJ36/byerd7lBVYTGUS2UZAkuIZtaJDkW3NZbyCm2FFxdltpl+7UU0yahoEqnTCoN2pGxuJZScliuqrupiVwvSioRUXJvaY5edmn50CsbeVPQ+bkrZ1fJ7QxE5VhANFxwsBOlhStHlS3AvYFGC7wkhM/6dHFD4lq4yD9sO4cYMYx9a9Ut05bYW7GATq50ud8eesM22k/m2k/e1iLV3rYcOUuHoVM6OQwO33WHT3oObfk/aNEyKfr0kUOcQyjley6nPCWJgClq3m9ozEx/zcDyepoQUMJZV+HCHD7IABdFSUiQpvlajR6NucGZd0YW2CC2tOI1zzjsChw8meGd0TeMaPRXRK+vC7IxeTVSBhypChWSLppfQ1O9PkM/BYlVmqnKzlKuOhafA7U2mz3plX09n2BMEfmrISe6i/l5gAllUxxTt8AZ0Z5WrMkFJo8uD3RfOXW50FxOu/pQKt8GbtuaKuHOZznTijY3hUaA3xbS6QtlhovcILDq73AcFb5+1Z1HYeAjM5bc4xoLbrQaRmPck46f7K2vcmdzbYdL1aBdQ26FwscbO2S1wDvaERrC7RHWPdKycrpDajHtkdVuBmCLlrU4er3J+4+8sH+Il3SBdiVnUAHrIY2JCt1wj7dDYR/hRTLLLCVEYl3KxSRY9Pve3HK6hUNYbm2lpIjVJZO1VyxIfNIBkTVUHYTdRNA+2johEZayHDl3V5D7GlSPkQtnQexsRbGSGIvWw+nZvxROT33t+pE89SdIr6NzyRCmnuC6wBm1eBvbgC+XByNEbadOKTx4rYbWuutbEV+zByiHDC2GsCic+7q8qdD67HeesamXLjHuMURKbNs9rI5ESx7iQKmk6iOPaLcfzNVbpKZLTRQHdUzzU3D4RY02kjPtWVcscEfyw5onVrr/0YEOvSeJtShlhs6mzs+SjwUHjr4xd2YwICyoxlMeBWKud2K6W9eGGJE2MkTDhHprVSUl1xEaI2/7OVKCfuYvhhMD8kiXqKdRuoEzZBRJ1070IYXtcofvjSAgOcYG4KhgFKGo2DRyobXolUlsccQlr8ZGSj5OIrgSNaGlSoLLzWThYFu2Ty43eWlM6+SqaUENV+gS+LD24qE0RIX3lUtzDrdIwdmg18X7AYDnE92Jgi4fj0eBj3hfJ8dCNyG6wRlLUzSwdqihKyCPc0msGpbWryG+Yu+EMRb70WaOsfLeXeifo4J201IQ6wL3DOkVKY72jdgqsKKDX2lV9m2b07aZDNlEaFJcsE0pcp9Zl2zDHQjuvmor20qWj+8k+YK5yv8S9i6rd7qRzqDol2I7W1EelsKy4ccv77soIJ2ZrrOCqFhmKloJKBalT+wChgCWiRDhshF9XzmRfL/X5XDXj6gqvsS6kuzZMDxRlJ3sxha4jZiRHGbidwMwdqI25Bqkl0dzi277B2HDUWYRRgnN56PZQVngVPVaychxDS752sBs5aekYbd9044WeoC3eNJYIH9WQwkmuPmNpNR2va4GRK4U1mcLgTkaExwKXoMrG5JWsdcnNjkOmy3HTsztMLejjoDm3XTOBbf0wdukeS1HMg072RAwZ5mg1F6i3UjoQw5oPLtferlbk2MdQXXG0cQ9LnyJpkkFASEPUJAS0zvHYeltusTPInBFbFvfCuwon4drzsAWdGn9w0ZyV7OCo1KjXpci5QdTACFuqlmmsH2im9y1SvEGimBvErT44rekEKxoHDdGVigi3o+6keNxL9JmZTAUjMt6L71B+YE+wzHY1kRluEBSXeC0FO70jGwYHLI4pJGgF5UYoBFbnMRrN3V0dKrHCl04h87vD/Uy5Gy2jigyr9WKrHkX3DKX0YMDaJXR0UesZaUdHwgmtMOXebRSQAZwP0etmsxRRAguYGDJ6eHMgaSIdCApsPpcgXu8SW0p75toxPhcu9UlyQ+w4cPz1osEkydYRbE8hRGVVoGMYrQRceVJAq1eStNYjS/hswd26JUqIxRTYESj6ujaLi8L0Qnctl0cO6ndCWmltMpksy/7jH28f3uYzmdfJyn/9Vxbz19n/z75Vf34B/u0o9XGk4dve58dan/8bWH758Fa7MUDyPCxo0i58fcH+n48KPv7tedw8b3z+rcJ8yDu03w6bWjuc/17v7XX2O5+0PCeCq8fJ9nweAsZ/bYuvzePAexbVZCn4NZ/Fz+heB3gAFPYJ+YS9/f5/AUo5owEIKQAA -->
