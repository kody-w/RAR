---
name: "rar-aibast-library-campaign-delivery-optimizer"
description: "Points to \"Campaign Delivery Optimizer Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign's delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/campaign_delivery_optimizer", "rar_sha256": "ed4c4d6003f6e9bfa46b723eb5519a8fd9d9504846dd0f3a136767ecb351f9b9", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["media", "advertising", "ad_sales", "ad_operations", "campaign_delivery"]}
---

Campaign Delivery Optimizer Agent — Points to "Campaign Delivery Optimizer Agent" in "AIBAST Agents Library" and doesn't do it itself: Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign's delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/campaign_delivery_optimizer_stack/campaign_delivery_optimizer_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `campaign_delivery_optimizer_agent.py` and embedded as the fenced Python below (sha256 ed4c4d6003f6e9bf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `campaign_delivery_optimizer_agent.py` first:

```bash
python3 campaign_delivery_optimizer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 campaign_delivery_optimizer_agent.py   # or on stdin
python3 campaign_delivery_optimizer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/campaign_delivery_optimizer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/campaign_delivery_optimizer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/campaign_delivery_optimizer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Campaign Delivery Optimizer Agent — Points to "Campaign Delivery Optimizer Agent" in "AIBAST Agents Library" and doesn't do it itself: Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign's delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/campaign_delivery_optimizer_stack/campaign_delivery_optimizer_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/campaign_delivery_optimizer',
    "version": '3.0.1',
    "display_name": 'Campaign Delivery Optimizer Agent',
    "description": 'Points to "Campaign Delivery Optimizer Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Help ad sales and ad operations teams keep advertiser campaigns on plan from a synthetic weekly delivery snapshot: each campaign\'s delivered reach against plan with the gap explained, the placements with extra reach available this week, and the drafted recommendation for the sales lead to approve. The agent never books inventory, changes a campaign or placement, or shares anything with an adverti…',
    "author": 'AIBAST',
    "tags": ['media', 'advertising', 'ad_sales', 'ad_operations', 'campaign_delivery'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'campaign-delivery-optimizer',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/campaign_delivery_optimizer_stack/campaign_delivery_optimizer_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '3a73a0001dbc53ca',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/telecom_media_gaming_stacks/campaign_delivery_optimizer_stack/campaign_delivery_optimizer_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CampaignDeliveryOptimizer(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CampaignDeliveryOptimizer'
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
    print(CampaignDeliveryOptimizer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16aa/jSLLdX5Hvl+5+qi6S4qoyBjA3kaLERdzFrkGBOymu4i425r87dZeq7ueeeWPD32xVAVdkRsZy8kRkJFK/v/jjkDXdy5cX+sjQhvny6SWK+7DL2yFvavBaa/J66DdDs/n6wvpV6+dpveHiMp/i7rFRgViVr3G3odO4Hr6+bPIaCL7penvXb8550PndAwz6dbSJmrivfxrA300+gP99XCZfNmJcths/2vR+GfevcuChaePOf/oB7Md+1W+KOH5KAdND3gOj4btD/aapN23p15uka6qNv+kf9ZDFQx5u5jguyscm+vC4r/22z5rhyyb2w+y7hp/6D5E42nSvQ37q53U/vOmd8yHbAJWb1G838QLe5XUcfXp9BR7CuHoN9VUsXobO/1Ay+XnpB2UMJPP+1ZtPr+E9J0adnwyv9sKmAgqi12A3SdO9Dr9hUcYACQC/37ZdM8WfNyYY8p/IbuoY+LsJmqboAe4TeNV0j0+bMPPr9Ini9+g2QON3Lz89n/rM716BfgC/6vTNcRDnO7hfxx28IwAZ4gWoAG68fPnt759ecvD95cvvL2Hp9+DVd0J88OE7HcBMgFoKRFpgABDp0wtYSxBYBV5FcbJ5f/r5ufqfNv/xH8Xsd2n/y5ev9eb98/Xl+U8f61cshsbvn1CFfusHeZkPj88bupz9Rw/QG8aufobbDx2I5fPbzB+amnbzt+fYz29GPqfx8PPXl+/k+vryyxORry/d+Pz++aml/fmXz2Uzx93Pv/zQ04/BLQ6HpzLg9edv78/vaoHgD9E82XwzNJ59twUWOG9joPwP8T0/b66/q3uH5Nub8M9N+2nz15qf8fwN+PuWqAHQ+9dqAQZg5svnG0jhn99tPClU+3UY//zLP1MbZnFYlHk//G/o7QEJ2qYffv5ls9389vYuA8QFAL6j9Mun1xX9Oxh/G/5u5p978sy8/1Mn3uMFGj48+A7nPzP3uv7/yVoJ0rz/seL/poW/0rH92+a3f4rAv5rwaZN8fXnPsGcl+bL5/ZVbv/0U/Xj509//AVT/l2qMZuzCVw3fKr/Ok7gfvn377af+9fVPf//tp7EF9Ae19tvYlX+l86/Qf7XzJ1DfpX7+81xg36qLupnrH5V983vT/rfuH583tl/mf6z4XzZ/TOHnZ7t5BvFh9A2CP6RxD3z9A46/vPwD1CtQv7sxfB3+Q7n6p/vX5ln3EGzz/ze9/3c3vSePaUHQeYE2eW7DK6Z+fbMfNvXw9OCtZQJb0LvTIMQf29IGPD3j+Eikr3X5xoT//iaZ5ACWd5k3co5P9HVaf9X/RLh71ZsPnzfHAWjuuvzp9Nf6I2MBlhvgcP+ErWzCIn6F6sPgc/TD08zvs+fzj7L/CnsXPVfjaw0GxqAEfEniOAr8sABedU/k39Ogbup40ySbOcvD7E9RbYB2wCug/0lCwOcNyOrPT+jM70H+gfPPqbcmeA2o/Z5bz7dAWQlUxG/86J/7ed+A+R3gYA7Uxa/89ese7MWfN0rztnCvhP/uS/7sAUCI0RgCKDLA5i/v8MZt/8w3P4oAgF38FTAEwPtmsf+xeoAX7VugTVdsfu7iKY9nsGFVYAN7s/VUV8WDD8jqAz4D16J4+fxW8t5q6uZ9mTdfNn9ZCDY/V3nYNX2TDK9Vyvozkl822TC0/RcISgEpx+AzSA7o+wzIzwPQ//z6mgH9r++moKBsAqgClIHeBqD/8ddyQ1w+k+1bFUe5/y31K4Dht34AC95DH9ny7aNYfGs+ytubyL+UeDX0uX38KaK3/PjA4U9D77T9skE+w5/h59A5D+MnL98/Xzby0Xziqsdva/UsFUBhU4EyEfolqGoBqGevB5Qe+hABfqRdnD6F31zqgU+AtvFbsQCr97X+Tpf3DHgvGJ+efPuRmU8WPun8tiOC7KvrZtj0YKgenhX1CUAaf372t0/H+/jlSz2W5aeX2q/i/6Ijbv0OCA0AgmcPDQjbPqtO/PoEAgIDuf/8/ucDmPr6xS/fahBYElAxu9eMf+PpR8n+9GxlalAtnm0riMh/a5xBs+2P5fD0eHi0TxffuuTn9vh9q/lfrTqZPzxtRM2XDeiLPr1uCM8q+96yfNp8dJ9PzXE9gsb+t2cH9YwTiII/32W/nymD+OXvf+HGe/f0T5wAKxPEz6R/Czf+Xp38txVr/QHUOEs/A5eacHwW+9da/wDpX/1F2MBgF9/HHFTdp8s/MPjhWvPmzz9eQxneTi2/v3zk//viPUXe3AQ59msfNuMAAVYDg+D5jYVg7CMjP1LxXyTT+0xQjHY4AabGERZiEQHDaELE+yDxMSIgd2gc4Diy96kk2kd7HMYojIgiOEF9BCVIgozDAMWRZB/sgb43Fn97brT505s9vEtICvHDBANTYApNdjsfWMHhmMQJggK1P0SDKPoxtQCV7j3Et5Ce+LVgF4276Qng7y/vkf7+EhAYkBSx/ki/fVhoiwTQjrzp7XnrwpC+QHPm23HlZceerrKRHM944T8YI/RnaelDkReDYzk4y2JKBY8GTktp8TXbZ/U4a3K5tyNEKXS9jHEpco8ncr4wt2KP2khk2y6K2GtS8pC2ojXEuDWzS+r0fmseQwmx6orc7SthXSSInQZWrFrrJpuO3/Gr2XH3rWxaNtlKDE/gflw7pKZaLeaohaBBGUIdC9y5toOdhZltOSfifNpbJr/lH5ZhPOyskRf+gUYS0VAPTcCGY5sp/u4+n1tLb+0DqR5VHD8dMNu6R1jPCLdDhCtH1jcelt57mrlNtFZt9+7AQkJkjlrftg+JpMjkZmnGtUJkrR3UOKGJE4X21C5ONHw7ltYqO73hnQrHF5zMQO85a49HyLKtAqsyu+6g29aweFdwl/2YVpOiV66BcLUFn8E+ILbSQeZLW0atfTbqAXTy/IfLa05LiFi481X/TJlnVj5lJn9YD+jJ31vULdMd2RmR3VadBzbmaLswEkKvPCqqrXUgt41rwbR1JwQry7cwXLRDSPQDzPsD7xJDPlLZo1kTIiDaKyVdZhS730xtdZXDQri+V/LJYTyQg2hOi7kcakXbMeg9aJBj2Z6Pq38/a0JsloMlXZb0kq7kmTETKofmBXmUkBWifMI6MJTUImVYegQf+APdR1LrSm0uHemVwzTs4JDKJQYsc7EQYgJmX9+dkq3yElmPkVAerPs1f6yWX4VGKVjDo2ltd9oKJkVuj11wupXzwnhqG8qLUVv1ijwYZn+DjAqOKwmGIohS55y9apwv2CwVXq4WScLMYop4Bd3wltyeYXgxcZat0iKsGXUOl0c83caDvqxBgQ71jW3ok2zJvGqN4WyKy4CYEqgh206SQlq2T9WFYXxm2aaR7MBVhlUmcwqKdml1Q5m7Vpjh6qBBlPFguwcjE9CpOyrN+Ra2Ez02nE1ZB5Txgx2Xcyc7DmqVZ6STPg4+PXEMdxH6w7Sc3Fqana5AKd5QU2v0WNQ5e2tr0+yByA4U2KmEiLoxvGcI+0IYW54sZZG760qmxWKxk1myeEwMfrhZ7Q3N58t95Fwk86U0t9N4ZA6FDd88hCvk5ZpCd2FyhMA7XN1C0fFycT326EVxkbkdagtHBGkfsxR1TsBmxRUBOBf2shJR6EJbIqDEdKtO0w0gu3eXjIymRRkmrV33GQITj1Licqo/xf568cYJXmIsr8KxNMfUS+7yYItlez3elJl3+xwNVPyw85umlXXXE4uzgvUVylybww1LL1cJG9iCbLjrcYjpxM50+qAY5NGljg/j6KxFSaio21OIlSb7dfDOng4Kex3q8MrL1HnxpYk1S/u8WIXn1myWhcmZLDUJGYpjjuwFYtAp5uHS1YMNtHRRzyR7VRhM1vYx5gcF9iS6M0kqxeXW+c4dM6tioqY1A6u9eHgWzSoOqwdx7E3fybasv+qUNbr5yO4v3FnXPZd3HnM2QWp9KJj7omdyer1iJC2GTMXzxN4le0y+tVxgOsGh1FObKO9dtQpLerh5oFj6elZI5EM/ZrvTMvZ2nJmpWMlqSFbrwdQMYdKzITrohRdcH1d4JYYKZcX4SvZ82JhqL1lzgik31BnPe7kfbZhek7YdXVU9yQZ7Rw96b/vnnCyZyQtSTuLteVs7GfkYBDPcSazCCtsDnk313dQuXZVkMrng7UM51ONtu8qmKy2UkK5KuWLpTIenB5fQ9F3v5uGiz/rVVXvbghi2DQ/j3WDKYTDuR1/ZDaV1EWrlnkcLV1E0dpXUqBi5vkYeR+Uc4/eU583U6JYTZ/B1kCBG5s0T04yHG8UdLt1sRbNiaI/8NkTt8ZoOMlbm0Sm5+qa6kraAWWiKQcea0lBbr9W22wvXFUW5rRZdSn73ICiCD01rRXTH6okmgTBUC/bBg8CTBIJ2/i5AgxndSWmpk5xItFQQ23VOhM6lcWSMtxRIbpk6QdCZG1Zt3KsFgw5bzZvJURfzvX4mG8aKjlpfJsRctCFxgK+NPVdVvT8rkEukyQlDhrOtE6bfKaAVEAaMYiQqv+w5gGQjzXnBmYXlCDON7nVpdQyTthLU8sLs0O0UjTo4KT0vHn69qHkVw33SLWl0PLjqjg8ebFOT1yUmWVo+LXNE63l+wnKhRnLvATe17Jawq6b2PTPO4jzvLYXMc3PnCQM5Q7yi38N6rPUdBGv6fUdP+xlCQVQlgZFRrdEtJ4ykaeE7UyhtKdl77WM6Vq6kS5FV55PQg9NgiBGFFMcIDsDYl8W4Rg6tXVWj3zEPxxKLfns2TKG+hbBD7OF6B/EN285KfaoafatkJ19gNN8hUHQ4W4l1MnqEtkaFt7PLxA04lPgBRYajtnRnJDjL05krsv1x7UF9K7bLY8F2D4Xmt+dAvd7Ze98TMHdi1lhZ9X5ZkFqZatyDzl6/SzRs58ItReWEG/RSal+H4yklr1KNghO5s0OPrtQgQYxDkGdOWthSvVBztNqgnr6fgKMy3eiHhC+t/SM7eUK9Yg1leweFbRJfXfCyZJJjYm1BTc5zD0WOGj1VQpyOUlilh0FhCsmKr3rITndDeRwzyWsj0X/E2girfY/MJbZ2VXttd2CzwGYaB63II+9Mjlk6ZW+fAt/NHshMPRCkGBt1JfC7Y7TtiSuG4noIMQoaq+QYjzaC4zxyK4icm5U2rkXnqg9udAybeI9pDC1IlaY0Bm1NhHBLpz2ohWyuxLChAV4KxM3Wx0WJG245HdjxfO747jbAFlP3d6NTS5Tf+UhFeXdJv55rp5knXVwEZpZ4UTe20IApeLCFJfaiN7QD3yDyvB1okE/n+eT3I57KWjNwaOtceJK/zQQLufvcgSVdGTuOm+KtdN3yuQbKpsSOStF7PmrHoOjrwnHLicbW7G/6zdtxcQXL46mY8uv9vtdAKaf2KtrlFK1y2+sUnpaYMuRT1CVCci/QI+Sj7rZlvAPah3ZdGasUdIeyYqTt/tJzZJHPFg53ntCsGn8a+B19ddPsNhmIrOYiRwuZPIlUw96jqA+p697ZW4tMHCiXJqVljz08yzRucHlt6Z15b86OKpa3yFqZfaWDQqfIUVpkxzpXhgMwh/DrI6vOWSapuS/y1AmsdDSlgTLr5w6OTxkh5CcoU3We8rOr5af2nN7hHBxoWJpitE5yHFsZzXhgxnln9WbbRNl1KOAqwjg2cizGte58I8NIrKAxg40npjqc02w6+cPpQZJX887TiXWX7YBNFybr+Z3T3S76KQA5AjFarJrpLWMlUrz1a2gfItiPcOo6Xi6CNnG1dDso01DVbXRrI8LuZ0fY08Eq1rzHtFv9pEeGgoczEj+C7NImhmWIw76qjMsxHk5ZiBiUjT8cn62EwymfeZVni7RXJjYmFsJzJEKBZ7k74zm9I7TFCw88wTi5wGXLTDqFye5K+9FLAqlUXuBS9DUSrI668ZQclM0dJVOg43Ez8JI7Wbq2kFFFskk56ZYBjuh3BzvuHkeoFvLmri7u+SyWPR6UcE4AFWRGLry8DbNuOd+yqVuV9AxKIx71sDasYifFxwD0VtvCUB2boGlS9Uu5wOtZ2OW1s7+c4/X4uPTbA+fL7RzZRD3HtAy5ADRUZLM23SkYNuyYEpcb4XDFMISlzODQ0jclq9bWObWRejAY5yYeMYbuVobGMNoHScJgppkvh7J5tN6R8tMgYqR7dz3PTtFNcEaHi94eGTLccekBo0l7d6cAf/Aq931VPE+17i8aUd/qeKefDXEVbuO2LKoyEFTZWFUX15hbx2rd4US1dZzalx4S9/U5uFV3lr4tgbdGl+6sV5fycomb0j0P93YL6Zw90kntXA8sHGT03a+CAzWd2kumC9Y4o12FsFu4MRPPDrTrYfVqf7CnO4cKJcrdD8XB7MfLKqJ6LDa+ORhz1jviWDN7hnCb2q3isC0ceRQt+XFqiQsRzujsnujGeRht3qg+RMu3Q0XKrMdnR0U9K9pJdQNInUmexBYrCUu9m2Qykhae1mutNXBR8z3EPQqiUEY2al+dMFXqgbRQ+Ias5gXSTjc3FOmG2m+R+ChOnGIb0hZ1awPXemiAYRfDSQrvB7cg+GWaxkm+quoh1qPirm8ntDycWthzl+bim5DOp3ezRNjWAK1RN8dr1HfarGWVmhA5jF55YwjhJIGb1XPYm+rV+qRsDwLMm5ZwsWkyOUo5ktAdBp0vHHwibUmY1jskNS7cibckXPMxB41CQ1x2lhKehZs2RTgeXpOsEc/XfF7bYUdNIo2E8ShTPJLfM4GCEhi1C3pOwiYoDExthNaevJmW88aO7sbe9U4ic7vEGBujFNVYmI+4HcUvUnkQzRPTTPJ5W/i+YByyJd2mfbqIDnW58TKxojMcFAinaZy8izD9uEaW7nQJd2s0Z2ZROzvPBBSUikA1C8oo+VCgrTzft0oI82i8O6u3dDs9YvGoe8uZOqCu7aYexPMcYNpszoM2Vpc7QWg7vQ26hwOrWY5W0d4mliuWJbKHICscsO4Ztvf6NDoNZCPOvYTIqb4GVz11BRo/IqnQ9GmsafNWEKPBo0JU1I8Sg6x0xMkmPMQuOXqyIkCq18CqZEcD5EZzrZF3h6Vy8lxFiv0wwwG3qdMJWWx7xmjswkHhRMd735gfgXCFqdOYH5eeHBsGNJL7xBgUkjfxQbms6yidkjSF78aahld4uPkpiXm+fr9NU9EdhNwzes7xVFFGkOudOA1ZH0UV5wyeiPB3o/Jg1OoPZnSzO0gkJ1GMS6HzragxxWNVOTDKM7myiFE/3seEvDimuPWYlUqvyp60bjsI72youJVpwXaNju/zxzVft6ccnKYWBqYqYZfu6MFbxGW+cg12vmY32888mIsFPK5J/hie4fWOx/1J8MYK7KY5OA2F5oVtzHXpA2mUaAStHb6Jdz1ONTF+U063tJTB0XVKHtt4CnoYhjj5fIEKrp+UCALtSLZOa7xF1Rq7MbaD7E4ifXa7ozjqC9SgdGSYgKnwlk+VW67cM+gAxq8mfMtJduXdCBfWcG/QNtc/qnMc9h1+3Bna0cQEdVfCJJ1gR7F5jOqshPW1RbE5zvMEo+rLAZXuBIuQk6ZOWZfa5f7a9ZU17683N9iXYss2lGvYdVlXJXobBeRg3kZFyau6xgC/9uEU79dQwte0U48BYpe3BaLpvE9mZss97sz1IaZUzILGEfTOGDELrEkOrAgMms4A8avQtSssE0cEhwaVC4rTsqLD45JEKDQZFdm6D10nUUNwpVGFISpIW7lXkgN6BluDErJByUsiOCWUaIdktRPcMHlMDSYJj/F9Ny63xj4ZnTPtbNJvK5KJoXsBB6Y989OR2JqIlkOBjrN+d0uIheSE7rRHtFNJLsilaoI1aNhLQ1jBVj5udzJKSY9ElhE2HFYqI4vyOq1i6JULxUukDCl27VpLXQYYBY4ZMleZCX5Jeidju2GYsO2JCUEu22wlbmnVNVQKCfX83D4aGbsqBInx25RQFng/573a8mp9HZUYW5Ly3kRy1GkqJV7FurEUb+5JxQpWbYvYqBi6N/zcygi+7LNMb28YE4ihmMRYPXk5WeNkfxKjRVeLJmK2sGYRtQMv9MG7jPXZidCdi+tQG9M2P+2w7Ei63D0s0w4dYDQxpvPoeas7dDvZhrqk3YIqW+Ad3WvtsoLkZ0Yk66xIqpdR2GehdkpX0vEGnHTbEOyY2NXHTwQmaHfLIGx5flxFwmU5loylUBRo0GH5y7Xeehe/ucfX7DQbE6ivBbcn8RHNhrE0TQttKmqe8bwbTClCecUTxS5ecmOPVqiixJ7kZId+wES4IU+aJkBVaJUhOTskTJEKpusmuV1JwwtmKpalwkZyzonxgpOdw3CRBq8SHkw/uQvkb1lym69S0lAVh8XjUbXy3YGbJ2JXwWPrkLXEk07aEMKk6HgYZFZYIsmz76Sm+90l4AyP+XKsPVtTldQ87siGnlVJD2utFznu4dHIXrZn5HGmz9SuIvaLyAd9UmpmJ04G5dmusR0d1oLOJnemSmO3pkKeWd64wIFRavug2CawdBVDP5UeF5nthz3DnjkGcOMiJRK7gx1EKfEdTR8JJUi3AXlth20o56upOEyLavuEGFMEpLEyVqLLbnPR4GOwiBx65jDVZvYeFkX2jqbO7mxP0ZQs4+MOx1YNPbTCSzN/zVUDKRpIoEooVHZXZEuGKiqd9WnLMKg4n67nTmp2xFAiRLmzdsR2h19RwcWn5YKNJHTUuRiScBwZeWIda0sAW6WKd6M9LqG7n2Sn6yae3AbsPPGLTplb6hjuheKKtpIziFoMqWl3CF2JqzH0ahHc5IwLYt37vUlzVufO/gBXOzqXsHszpvJJ6EbYO8XEoxHWJTxpkaG1EbPDDPhiWaIJQycGzgp5ndD8NvH5TB7v6IRzh8d+ivodoSJ+oqHdfuHM9rEOUR9HeEFooxt7MwFKH3ZJzjRORuuCnZRwy+hdzcH35o7vd0SnI4jIbt2F3p9dEVIaZriIIk940Bab72rB+S1MuWxtKND+hhHQSTyomklbObTATYDFGg1Z9Yzo7GVL0/TfXj69PK+e3q/8/p370eeFyv+1e523K5iPG/3Xe7fYj7682vryb3nz908vXZgDX94urPpyTD8uef50XfXrh7ZfP7T9+sfrqrc7tm+vvzZYho+b0MFPnz8XfHm9bQZSHz9ded6+PZ++vf7E4+3rjx+7PC8M/7PrTz/fb4yBe+hn+DPy8o//CQu8q++zKgAA -->
