---
name: "rar-cat-agent-skills-agentic-company-verification"
description: "Points to \"agentic-company-verification\" in \"CAT Agent Skills\" and doesn't do it itself: Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agentic_company_verification", "rar_sha256": "2303effa7817e6535beb248a1a36670f22fc4382f5508b4c6777816d14395ab4", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.2", "author": "Suneetha Akula", "tags": ["companies_house", "uk", "company_verification", "kyc", "due_diligence", "sic_code", "dataverse", "dynamics_365"]}
---

agentic-company-verification — Points to "agentic-company-verification" in "CAT Agent Skills" and doesn't do it itself: Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agentic-company-verification/
  Upstream author: Suneetha Akula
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agentic_company_verification_agent.py` and embedded as the fenced Python below (sha256 2303effa7817e653…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agentic_company_verification_agent.py` first:

```bash
python3 agentic_company_verification_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agentic_company_verification_agent.py   # or on stdin
python3 agentic_company_verification_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agentic_company_verification_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agentic_company_verification_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agentic_company_verification/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
agentic-company-verification — Points to "agentic-company-verification" in "CAT Agent Skills" and doesn't do it itself: Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agentic-company-verification/
  Upstream author: Suneetha Akula
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agentic_company_verification',
    "version": '3.1.2',
    "display_name": 'agentic-company-verification',
    "description": 'Points to "agentic-company-verification" in "CAT Agent Skills" and doesn\'t do it itself: Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table.',
    "author": 'Suneetha Akula',
    "tags": ['companies_house', 'uk', 'company_verification', 'kyc', 'due_diligence', 'sic_code', 'dataverse', 'dynamics_365'],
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
        "upstream_slug": 'agentic-company-verification',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agentic-company-verification/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2e3c26b48dd49ea2',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:verify'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgenticCompanyVerification(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgenticCompanyVerification'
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
    print(AgenticCompanyVerification().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+V6WY/jxrLmX9HUi9uX7aa4Uz04wFDcKYoUV1FyGw3u+yJuImX4v0+qqrrbPtfn3DuDeRtVASIzI2P9IjISqd9f/GnM2v7l84s1NXE8Zv6GKafKf/n4EsVD2OfdmLcNmD61eTMOm7HdfHnx07gZ8/CXsK07v1l/meM+T/LQf5J+ednkDaBhGXvDPOk2VplX1QDG/SbaRG08ND+N4HuTj+B/iKvk88Z9Mlg3zmHzxjKPh82c+5sxizfs9xGpnYZ4w5zkzYdh9Mdp+LhppjqI+49AZNj2Xdu/qrCJ/DH+uLFkFrADVnzctAlQL+7B08lih59fNRn8OX4KqJ82PQVx/giGeiDCD8N2ApqPflDFn4Ar4sWvuyoeXj7/+tvHlxw8v3z+/SWs/AEMvTBv7nhTdHX/5AywtPKbFNB0K3Dz872L+6TtazAUxcnm/e3D0w0fN//xH+Xd79Ph589fms3758vL88+cmlcdx9YfxjjahH7nB3mVj+unDVPd/XXY9PE49c2w8TfD2OdN+ult5Q9Obbf5x3Puw5uQT2k8fvjy0gIV3gP386btgbx+ej5/enLpPvz8qWrvcf/h5x98hiko4nB8MgNaf/r6/v7OFhD+IM2TzVfrxLPvsvo4zLsYMP+Tfc/Pm+rv7N5d8vWN+EPbfdz8PeenPf8A+r7hNAB8/54t8AFY+fKpAAj+8C6jb+e48Zsw/vDzv2IbZnFYVvkw/h/wHfK06dph/PDzBtr8+jaWxX4EHPjupZ8/vkb0NzD/Nv1dzL/WpAMY+r9V4t1ewOGbBt/d+a/Evcb/n6RVeQMS8HvE/5sS/o4H9I/Nr//SA/9uwcdN8uWFi6sc5OgzLz9vfn/F1q8/RT8Gf/rtD8D6v2RjtVMfvnL4WoPaksTD+PXrrz8Nr8M//fbrT1MH4B/79depr/6O5995/1XOX5z6TvXhr2uBfKcpm/bebL4n3+b3tvsf/R+fNq5f5dGP8eHz5s8p/PxAm6cR34S+ueBPaQwK7W9/8uPPL3+AgtUAa6bwdRoUnn9XvjdfJnSL4Jv/f8v9M4CMKJq8yNg8t+E127x82thgRdg249PCty0T1N4NKFSAVz78qR5vwNuT/TcEfWmqPOj9fv2fb5RJXsXfaN6iMvWgoJuM+crfByDqX/nm46eNPALOff/0hv+l+QbVj6DGPzV/2l61YQmWA5u+CXzOftM084fs+f6j3gFMAtdFT5d8acDEFFR5uEniOAr8sARaARbRNxA0bRMDZ27uWR5mf7FqA7j365P/BigB4roBcH51nf3dyD/F/rm0aINXg7rvyHqOAmYVYAHi9xYksJENLVjfDwAugF0MDF3B3AA2oU8brQU+bNJN0rf1D13y5+YHTIymELgii3uQ2W/ujbvhiTs/ioAD+/hLAxAK8uRV4vAjekPmd2+Gtn25+dDHcx7fQaWuQeV+k/VkV8ejD6Dmb+4ggE0UL5/ecv2tmGzew7z5vPnnXNh8qPOwb4c2GV8z0/mrEz9vsnHshs8w/J3sU5qP2RR8ylsYpNkvrwn4y/DKDH7/+ndJCf9FyhtcP2/+2uD9heQdTZ83yCfk0/Y5pYIEesLl/fN5MzVvEoCHP/zp+R0pr/6II5Chz4A9w/EE1pDF0WtBNOM3xz9bF6BOWwM1Q7+q1k2wbt66zAH+RvLVT9M+Tp/EX1+tHD51K8Bg/MYbhOJL8z3273AOM9BmPVN/aP+UZk9IPbH5VtdBKjVNO24GMNWMQHb03DXS1wavepo7xC+fm6mqPr40fh3/V41d5/eAagSee/aCAH6gAo95/PoGLAITuf98/msbrb8++NVbRQF1rYn8/jV/31C38VP/Wa4/PnfkBuT+s/sCJvlv/R/oGf2pGp8qj2v31PGt2XtW+e9bwH+Wes788Skjaj9vwPb+cfPcrj9uvu+8HzffmqjXbheUWdDpPhuBp52AFHx9p/1+Mgjil9/+Ro33JuBfKAFCE8TPFH4z9weC/LeQdf4IKpZjqkClNpzqZxaBNB1WkMz135gNBPbxbcpBDX2q/MMHP1Rr3/T549WU8a35/v3lWza/B+9J8qYmSOJfBrAhjDBIBSAQvL/BEMz9r/+Uje9p+PU9Db/OfwXJczGoLihBgtUotsXiJPEpGqFiksCIIA5QnPYRHyNJapugaBLiGI0mBLGlAzwkKQqQkhGCYzvCD3DA7w3JT2l1/lRot0UTQOOHCR5tky2NASY+HuLENqYIkqRBMQ+xIIp+LC1Bqr5b+WbV04VdHw9xPz99+PvLu7G/vwQkDiglfJCZtw8LQ24AY2phNirUbOklTeg0duI9CXuVOgk1T0+UT9A3ERmqPkYOq/WI+X1+GHiGabJavuTVAXNOIb8jbUKfYsbImfZgIRTZ68LVvZnGgWs6CqITzzvustMiwDBdJ3TezjaNaVkJZSIa3yzPisReURw2Wd2gtWi3q6PcXuxLP+thPG9tJQ8UHhHKWXJpAomIpYSFptvbMK6fMqE5UJJqrdtDZ2zjCrqKi2cKqLCW02URLnnEXovJDwjTw+lLXo413/XXvr8adzdz630jJtkkq+r1eBQe13w8HnZsaPLHDpWLywpN1xWyKXWlOg8/DWDHFscan2d1B+nGKGTBmV5rZyHpR4tGcCwJ0oOM+s49Um7PT7acr+t2e3RBhbYCKHduUd7p7uQ9To9lkKdjU2Bhic48NUzVKlo25Q55plusfu3K7gT7idEfPTg/OFufzkjx0sLE7PNIMe81Xu4Ljb+PhIjdplrnBH/xKTfBdwz+QPdMM1ySW9QIZOg5JxvbnRQVzTgoGYRYmwiBz9ciEVQOxquguypuelaUhqXwq1CMS9nOcHMJVKtDu63Jz7EqwoQY4VWxNrARD0dBw9zS7P3QFcXLiSIkwRSzYp9lBXq2coiwIHl1lAqOyYDl7SNkx55EW44ZbSX+wHiW6ztalysy8+BwnXfPiNXLI2LOrF4zYw6vnF4wXd8V4Sq6U7ryyH4nU6dLrvDOmXK3ZIfGRbLjEsVjbHqLZ2VR3B+yQyB7eNcawWmUOWct0AdrUzBcUqyspDiL4HiO4NveSiF9SuBV1WncXPdI6Z64C4ofMjyEu32jyW0YljrbMuLROXJ7Jw/lpVh8xCLrtplJvY6g0wXOrrrHcLuJp+tsd/MheohDZu63ksaKmRpXRuJ7NelZexEx+3YMdQQpfEMoKzSaZZY4i4o/t/uRDSxVB2C6HM9zfjdUhkCkvA8svONEoTgc6ExXzmoqnVJa6lxkF82n+bY76tQIqRGy0BNczGUjz+tDU9crU7YI3kSMa21TYieDzLh2kqFh2ww/m3lfRffjNrWIHmy9aH3msnrPiFFlMTvexNd73B6Ybb51/Pyhl5Nm+TbLS9YBKfcxw2HMbNWjr0WHK5meXGe7kyJroJGtokPC4wa71+Yol11Rs9s6vC/32V1ryzLP1uCqYoTce2cvyGHUuKq6Cufuyt+QgFxEo5fCUkTPGsw2a2D4duJnHgIz+CnJinmyXEFyBt1ezUPkCbmXaI80t3GsGnnWvhqiKOjITjNmAeHGsULQQ0XTSMyHd8nVFMLj/fvd7bpUTh8HhBXSEhPv7KFDjP3+FljBA1p219FfQ3k+7i7bi++dg5uOXthaHDDBKANfH0wpNdtSXM4akvWOEjLDmNrTLjiapwjfx4Vtqh2mG70OSnywm88oqUUnvwUui2Tk7tNYZoVaHi2M3doVeq4rAVFDr7O7XibuaWJwsp1uYUag+kWaKpaBFOh64I6NdLtEmk3YocpcBcUFHfuRSA1V6QWHltL7VKk6upy5tjxDqVS3ej5Eq7Jdy/KuCn12Y++NPyK2o0WFpzuaFPbd2eZOw8lvEmrLu+bq493iYPHKpge57QQcXtlzmQ2Lvj9fCwEpTreiJ6RrJt24xVcPXeiy8z7AGKRbLqzCpKS1LjhIzWvD6keJx0K4NCdpovXjYRsxMGUgOlOQ3Oruzgh04oVDE6oWyGm4xpPyQuhYRyTrZMCT5GXRwdXc9V6uko+7VDTCqo/roBYKFHcptz63RvlZo4wZRiCe1gPPMUHdksdLzVGa5ciezQ0kkcIL4aKw6Eja6ptn74FCGB0/ZowuD/EUUtuCs7eG6/c7l29vojEFB6FjGI1TIFWHwejpahzW0eWuqoVkXhoyB2F7jALmMmUEbec8tXcn8ZrdudSEydzO57tNOwl8cJlw3LNjCctebFhUb6gt6x90aKVMr5Endc/uRkboH+6tNskGZi94bPC+aUeGah6dPHqcrWtng6esqfYAJGjoK2x8jXaP7oiIOkfuEfS2JmQsUjuZ1Px7jUvcHRfcU+MV8zls9ZT3IVeUsb1po+cl284qWdtNmMxc45/YsB4Z6mzoinhagxQ53Jj2oo10QjepqJIZIYJWzd7CpqPTVxnhZ+Sc2OuOnhPYGUIYIpLKX+8UyR+cWDkzvKiu/X1Jzgb3iEjEqLeGt8iwLleWb6zc4tCVzxwyJjgL7pWZrC3qsnUqhTV7EQQuuWScSvKRRTjHqL1eLmfqeOST/UjeVN1ke1UVOiqOFncealXhXWUKzKrRzTxPx6NIBjl/25cpXjdWR/mTvWVUWQx2w6Lexpk9RW5wqKuOR3mlmWSMA0DIfVAmlNxeC6NUq56CD824RNwZacmUQPm7yHPHgg8fdSIho8Fb8lgyNYnhaQ66jPTheL5xOMC42rGd2wpIwjRcESE3zg6Y8gpQw1Ann6IEPwfIWu6mEDl2xazEniuJG1N4cUE6CdgQLFYwU6jR8AG9xj06XM+KoQrEqBr3pXhQQ3MZaOrOGVCEoqVF6IJIEjtpRfTsAheifmAipsJbVSPNIKbOfFrwJ00lNFcs1KtsreKIhPXa8UbAo97OZO/TYwftJqMPaZGD2JocBQ5WjjvG0OgwOxGEubWxcln21yNq10N2PkXGw+PdhqeYrXwO3cLAxK5i9YniT0e+5q8PBV/mSX00ey5LOadmC8sR+2yMcMeXaz4S4sCyxP2UZWZBEbnVoiqvsMtBlZyKPA3LsgONBnqsEQU9gp23LV3EaGked7jjNnAZgwDFVtgd7AOOZiYzpXpcB4zEGr7XYqE9Kh3Y09m9kc+47y1M3d13yq3yW3lsu5a/y5dUV+tetcqsLZwUuwTETN01JjxEi18+YMYx/DU9TN2tdrvWY5kLXx8UTHbubH1f9HUXhT7Nb1deqxmryh2Dl0Nd1mqrV8SrBZBO7k2eqUzVVngj1wniTEyKrvhhdKMvN5Z0T4dGt0Q/dlE/EHvMIq0Jr2vtEgzq4VLcCzk6OufpGvnrZVZZyJOrWb+qXSMz7Lqi3Vjy7KV/sAcvHyPLYrfY7vjY8fvYPLR1ufcenCLodT9Dwo5SLv6EY815YA79qu19HzOyC6dQIJSrN9N7pra0/KLZp4ouQ7zwTcher6LG3l11t6Vqd1DJcybI1pZEUHrGSrpNhkFLzXOOQEu7rPfwVN5b4AhqZDAQvnCgxDDUqEmcawpZ5QhfOve24HM5SuISyBnX1t7C+VpS3QeLts8ZP4L4Hm9tl1OHIlDi65UdtZOYGS4qgco0o2w0CHhoiEHbSrDKRDt8NPvUY/jaE2n9ccg6XL9V49AeVAPm9b1yW2wVnBX4uhpkhQfNUmtwa7p3WjNZTow1PNJjLJLtrG3tI2Iix5zijM5cz3wnS24EAQf1hb1oA64mjIg6OLKUWJGM5X1Lh9Y9r+oSvpl6RF2lubWPZ/KBuze/CrtBwY4PQmzjU2geiFrKOORikAXbp2xQBZaDyKk49wkzCwV3tMtWZSzskZXEltxlu0e0nwLlOCDsPehUT72JfOZ3ilMZGtrqkkAKvS3hhTLj1VLF3ihdMBF1G0Q93290RMJTyemi4u4c3U2UO8au1XQs1GHcUeyxSQCWSGOZ9YGVzyjBOM4WJWSPOJX0+eaut4o/UHnaHXlMx7wz/0Csox/q4uQcXYxIGid0VK+NUch/cOw2IFYIOxyzOc+t2hVk13TdIbzimu5XUnQ5h/kuEuEuIGwSHEwSqYoGncvOEOiDlgN3u9cTOJEFo13MEXWyZrRIGsyKAtvzmnvo76hGPzZMeg/cXrMlNPHzHomKmtKuaVike9V09j5CTwh9iiBUKYgAf0iuj2CEzGSjhceJe3z4op7rCmxeZ4gXuRnqneFQaq0n7P05FZnExRVS0HqvkAgkKUuNvDYLaOSJOT2fphCduMjS0sG3OXiU1UKgNYYIbrHIjhlW4bg0c/CDwKtbFfGP1X/0jM+w+4joZ+ZMgpYOOTILK2cR2UqB27Q0e9qDzMYOkp2drv1Nawp7zV0n4jpxuaMzGWg0wdtSreIsq0qEhqeinJQPVN4GBSomOtNc7+FkNk4bxcHEFa13vueYm8kMBdJIO9Ptgu+1vC+p7ni/QWo4CHA8qVCaQvC6Z1qTWFRawrzKMxLHSOEHzZgNUzy2WyEGDTlEtp0nqCkdQ0KVPE7TTAWDs8woA5HETc16BFLPbSK5N50oodWZkR0c62f+ojzSOD5e9rUsN/OdlqMUU8+RuKOPlrBnB0YKVAdtQYNO0vfAPInQRUt8bBKx/kQ1KVQlzdSSd6IJXFoYQ5okWZfcVn0rF8oa47GUbcMR8i9jPvh70zSccOs2lxNi7ikI2S7CFqHHoNxn4RThmUk7YuPrwdlFCicZ9VOg8dedd5PdXKkO9ygud9O1PyzeVguEi0/pShSsJ2vvALS0ZYvjNaX3HsQRM6SMB9se1ZiQCztOB1Zt9pbwaMYBvkFn3po8wV2biki3AT510ghJ5we8D2xwOsLu82OrKrmK4bfetTj+ZB0ugc/gbNXwicSVYbD3QStj3ZDG0PCgUgw6a5jZjvtGyRhM24LD+WUy7eaBMk5+gQJrveTMMWrsTJWEWb/40nCx/R5XHu1tnyBQm6zLZfJU+niP9nTbKEkZSVfY8VEN5L7+4LIssiOUE1iK8Q5G7C8wv2X643gQsryz050u74YTTmrmmNkmHa1ejRfUGrW4X+qduJ+1s6MFAc2E4FzeGM4l6hVaTO7yyQzOMUMh5hLAi6yN0oleqjtBCy4tXmHxSDS9evIv8Bh1GXkXpy3m6q0kNsMQXD2sG5tZUuNxFc/N4MAHIo5vQlwgjyt+7++dHso8KHF7k/QoIWe4wwLvJfx0aIVCjjmCkCtes5ugLlz5etK2x8TLwEmuIPRmPJ9OBtUWgB8PKZPhSV6MdvvdY4IHYT9Xs7zwImRZg457JnoMMHeCrk4ZVFlaZUNW0TkfVIKcBjvQ1J9VDj9ORsxeQpFCYnIpWvdQcIVDHbRp68GMNhsR6MD7VJlMhGy6pNpvc4vHPHGZ5eHoDwG0w52ajh1i4nc1yVUDmwpmIMWBSdFTbMzybe+W5/4yGTvTHzyin4635cbLkp7Ut0c/XR6rhNNenB652k4EgOyb0XnoPOPZQZ/6O19mDw5mJa6fYN7h2wkPfRE6jiSFY2FNat2WvluTXvH6fJm0FEcT9zZEx7HCmkkdJBvCLDQU9CKS6O6BqifIhctySWh5fXR4Cs4kJyaaE4NAJSunaokIa43OI8mVCRZeemMLepfFsJyuAWUixgo1p6HjfNmaKjLJqzpmu+OUUaccdo6PcT6w8aNMunh7uWF9JD3UuRICBprt+1oJ9N5c6h4cx8p9fYLWi6jcYdLoRoJEvYgtHhlwdrqDu9tZcUO/dnytqA7ZMoYTaOB3Jm9h4nBW4b4Rfbauh3jgpTVrWR1WwmHerj5qPZzeGnZlkwsSHZNO6+u4Mqt47SHTLZjYiHK8+Fx1OerS7MGJKqnpsVrxUOORkFOV7XC8zWewsdHojQr5QmlOrDjYoMjLqULcNZ/j1XqFjbEgd3Dl3U8BtjXynbsdB25H7FftvMi6sKDh2iHKIxJuWVCKTQ/jkdS5g9hNiTjHkLraNhKZdF84sHquvVq80NCAanKwzw620y0ZXvpGewYtMX3aCakIaVwUEYhzDpNsv577uCVETAW1JFiuYdntGmiPXC/tyTAOxxUn972FVdPj5An8Tr3pzGXXonvjnOE5vy9RXbyweonEinTd64/pJN4ZBTNb+rTYQaGMj6x2SJazzzAdS0VFFXWkDzXm71KJPEachUl6u8txmkOsqIZEJ9pNJ9alpQC+SPScjmMzyjBu79StKHtlsLj0UIXwjSCtAJS5nGTOD5VUHuuhpum9fYLvN23ur3Z0nW/e49rsWjmmHnhHb5NTHNmKhicLQiDThXyAYw6ovrCuFPMVwmNPLbAzVcx8D/nMfT4tj7sJ0cjM1elFuornvjnSib5thUPSVSMehC6ZCsgchq7Sx0TKALmExpO2x0Q8LRiYcRYOJhZr5Xx1nEeEz4I0dd4Kpf1F8S/6gevAuVeGjFW8IlTmYsU+jEo3mQlbu+9iKhpLYZ5pzzth9OnoYToC+o5ZO4UoaDea+IqTSYnjThzcd7jLLWQ/htB+meuCn/qpQ7akZ9JIs6dR80j32Im+3Dk/PekAK/BOYViyNK3gepmk3crutGIhCOQsh+6QWQ9Y8okkw2kJth/m+e4VLcMw//jHy8eX543L+1XXv7vHeLv++NStz1uE/2eXGW/3Dt/upV/vm2I/+vwq6/N/T53fPr70YQ6UebupGaopfb/a+Od7ml/+3XXpc+nr/dLX13vzZfx2DTj66fMnXy/ff6XwNXv+JgHQT+XzSuzv73zKNXzekU3x1yiv8vR5jfqU8GpN9HyMvv3y4Pm8ggDk4fAVI4mnPe83scAM7BPyCX35438DprEgoKInAAA= -->
