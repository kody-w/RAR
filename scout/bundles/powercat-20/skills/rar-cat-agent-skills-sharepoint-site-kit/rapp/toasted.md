---
name: "rar-cat-agent-skills-sharepoint-site-kit"
description: "Points to \"SharePoint Site Kit\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_site_kit", "rar_sha256": "2d2a554e38e7887d6533251d338c0688b2c2bf85db7207afb888f04d8a0bf022", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.3.2", "author": "Manuela Pichler", "tags": ["sharepoint", "html", "site_pages", "branding", "landing_page", "list_view", "program_management", "design"]}
---

SharePoint Site Kit — Points to "SharePoint Site Kit" in "CAT Agent Skills" and doesn't do it itself: Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-site-kit/
  Upstream author: Manuela Pichler
  Upstream version: 1.3.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_site_kit_agent.py` and embedded as the fenced Python below (sha256 2d2a554e38e7887d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_site_kit_agent.py` first:

```bash
python3 sharepoint_site_kit_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sharepoint_site_kit_agent.py   # or on stdin
python3 sharepoint_site_kit_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sharepoint_site_kit_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sharepoint_site_kit_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sharepoint_site_kit/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
SharePoint Site Kit — Points to "SharePoint Site Kit" in "CAT Agent Skills" and doesn't do it itself: Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-site-kit/
  Upstream author: Manuela Pichler
  Upstream version: 1.3.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sharepoint_site_kit',
    "version": '3.3.2',
    "display_name": 'SharePoint Site Kit',
    "description": 'Points to "SharePoint Site Kit" in "CAT Agent Skills" and doesn\'t do it itself: Turn a program plan into a SharePoint team site: workstream folders, a modern branded HTML landing page styled from your PowerPoint template or a photo, filterable list views and simple upkeep.',
    "author": 'Manuela Pichler',
    "tags": ['sharepoint', 'html', 'site_pages', 'branding', 'landing_page', 'list_view', 'program_management', 'design'],
    "category": 'integrations',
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
        "upstream_slug": 'sharepoint-site-kit',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/sharepoint-site-kit/',
        "upstream_version": '1.3.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7817f1e60de44bf6',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.75, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design', 'word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class SharepointSiteKit(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SharepointSiteKit'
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
    print(SharepointSiteKit().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOj1rbmX1Hni8tX5WRGUB0nokECBEISIGaXo4J5nichx/nvvZWZVbbP9bk9RD82VZGCPazxW2svtPT7izeNadO/fHk5e/UUld5GyYK0jPqXzy9hNAR91o5ZU4N5pcnqcdiMzebryy31+uhtYHPLxmhzysavL5usBlN7Rt8wSfScKbKyHMC4V4ebsImG+qcRfG6yEfwfojL+stGnvt54m7Zvkt6rNm3p1YAKYOFt/sRijMDcAPh82SxNXwxj/xyImzKM+uEzWFs14K7e+D3gFIWbo36WN4BUmNXJpvWSaDOMawkm4r6pNmsz9RulWaL+O/UK8AVKNP1TlLQZm8+bOCvHqPf8MtqU2TBu5ixahjdFhgwsjzZTW0RR+wqsFN2958jw8uXX3z6/PGdfvvz+EpTeAIbeLdU+GT0NBewEdgDREjDVrsDyNXhuoz5u+goMhVG8+Xj69LTQ581//EexeH0y/Pzla735uL6+PP9pU70Z0wg4xBtGoFzgtZ6fldm4vm6YcvHWYdNHIzAwkBsYoAfGeH3f+Qelpt384zn36Z3JaxKNn76+NEAE7+n1ry8/P63y9aWfnvevTyrtp59fy6f1Pv38B51h8vMoGJ/EgNSv3z6eP8iChX8szeLNt5vC7T949VGQtREg/if9nte76B/kPkzy7X3xp6b9vPl7yk99/gHkfUeuD+j+PVlgA7Dz5TUHjvn0waNv5qj26iD69PO/IxukUVA88fB/QHfIkrpthvHTz5vt5tf3sTTyAGA/fVjp589vHv0NzL9P/2Dz7yV5Rsr/rRAf+gIK3yX4Yc5/x+7N///CrczqaPjD4/+bHP6OxvYfm1//rQX+qw0gTr++HKIym99j9cvm9zds/fpT+MfgT7/9E5D+X5K5gbQQvFH4Vnl1FkfD+O3brz8Nb8M//fbrT1P7nni+TX35dzT/zvpvfP5i1I9Vn/66F/A36qJulnrzI/g2vzftf+v/+boxvTIL/xgfvmz+HMLPa7t5KvGd6bsJ/hTGIAf/9ic7/vzyT5CnaqDNFLxNf09Tf03om68TCiP45v/n/b/J+0+XMoKgcQKjc4cNd9E153Wjg3QcNPX4tML7uQqyMRC4B4k6G/6UoTfg6Zm7v2Pqa11mQIt+/e/vK4EY0fc1736aeqCHxmhv9D0Aq/6Nbja+bsQRUO77DCDa+1p/B+/TPiAChieSyiYowHZg3+8Mn7PfJU29If387o2PDAhQGjR9+NT7aw0mJr/Mgk0cRaHvBQWQCpAIv+Ojbmpgw3izpKBw+ItWG0C9X5/0N0AI4PsNAPib6fQfSv4JH8+teeO/KdT+AN1zFBArAYno87snnkfb0ID9PfBQBshFQNEVzA3Aua+bSwNsCBDw5vUfsmTP4xCoGE4BMEUa9QBV7+aN2uGJTS8MgQH76GsNUAww8MZx+MN7Q+q174oCLG4+gSMGpDyQuyuQy995PclV0eiF3uhtFuBAgMr763v0v6eXzYebN182/xovm09VFvTN0MTjW6wafzXil006ju3wBYJ+LHtNsjGd/NesgQJv/MV7EvtleCMGff/4UX388oyjX4pshP5C/B2lXzb/Uvz9Zc0Hir5skFfsFX5OyVkQPWHycX3ZTDVYlMUZsOynP91/IOTNDlH4efPmqKcbnoAa0ih8S41a9G7wZxED5GkqkLQCryzXjb9u3ivQAfq+5JuXJH2UPBd/e9N4eG1XgL3onTZwwdf6h88/YBykoOCKQMYYmj+F1xNKT0y+Z3gQQnXdjCDMS0AU8A6f50cSPSu88qnuEL18qaey/PxSe1X0byq71gPpLAIZZHjWgABtIAWPWfT2BMINiOU9cf18/GtxfX278crXzdF7SvzH2u9G9KcQVEyfn7lyfBZDnzchCMLnAfMZLAe5KXtG7lPccW2f8r2XfM9c/+Mg+M98rdQbn1EWNl824JB/Iw/+/jh/n1zeS6m3UreeQJX667MceCoLloKPH2t/vDH40ctvfyPGRynwb4QAbvGjZ9i+B1YU/o0qgEgfdVMGcuFTjD/0+oNd887jn2/ije9l9e8v36PywyvPJe+sQTD+MgTNNELIKwwYgud3WIG5//Gfo+qHy789w+lb8eb05x4wgxIk2ISGqEcQeIRR0Y6idiFJYBhKICGGUQFMUpSPBqgfU0To71B458U+RVExjIeUB/sxjKKA3jsgvwGnVtlTDhpG4x2FeEGMh3AMU1iMoh4e4AQc7QiSpAAMAswPwz+2FiDiPpR7V+ZpubaPhqifn6b7/eVDx99ffBIHK4/4IDLv1x7amt7Olv17atMPMnbEnBbHVGskFHsmazSbzkWdd5d7KffkLQnCpBg0Q02S6zJpx4sRxo0aB+L2FmzpaWFYTtKLVsLalArzG3WYMB+JCYLcZTjEKdBue4EW04ch5dFol6Yayw4O0VrL7rdSLCmZhgElc53uZ0IqbihmXU0ymlO/vMKlWgg6RaN0idSzAMPMSFJXKBEhnpRsl+gMKx3PPOx5hKlzW+5hWN6KJEWYScXYKYhWF4ifLVllII3nz9YtKXPT4itOCWBeotvK0vCBFXI+JC7i3ruRhja4in7ZxtqlaO25xkfspvm19TjrO2oX55zi3cPec3IvpCYW8afHgLqXWifDXjKvO74WpvycrhmBOn14grl5K91a9FQQBhFTyuOgagEBHSeXHSMgfygPwM5o6/L7CBaJqroVEK2TvJvttmKra/2qNDjPQyXd6HBtMW6j2YIn5f7KzmbIBUJHZwg6DfjljD8EaV9TajztrliLkpWvxDBczB4XP4i0J7rWMqYxS++yXNwzJBLJQR0ijnV2gXuSZ3h3cH1L7kJOI3e1o0Cn/e6u5HTdsLEuI1jTNrKHOSdBWep56W/J1fSdNK1xPTtAiyz2rGr524eUyPcg9i9bx3KGLvcZRobFoTrBifPgHC0VLgvtQmN621bXJh00/nzwNBd3+ZA9yaiBjtzJrpx8fRhuNWhcfvLdjvRdbFv3lAXxJdNRcHN3slyF9oZ0T7e78zFXcDyCt/caDit4hmoM5lRWvDzO4+IKBhks2CELl4rZCTTEQw+RE3FOMc77cMZkeBkBBnGV2K48wxRRsHN1/qwSYkJAudHaZ4zXvGmvn47ato1Mgd+DJMFeblnjUh20vx4PiY4i91gg5zYxxiuzqnp1XyBXPUnFYDFTR00ARLm4b68gm2jGVfUneL47nf3I1Wkd7qtqwHXs8EiTcPnRHD3icQu4g+m2k6oxrVjd8czVLOp6qhj9UN4y2SOtU3BgcCiW5ZHcbhUZwWm/xOl4kkeMOl3jKlPkS8GUxX6xzSyksynsEn01xKkgbhGux6dalpZTgt3Yfd9g8QUdPSYVeFYYR01lhuMVT7jTrb84hHzBc3O1rSxmzEPJ5JnR4yzmEomD3lpWWYWhY3Ys2LbSfewRbJVe6304mXvvkSkisdbm+ZpAy8yv1e2mWbfBlAUTeWQGkzZuLna8XJ6I2yLxHUazgtofg0KgrXO8362+6ul2qHsX77SXatKWkUpvEvzBrsva2iIexJ59XS/nfC68uKjWBKDzitCcOh93R9k7oHRt0oa3HBuWITDOXVS3bzX+9OhWhl9aUVCvBndkDux+Rz2myZ0DipFEkEZmrtZ6bl1NA23nxj7tAuMWDs0JvbT7sFsGM6NTktjXeyUSkyanO9TJLHKfXbgqs7WJao3QgZYYHX1/Aa7pGp5KiYOt+bh+axcQ1aTgs5F9hgTkwXXmreYEjBRulybGF6lKoZq6KYPgX+CqOB0OVE0UzRm/S2ZSnq9VT+nckSWzqZuvanTOcb7gqz46LM7MA3Ok3mFweUqkBNOQaczpC10aJSm5SfbB4MuJlrss8XZiFTWWsLPXohIwNUIqDBObri3MpRcdRRKk8rgYzOIRC2WoqxizHbVmpJnze5ZuDVmYKT4zIlt1Mj7KLgPraavjnWC0mJqIux+ix6y12/3NmZTIxfYZddTJjkswWhLoupoDSVaQO63fr4cj245kxtEJOymmSnRYcVfup3KGsDjZ1idjvxtWwwuXEyVYx7KklHadjrET7E+Ctxsl0obQo4WZsLAd9gdXUbCB3u5tKJ/gwTvMcPYIgrumRT6h6mTJFlcllEXUN0yPwMbDMHSP/eEodF1vIzEIam9PDA2c7ZlSl7eoD9nkPKxMRHvddRVMKbcXlUf59fIwtLmJYqZlI8q4HCrJ5hw+ntIj3q0ChBwoNIwEzb0zNjTWAju6rTqPSTdJ1Lqb6/piiVVGDQxSLNF2tDof6xzK1AtSNS4cop2HItRPtuuCUNkTWcOUeDcMOx1UJ9hkpQFqXPZYum2MAUF9+oHfAwmYGw0wHr/K7GmwiBvN3Pk9zOTKkukVKnbVipytktRalix2KQapd2/b3nO4HwVGTHya6PYGfNkuVew62OOSGD52WPd04bXt1jMCI7N7tCNjxSwgUyYgjpwCYBxiS6p2ZKq8ZIv97diauAP1Imt35Am3PFHGE6Vmbm0o4oySbdk9nLinw9QvveR6VasmHFO4J+GmMojMeFoGO4WpkwtnpiJGtGYmsrEBzbDQsKY7Hr0VPauxVNg3p70F1U6+nmueZ7aOVDz4yL3lutvi3nRra2FGGlUGJCrblCM2QjvMvMg3K+Bu2AwkKoi6yewiti+3yvE5zZpi2bdo4ZwHbpKWu8Q7MJ6vRKyW96dtfbglanJGAgviXCWSDOGUY8WtG7ZsX5xMKzERqHA1D4LTHk5uBlFsqfohtNAdbUp+SkzYxSet1CScaQu0U6vbpNCW0h5UWPQSp5XBwm3P1laGNEJ5lFKnvrQZfxy2scntjoVQna26r2jY8vll2ZlzfbZaSuF89f5YZOYYB7Q3eUfDpqyEc2pYKi+kCGuuezrdkGtZWexlzJvOibPAJlBvskuc84/DGht3GxYekHSmmetIOemBIDRIx4pFY90zeqx61oxD42Fxps+RuSFaZ9NWMWEq99dmx10HruAu7lA4NsSjeqMty2Go1vxqCFM6hLjhPaY2S32ZLwRUkHtn3Usn6qb2N1lvQumQWKjgUZrZGw9Pf5SwxMsDh4pqQbbOeuBwPSQyqaYbiWMPQd0aXaGee9dhTwvbqnI1SFskO4QSVHaSpXGFURMH3q1BEHSxykFSxsK0DY79q8AIOLfIekQd5KDwjjvrljoJP+tXK1PVXhdrPr4MpXmQpIsVp2d6u4QGKTmumHEyer1gveab8z2fkbHNDXRaMQXlfe06BEbkbpVRy41xPl/0aCrwI3Z2SNiR7FUtbS7h1+QGSibDl71roNLKmWNkc+mQrlKdPQMTmO+g+66lEmQ2Oy/dcs0tQnG89HJqaFZ2kM5emsVO3jz09Cwu6yCs3OTIugidCDtezmpJawgnzusCymV20CKPXh77Ud2bDEEEO6ErtGLwtG6dh6Ur+GPu+ym9WvIZPGVOQOaPrr65Vw9BIdvaeg1OjTehHjFTxWJ44CUVr404jdzHTX+ggbxj+am7q7t2m65H6yy59xr1pfsiXwS28+TOVU6XpiScJsrTWC2iAeapklAdlYkMJie51EoPADLrg16nVFirJd+ROKrzE8xSfLlnxFFVUzZ3+GM9NMMdFFP+PpCo2dj255BePX18EF0fsD2UgFxzucaUBCllPQiDwovq+c4/yE62lyh2jPMZHOuG/ABvn7OP5HBFmxhXNqbvtWh+z9t0zhW/B6/Sa5ZecRGx0DFUTtHi3OcV7orDocwjquyw62Vnn2jNIC/BuV2CaatNsudeDZss6u1pKHAoqkNzwh1nW9bNiVS4Q9ez0p0V1eCk9IndmWtXMrJ9CodrcGkYXjVJaFfJ9trt+sKLkMd6jnIBdroLDU6gkjujdbV1O4q8TV5HgLL2eqJrD2iU0h4Kub6ru25ThMfpXl8PqQXSlj/6aRcKY1tAfq9Ps+efnBldQR3sVqPeO48hFqYrDmn6jVN0b5QBK13wrtXJCmK2VQ5ckMziaUR0U7RFdHvMA3BquanLm6kNEBR7eD5bRMWWVrtXunMemvgBon1GhwcCFeL7IsmX9G6d6gQbAx+Brg8Yx8CLSz/E3VxVl0kXRjoiyfFxfPjpNpMcT7lXXI/wMDwOF0xRmABFIL43zVO4PCA9DJg80NF5Zqlt3cnQEMBcuziYb3uGaXisjQ/X9sBgYXomxdtByHxw5CMyf1TxrYicb4t4vApYkYqBozSyeHZRij1zuHSkrAbje6uX1jMaHOXRP8FToc13BD72jrpHk3M76QiVA9CIRFo+/Aob2cochHlAHgHIeiFAF3FUDZErMH5eKhJcey+VcjperkmA6bu28fFqh0AmL+OEIYCKIZWnkEbm+IzRwuQcdn3VTMJsJ6kHXpatZmfpO+kG2TON06qo6qzBN3QiOEkWQYdlQg/B6MI+ttxF97hqAj2MFy892lDyiEaOaggK0ZsbzkYNtItC0pwiMu/Yx3R/4CrJEyF+tWXNtBf36LP5Qs0Cifs3+O5LTpeBSlC8dx5mSX0mY/QVvAdK9c5T5JnF4Z25v+HGde7R0ovgPNtpsoXpgmKECfLMVWu5dR3pREzz7FVJvwpcP6ACfOH312So6SKwb5TOLtNuK/SQIkBktR/lK9zuioaXj1PAi/Y1Qh/bnnC0ExGY9imyq4M2Z2QRYXjozdThPHCskMxYdHfPbABxRNSrYuprh4OvHjljaHICP6dwceTg/enQDyQ7H86jvCtEnCd9JGjPkkB0ZUPLqxMoYvsgdszJPCsC3Bw4DEcH3sXbhExxa013pyHJL1lp7owMhWQJprZQnpxVKDik8RkUt41M3yPTbyRl55wjJ7xFEjkU16RrMJUh1sMjiu8X5oTvtNRxOgO/6Lv6QUwjF54eGhWudYWD1/awwb3i2grsfLGMi3NEluhMPwCinLCXKC5eREXTrYhR4AM/QRyNGhp0LOjxer/YSzDTrC7HN4ro8i2i+Mee8XoVQrykvjA4iZZzVKEutB07VGyj8F4WeUlAstkdbBmb9/O+wZdwWJvtnALmucYcSgdKwuBYGvt7pbALVayd0Nr92N9EVxlhMbZT+uwhEABU29LLhXQQApnDZjxdCUJfsQYaQAWu2KyIbANKFPKL+PARy14BDq15G6ccsncIsxcl/ZRad+2GC3TouNjqhEy5Zxf90WHb+Sif3Xt1vD6GBsUL6a7HMOfyo08pN8/xR0SxtqfDyBVSN10WInccxMUe9dAeSKAmedQrReXSRJYP87WhsfMRltdT4nq8h56KODB6k3R2j9Pkpfv9Q8EMl0cV19WhyH+owj0X5311RctA73pdWRmatUxK0JM2hdJjBR+Pdb6KahiFzLi4lDHcYiH0EDJSWbsWiqPSjJcMl+JyP04DXTy/uxqxeUH2ZHiMHoZwxqDRjO/89qwUU4XNV3kQPaDvyuwCZ6YxDiHPcbQocqlBqSes5bFRCISoOBKrxMPN3JPUaGMBERjHe0sKHRuO2kl9eLuODBGPmq1ZMEtikbdRPrJIbnrQzo+8EE5ap74TW/DyEzNO6HoI83DPfg5eZ9nVuW5hwY+iksSYZIsfdEzsfTwwM8u22krQnd0NVx3bTy9p7KgcTfR8BhEp22UtkXPgfNsSBgKTiRfMhqb4rduYrRWsD2Kfb4+3Uz/cLxxWU2tOYogy7Q8kbEdW3WaCSe1PRlgqdRDH+3FIyy044o6YPmWnsw/VutfrM3qtzovk3Q99QnVsfWRQUTCsS7lNfBtxIMRe8hzXG5XSSNXf8qU4pQsspWiDlYg8SzbmDOvBhg8BR68kti92lzGmOQ6AntwapDERcdGAI2p/DrZ0d5JD7HZb76fA8XgBFoSu5YPDHB5ZJSsj1yH73Ulclq3fXxxaqGsZHg+kO3Dl1hYEjODKS5JcLvvmceg7tDzHgs1TlOihV4dm8n3ilcSN2xeWcHBWL7FInnfSEB7qK8S4B7UPjg91d7xMoNqwWC9PKiLGhCCqbfTiokSN+XrPxlreni4Ewe9jy16c7kAuSwP1w5Wy56TZYsj2tNvNKlFgBAORD3aPoFxQ+JIGnQmdto5Eamlnhg+4UYDACRjE53tyLep819H25E3ZdpT3mODzD0ijLnDsuj233cbi8ACHre1h2HTYLQFPzZiM4YNEnyiJLqFsnvzDEp8XfQDphhb3AqsKIeOnipjgW1ytec/vSnlHhvw2q1AErkeHPO6dPVkbUA6qbURlNCXUzkY7a6XnXQsl1I1DRMzlcWhrEvjakL3mdDrc73EprrfVcpHdXcNyzYgLxIpBrb/S7i4c4csQU7E1Y/DlfNxdYQQnlCof64eMycc9RR9Xn/KOitNBx2Qu+50gZAEGys8dOOfaUEGMQCEcQ4Gns0zXCz8wVJPLMwQnOhLcuKZCLTmFgiwWHOo6E4kD6pwEOUnxdFGjAzCoYvBXyGEIhmH+8fL55dlz+ugc/U0b4b3p8Nquzy/x/5/1Et6/9v/e1X3r3IAE8OWN15f/UorfPr/0QQZkeG+LDOWUfDQU/rUp8svf9BifO9ZhjKpvbz3m+/i9dTZ6yfN3Un+yAFiajlX53PEU4tm1H8DDW0v/2fN5+7XU8+5t6q0ZN4zfnm35lzfdnr8feP5gA0xWUf3Rg8qSt5bQR+MSCI69Yq/AHP8TiK6hju4mAAA= -->
