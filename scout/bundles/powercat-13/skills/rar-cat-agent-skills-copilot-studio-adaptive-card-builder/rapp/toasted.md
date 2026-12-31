---
name: "rar-cat-agent-skills-copilot-studio-adaptive-card-builder"
description: "Points to \"Copilot Studio Adaptive Card Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_adaptive_card_builder", "rar_sha256": "b9527be31386ddb9a689f36ec9ee9a92f436d522069f9c988dde559dee414242", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Marc Pascal Solling", "tags": ["copilot_studio", "adaptive_cards", "maker", "accessibility", "validation", "power_fx"]}
---

Copilot Studio Adaptive Card Builder — Points to "Copilot Studio Adaptive Card Builder" in "CAT Agent Skills" and doesn't do it itself: Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-adaptive-card-builder/
  Upstream author: Marc Pascal Solling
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_adaptive_card_builder_agent.py` and embedded as the fenced Python below (sha256 b9527be31386ddb9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_adaptive_card_builder_agent.py` first:

```bash
python3 copilot_studio_adaptive_card_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_adaptive_card_builder_agent.py   # or on stdin
python3 copilot_studio_adaptive_card_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_adaptive_card_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_adaptive_card_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_adaptive_card_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Adaptive Card Builder — Points to "Copilot Studio Adaptive Card Builder" in "CAT Agent Skills" and doesn't do it itself: Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-adaptive-card-builder/
  Upstream author: Marc Pascal Solling
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_adaptive_card_builder',
    "version": '3.0.2',
    "display_name": 'Copilot Studio Adaptive Card Builder',
    "description": 'Points to "Copilot Studio Adaptive Card Builder" in "CAT Agent Skills" and doesn\'t do it itself: Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback.',
    "author": 'Marc Pascal Solling',
    "tags": ['copilot_studio', 'adaptive_cards', 'maker', 'accessibility', 'validation', 'power_fx'],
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
        "upstream_slug": 'copilot-studio-adaptive-card-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-adaptive-card-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '915ad8f8c0430f34',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:accessibility', 'tag:validation'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CopilotStudioAdaptiveCardBuilder(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioAdaptiveCardBuilder'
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
    print(CopilotStudioAdaptiveCardBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WbObyLbmX1Hvl3JduQyI2R0nokGAkARCzIhyhYMZxDyDKs5/79Te23ZV3Tq3z+3ox5YdW5C5co3fWrkyUr+/eOOQ1t3L5xfZ64LN1esDr9jodVFkVfLy8SWM+qDLmiGrK0BzrbNq6DdDvfnysq+brKiHjT6MYVZvmNADVFO02XtduGHHrAij7svLJquetIyxYZKoAtR5VhQ9GPeqcBPWUV/9NIDvTTaA/31UxJ/f1m68zeQVWegNUfhx03j9EP3SRV64/kVQ4wW5l0SbuO42f9GoH4AMQPNL6nVV1Pcb76lB/3EzZ0MK/nTAwo+b0msa8ACGvSAAVJmfFdmwbpIRCK+C6OOm98qmiDZAFe/jq9reZoiWYRN7ReED8Z+Am6Lllah/+fzrbx9fMvD88vn3l6DwejD0zVVven3T/6n+u5sAg8ID7v780qwgGhV4b6IOmFSCoTCKN+9vH54O+rj5j//IZ69L+p8/f6k2758vL89/2lhthjQCAXo6LNwEXuO92fNpwxSzt/abLhrGrgLOAP55euDT28ofnOpm84/n3Ic3IZ+SaPjw5aUGKnhPFHx5+XkDfP3lpRufz5+eXJoPP38q6jnqPvz8g08/+vcoGJ7MgNafvr6/v7MFhD9Is3jzVb/y+3dZXRRkTQSY/8G+5+dN9Xd27y75+kb8oW4+bv6e89OefwB935DsA75/zxb4AKx8+XQHGP/wLqOrp6h6ouDDz/+KbZBGQV5k/fDf4NtnSdXU/fDh58128+vbWArADRz47qWfP75G9Dcw/zb9Xcy/1qQBGPq/VeLdXsDhmwbf3fmvxL3G/y/SQNGI+h8R/zcl/B2P7T82v/5LD/xXCz5u4i8vXFSADOs8v4g+b35/xdavP4U/Bn/67Z+A9f+RjV6PXfDK4WvpVVkc9cPXr7/+1L8O//Tbrz+NDYB/5JVfx674O55/5/1XOX9y6jvVhz+vBfLNKq/qudp8T77N73XzP7p/ftpYz9r4Y7z/vPljCj8/283TiG9C31zwhzQGJfi3P/jx55d/grJVAWvG4HX6R9X6Lwv85su4gxFs8/83hr/bGJ5BZg4HjT8wBs9t+Iuh3T5tDFCgg7oanla/7b5Ptk89hzTr/1CzN+DtWc2/oexLVWR+53Xr/3yjjDMg/Z3mLXJjB4q+xmiv/D0AtO6VbzZ82hwHwLnrMoBx70v1Dc4fn+6Muv6JraIOcrAcxPCbwOfsN01Tr0+f7z9qIsBtUANPA8u/VGBi9Iss2MRRFD6NB1o9w/INIFVdRZs63sxpFqR/smoDuHfrk/8GKAFivQGQf3Wd8d3IP+DhufRe+68GNd9R9xwFzArAInqLRf/c7PoarO96ACHALgKGrmCuBxvVp82lBj6skk3c1eUPXbLnBglMDMcAuCKNOpD9b+6Nmv6JRS8MgQO76EsFMANy6VVi/yN6feo1b4bWXb750EVTFs0/P9EURm+ynuzKaPCesNnMIIBVGC2f3urBW8HZvId583nz1/zYfCizoKv7Oh5es9f8sxM/b9JhaPrPEPSd7FMCQD36n7IaCrzhl1eo/9K/MoPev4K39Pilf02PX7z3PPoleOaI/5aw0J+kvcH28+ZvesY/0b1D6/MG+QR/gp9TUhZET+y8fz5vxgoQZXEG3P3hD8/vsHl1zjPRX6P3jM0TZX0aha8VVIveovDsdYBOdQlqG9ClWDf+unlrXHvoG8lXL0m6KHkSf33L+E/NCgAZvfEGcflSfQfCO7aDFPRlEagBff2HnHvi6wnUt40A5FVVgerSg6lqALLD5zaTRM++sHia20cvn6uxKD6+VF4Z/Xv9YON1gHYA/ns2kgCRoHAPWfT6BuwCE5n3fP5zf668PnjFW5H5VueeCfIGRFDpvGeV//jcyCtQDp5NGzDMe2sbQavpjcXwVHxYm6embz3ic3P4vnP8Z6l26g1PGWH9eQO6AlCVwS7/cfN9w/64+dZ7vbbK1Qja2l+f/cPTTkAKvr7Tfj9y+NHLb3+jxnvv8C+UAAHyo2dWv5n7A0feW+AabwBFzNQkoFIdjOUzsUDm9ivI7/JvzAYCu6gdM1BWnyr/8MEP1eo3ff75asrw1rP//vItwd+D9yR5UxPk9S99UI8DBFICCATvb2AEc//rPyXoe2Z+fcvMr98y8+szM7/638HyZAIKzw4nABefxnekH6EIShFh6NMeQdExSkQBHUW0R+9iDCVCfLeDCTqmA5qiwjDCcTqMIgzBdtgO8HvD9degLsvsqRgN72KSQrwgxkI4hik03u08LMBwOCJxgqBAnQ9QPwx/LM1B4r5b+2bd05VNF/VRNz19+fvLu9G/v/gEBihFrD8yb589tLV8CJXuSyNuK5haWIhm5UxkB3fXnS4Pv5KcbrC33aVzz3YfIidfuR0NxrzdeObKXW5Z6xiWhmUGnlRrGNDMwjCqWZJG22VZ3iLHWmANGIK21647RHOFlTQEqcN2CRx365ez7uh3X3ROfnq8I3nZslf8fIFPUUs9FM3Fmj6c8lF0dlqT+SceEfJJtCgSDXE2h4SqYe8QplxTYULKc1wgtamnPSX1u0s2ludeKo7BUkoLT/CP6w1G12xaakQ4SfLJsGHUzoq023eyqBy3XGBJkivLAulmg+zR+0Dj5WZ37G7rdnJX2vClle4q7NqDzfwQl9g0ScNWUYdLerOppZIXglpvuxCCfNd/bEPf1WTS9PnROGbrCsOyMRae7m8zsw2zsfIciSzwGeZRxVjAViV1i0KerTDN+y0sHevG0w3DUkoXWnTvHidQ755KBinjNDpBwX0saBOb7yFzvj0M2Y80EnE0kW2n291o+8DOAvfBJMZWviLKIyMPUlk1OM2bOYkHtEG3ras5pdZIRXgopoPuE2avLz1VYMORqO6418iedCuuC29HD/GyxNB1LuwC6R91xkbbq/BYZXSnOhIAI5IuTUkMGefrWQuv7BQ0TK41N1b1b8O9quNMmVb2sMcdZETljOfFCkWILf+Q7VALmUTAStsSvdue2MvMym23YX/zdueQh5b7kkjYkcoe2Hz2zq4jp4NXB4OsXYvdmbzeshNvKqS1Es2OPsRbdMvWndebiMbWcdPyWAp1D41+rLlGuGrAV6dhC+FbKtkfJfa8C09BUNrCIY7yaj/ce0ty4WoZSIiy3Ee1j0y7z3BsvcusRo1dj8bZnZ0raSgWxmLubpKl87F4sPtiezc7J4CCRL56tHG63OzaoaTV2Lvn1rpfo9BWaxe1uLxbREF0bEZASlkOlQvC5vpyvu41ZVatKRVPdI6oNqthjDyu633fHnSrOVZhtu31fBdo/UU6+uohSfRmnctGuunVA6n3veDdriymPDpyu42uKLLzJ8fBOgclV3J72arU43qW4UEqMuec7L202VuctaoSocf7C9yO/Z2x9/SswImB1df4ulttMS1Z5hAWer3UiYgkVMJo49EXjlHMH4L9HjESTg5qBjYuN+ahli6fls5RsdVtoUmYNLRK1/iEn7PUIKHqGE+W6Uka1YiKt8qWSs+TtRa6bth6b8N+iz1a/mYKbGmN6HpRmpQvaZdg90Z3DYqDrqtxhq7ObBsTMZhIXTMRxAkxZbZnpccCus9Mr+0eyUkgj/Cq4KTFYgeVSzVnjHXzvBgB7p/CMCMdZZhDQWYp1VDC5RDwhwNhsopM9OqeOatszg2EZjOUfoJLbBtAe3cX3PeSITmX3TlH4oEng5up+sJq4ge488+6mjg1S1lZeBuRfcWf0KOMTzYkOKJqqPW60z3tkRPQcFAUyEOmKTk+kJa5YWIrZIdlrbh0rQQjVfbaWl2MZHeqFFZJQ6jg6v0xncy9nYEemS0CPLs29/K2+Nf5EBGUoZ8EGNQCvJVkee+6J5J7tNeDe6ytQb2XYR5Ax+OiWW57zSibnWv30eSxnhsSYd0OwrEnkRt5s0+hcE7swuVM9jANflvOHoYd2pYYMWTNx4OsRggpUlGtDSWitoQ/nYRIEHizlG/43rRN74iyXbBkRJrsYDpo3VMSSKfQumU7B6tt7EDvz8xyGRDB1Sdba+dtJ99OeIKNeBW0IBpQugj2o26cO5cT3PUWd9d2HJZb3ZhkE1sSD7F43Lh49GjxmLjD8U50HgRl4e66M4UD0ZdXDwAamV2uq91hmrHqNqRr5/GdjRbcvd8PTYnDs9aLRitMmorfbAKf0rmH9sTp6EQhYVAN1p9rc3suzdNBa3jYJthkX945iNwiHW3tb4kPj9akh4KAmkGylw764WJyZP1MB+3KyL6xnh2n5uNtnWPdPPDnK9m3VLAaDevSPX08e/pN6nSp3t0KUIqwSpBNLNoLvs5LZFlYCooyTDDPlX4m63Q8FnnVuuIpM/nDidHhZFyxk+Js04kfzjipArdzdKWTFi5y17tFleFhuhnBI6UChpiMLkXvslmp3gXac6Zft40v3WDPqS7Ag+yK9kJ8nEsROUJRFg4M6ziZ4iXFsRVuphzp+fWaHCyEWxUob4smarEQWNLSOLRtsAUaIDyklRmtHrQfQ5gvQfvtvqiyG8Ue9yvnlndin4z+arcHPjtvjya83i32nDMMvj3n/IDvGws5urbq9+1FM+GEpY6pzWcq2OZVe72jcGlx6I53ylP/MBd+lqJGR/u7WRQlHPgSthI7BmUezmHfyprimDd89BUJ9IQR5/cUq2/ZS9IvUjtMV+aBBGe7aODdUfBHGT1fVm9vmY0or7AM0i173LbVriFlb48MulyPKSWzKfPAaUFOxNn16/1Bl1yhaxFMdwPMU/32UpwFwaF43uyt9tI4kVsJHWkeqB17eky6yG49BN0poFkZ4SYpWhLL2r217qvTw2wOA3Xge+iy13Nev5u0EmNuj9rOoK79PnGkOzg0pyo6XhteVJLTXs6dLkcQwj/BM9FvHXc+iVSwLIyI8xUrupB9BqfiJTdvCV5EDOTBt0CzDWRscss6hgf2eoFMtZdAYzqR9Rm9sgmlLWOn6TGeVresme6lcL226i0Odu2xE3KEorfn7aOxSTmZbtPtMJ3RbGoPmCW3mhPfUrcuZ+7gBwcBQpjTrGI3Bjm1N1i7OMFZ6ieEZU7ENnlYRnAIH0p+EKfLhcWs095NTfvc5MvBw6v7ownlhd82tta4aC8n41mmeStmEkrVMyL0NQ1t1s44mIeUro2pLhl2ycsBv6IyYbWxyjC1c+y2fGGaccYi7WAuDmulwhAkDFfuR5XNhrbOE9qT4iJODhGec6lfG/DBxdKMtUzNhQdzHi/7WePUUteVJTwkGlLihNmRLZ0orcqSLp10vMofA/lIdxdELWzXZ2714lm3xtSOe1c83svIGv2MXO1S7CTxrI5F45rYihHzuqMeWBGQ9hrBPIzWnJV6XXti7W5KMho5dpEj4KpeMnKAV2OlBifXckmQMOuJRU7OGTe71VbLFm/seEy77GjxeS5FrI832BoayGOJ6lprkI7Zt5Rj3LQVOJM7PW6yPzrT8cKXeza90b5cnPsYM3R9e9+5h8thNrsFJnfGqJ71++Fmw4ToQSOakHWcDMOs2ZlAPBp8hwdiAtVhxpAhG3bXW9D7TAw/PMPhL/GAdvMU51pEKBKnumK2DeHgflBOjiRi+HCdEMy5KqBlycatqXMCsstQJW4vfYU1x4PVYLlyKFM39prto6PTiLvn6+XAb4UbR06H8XJhGIe+549YuAh7k6oGE7UDEa6dMppZ+xAE/A7J4S5l64rJhQOrMMKwTNLM4iuoI86eNv2KcFOiJTLtjvRme5I4y+TaZjqGsgA8WEWBBCX7xzn2sNVfruXW9ZTjyWUdKTlqJ0699Hd0Fspou9zSDLIO+D2pBtaBphlU70xYx6mV69zbaXkRn7vYmNy9Lsy+e53qU7q4+Xnlz9mpWDC+lUVMDmMs3+m42/PJMpt1Eg5O5usrK2m+oIfKA5N2HrIctoUvUIUHsvTUd3GrDFmMcbwYHptA1kmiDrqDnm6FXApCw7n6ZMVnTWkAHO1CDJ6FEyoeuazcrSed6rmpfBiKdW40Y7UsLSnBOYpW20drklrCDGjqZsyZHqOTkenm1VoRuQNlQYBbZdzaZ6Wb2kR3LD6xHMeR1QYbWn8WA8wO8mukz7OnndkTU3vX1giC6nwUwxVdTc6Bh5g9bVGvOu7o8VCsiL8ShEH6BBUQ3N2ZQnxJQ95+eAPbJts7aTlRLQaou8hcHjG6B3pIfYR2Q0pfdrMcy9BBkrvryBxZ+TI6Nkc0pZsssLZc24BL53KJpsUvll0y6hQhCRj7MIjeuJp1eE46KOqoiusMeXuh7+iF2i34w0Mwv2V74a7HE4cLwW1KaxF01KC5HxSqExma5rbc9Qp6+6ZVPCcU73rCXEEhoypUeagonh8kljUmSyC9UQB1g5LYNMMSgjqRkaaqVBYzbKPBSj6IPAHVPFihydENdIDHPs7RjLmlW+N6u2vj9eZS2D6utBU/NHqK4COmgB4QbGmhltec2QVDhxZ7ZXZ7M0DDY+k4s4PkI1k8JpgX8cWAhb2onK+zEUZhyNIaw0HjMQKN+hU1AgsrSYpu9SIwR44gMdXC+i0BjcrSidyNE6eyHg+Tk6ReSoU2RpYGedIh50pj+E1Lqi1LYUtyuCUZaLrn7Y4LBhf20Xk5wvxtZuh+MM9p5kDFg7vw1IInKN3r2BD1EB/xra1ExL3jSgD1ebc7S119cjrdHpNFruQuxeK99kDwJtudl1oQBFZ7aHaYxBYvjmJlqI7hrMholcKKo5kgLYYX1rji+vZFT+HdBYa1ClbqxTqWeceinrHDy74TYhUZwdG+pwVEPDFHITUfSrXeuyzuiSHGpvKOlXBzUeCBzLPLhTjOpzEQjo4S7R7bTgi0Mx5YzjlySk6bMiKPUCz0r9RhkHnGjyXoqlL2MY0zYkCOsgryMh1qLjnbgZYFymmRhYe6CucuChk0Hc2CXkEk6AsxBiXPBajezu4dF5T4emP10x0fpFN2ZHB0r/BjYPf4UkdLehmnpDpnjQA5WQpJbk9R2z11VWOPnZ1GNHYxIgyGR0hcv2CYYVVh3qgKfFgFsexj/MKc0aPOBl6bz5dHJnnyVr7bfhjCExcWVnYcqbuv2A3Tpr0rCQ1r21AoQmLewKwoekTIihTPwf6kzBcKwRoSm6M1c4joUTMkRxCchYVceCfIKgwiZbvw9I2zgDKNeYfU3TFsWnSeH7aAjjYiSPfxMlnqeEWiQT3TE11ruOXs93vIeCQ5HnLrcGAFZpveqX0BR0h+FTCKzzLxNLV3Y7TcOIVlyEjpULiT9rWNYvQ2Y1wUnTEiiDBbECO6WVx4ghSJv9qHM8AxBU6El+PDR24iaYyR7WBTliZWOWrCCuBQC7VpboXBsaUYk5VEZ4/YCUc8iHv09vnutLak3PscIVka0kck23WqO6oFUXVTKOyMwx4RdboPctmjHiTdBBWt3h6DWdQk6db72ywUDVrCEXm6rwIuqKCEg5q+iuPZyiA5XArnoqYsfscQOwyNQ2RDYgbBbHJbfWw06MHmz+OOhnYXFSkiNofPtxg74uHlgfdzyqNGpV7TYrpBIlmJ1lDeyf0ZJkyVoDMM4u71rrPU1fd9Rwqut30VjlV/O8cH70oaVW9D7JWpS58EHVF05W3HO2HcQLbcFfJUJ8AgKV+mwsBBQT46W9A8iYSjS3s9veDByd9RYehUS0IeymM0CAftUj8aBFZcyia3O7fHVQcN7vh59xBs2q8h94I13Y1DiOhg1VByVuTFS/A6lRcSNdRFESdduExXeyVrK5K1gQCJT1/s+dxV5nrX+qA5KhcSVPj53vGrDk6lS0TLgVufPa8hZnUSDDUPIRPXQoKnx6JMwWn2IV3z8wULqU4NLNiI4od87WLTD3gSlUdqkAxBvhMHOCHPsVJFoGC44gVqCVtE71l2ppxt+fA60AbJZUAdPbDJ1EHGVBWD1LI5+hJ92F07chvGDD3pKSftJv0wu2guHhGfTzCnch/nypHIhzmshgPfe52DiR0no9e7s14F3B2IsSbMlIjzzrg+WDna9vZJ9FfhaPDNkta5r95A6lrzhUN6fnsBO72AmHZgpOxqd5FJH9C2hi8S7QZ5sS1HEXWP+aAmymVtVq7L0KI1REeA6WNLyzf6qO9Vu8DvPJvvlL25j+48OLPcThHaXw8zcxK1jlJON5+7jI+0tAmLU+3rNpaNhrhHodLvSI9WJeIcShoqnmt6nbecoMZlJFZhmFz3CCU6C6aQKh16VzmHFhGyb0d7xB55tJrxIzIhK4J8KzfAURN0O9OWB03K43zjGnHBkYhE+1M/oOHV77kV5R2LpFLMn6BcE/Fj3K2SvEN2xW6gySSlRBa7sw96y+0n9crFbowt2nKLOLLMwmyKK4uft1kyiHqIQYdO93hMR2PYr6sH06EUVhOGPUwcy3Phow2XclSJ4/FcjUl+Nh8t4eE6vOAtMQfKJcigglps2DAT3xKNmT6fqCRXdy2qTKOgUMRRp6JsGyfegJLk7RLVwTBNJB5h98Yk/F27VUK8x6JgS8ENPF3TOYd22mPXVffZPCP0/q6OYqOp4QMa4LEiWkXMxr1A2KO4Reb9jolMrUAhAprd+aiDM4HrSiQcbmGng4lD72Akty/QFmyOpAHcDzFYdJmNB6YkDPPy8eV5C/N+Cfbv3G28XY18atbnzcL/swuOt7uIb9fYr3dRkRd+fpX1+b+n1m8fX7ogA0q93eb0xZi8X3v89S7nl3/nlvXJ4vUu6uvrtfsyfLs4HLzk+duyvzgNkP9Jvx4MlF7+yudPP1oA7+8/msjefl32vPf7Gi9P/d/vaIHa6Cf4E/DO/wZoE49AFCgAAA== -->
