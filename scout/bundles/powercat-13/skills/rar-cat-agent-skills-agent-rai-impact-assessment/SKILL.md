---
name: "rar-cat-agent-skills-agent-rai-impact-assessment"
description: "Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_rai_impact_assessment", "rar_sha256": "46e8272a450794cf1697e332765b40b1c44c9e03f00e4c6c43a4a8161379170b", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Arindam Choudhury", "tags": ["responsible_ai", "agents", "architecture", "risk_assessment", "governance"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agent_rai_impact_assessment`. The original RAPP
agent is preserved byte-for-byte in `agent_rai_impact_assessment_agent.py` and in the RCI capsule.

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

Agent RAI Impact Assessment — Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#agent-rai-impact-assessment
  Upstream author: Arindam Choudhury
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_rai_impact_assessment_agent.py` and embedded as the fenced Python below (sha256 46e8272a450794cf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_rai_impact_assessment_agent.py` first:

```bash
python3 agent_rai_impact_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_rai_impact_assessment_agent.py   # or on stdin
python3 agent_rai_impact_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_rai_impact_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_rai_impact_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_rai_impact_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent RAI Impact Assessment — Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#agent-rai-impact-assessment
  Upstream author: Arindam Choudhury
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_rai_impact_assessment',
    "version": '3.0.0',
    "display_name": 'Agent RAI Impact Assessment',
    "description": 'Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.',
    "author": 'Arindam Choudhury',
    "tags": ['responsible_ai', 'agents', 'architecture', 'risk_assessment', 'governance'],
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
        "upstream_slug": 'agent-rai-impact-assessment',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#agent-rai-impact-assessment',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '13997762add9168d',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.286, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgentRaiImpactAssessment(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentRaiImpactAssessment'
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
    print(AgentRaiImpactAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/816abPbRpblX+G8/mC7IQsgAWJRR0UMiI0gCJDERhJWhYx93zcCbv/3SZBPkt3lqumOmA/D90LCknnz3O3cm8z325vdd1HZvH16o5u48Ox8xURl70V9M719ePP81m3iqovLAoxgGzvoVvZK9duqLNrYyfwVLa7ivLJd8Lxt/bbN/aJbBWWzsovlnR2C+w8rtxx8ID5c2UHgu53vrSq/rDL/wwrMBMJXLxRxN31YRXaTr1rXL+wmLttlbtE1ZQau7MJbNX4be72drZq4TT8CiP7DzoGk9u3TL3//8AawZG+ffntzMwBnUWpZX7Vj8YmR/gYRTMzsIgQjqgmsXID7ym8A7hw88vxg9X73Y+tnwYfVv/97OtpN2P706XOxev98flt+1L5YdZG/6kq7XfRy7cp24gxo8nFFZ6M9tQBy1zdFCwzXdosRPr5mfpdUVqu/Le9+fC3yMfS7Hz+/lQCCvRjn89tPK2DQz29Nv1x/XKRUP/70MStHv/nxp+9y2t5JgHUXYQD1xy/v9+9iwcDvQ+Ng9UU7c8z7Wo3vxpUPhP9Bv+Xzgv4u7t0kX16DfyyrD6u/lrzo8zeA9xU9DpD712KBDcDMt49JGRc/vq/RgEgp7ML1f/zpn4l1I99Ns7jt/ltyf3kJjnzbA9Z6N8lPH57u+/sKetftm8x/vmwFAuZ/ogkY/nW5b4b6Z7Kfnv0vorO48NtvvvxLcX81Afrb6pd/qtu/mvBhFXx+Y/0sBqlqg9T+tPrtGSK//OB9f/jD338Hov+vYrSyb9ynhC+5XcSB33ZfvvzyQ/t8/MPff/mhr0AU+3b+pW+yv5L5V3Z9rvMnC76P+vHPc8H6RpEW5VisvuXQ6rey+l/N7x9Xpp3F3vfn7afVHzNx+UCrRYmvi75M8IdsbAHWP9jxp7ffAesUQJv+yWQL6fzbv63k2G3KtgR0qbll362Ag7s49xfwehS3K/C7sEbjA7u+iPQ1DsT/4uEFcRmsfv3frt39/OTQn9s0zrIWft58aez4y4t2v3yn3V8/rnQgE9BoGBeAIVX6fP5cPCcs61WAOv1mABzlTJ3/M0jln5eLVVysfv0XUr88332spl+f/Bu/6E5lxIXq2j7zPy5KXSO/eFfBBczvP3y3B7Kz0gVAghjw84eFustsAFS5GOCpzsqLAZl0ZTO9uL0vPi3Cfv31V8duo8/Fi5vR1asItTAY8A3O6uefgUZBFodR97nw3ahc/fDb7z+s/nP1r2Y9hS9rnIGG7y4ACA/aSVmBlOoXjYF3gD8BXzxd8Nvv73YFYgq/WS2FLIj912QQkqnvfTWytqd/3mzxleMD4/pLXSybbql6cfdxJQarb3jBosurpSREZdutPL/yC88v3AlItYE63yxZlN2qBXHXBqAy9q3/XPVXB3hqgZiD3La7X1cycwYFqMzAPwvM5yAwuSxiYP5vIfB6DoQ0P7Sr3VcRH1fKEoSrym7sKmrs9zUC++WXpZK/TwfC7VXhj5+Lpcr6i6meGfEyDxgELOO+u/TnxeegdOcg/b3269rPMfZSJvVnuWw+F+17tNvN4opnnzCtwj72lhrwH+8h1YKWJPOe9gNIF0nvXvDevfKMwWetB1Evrl7VfvW93K8+9xtkja3+/+tgnsAFQeUEWufYFafo6v1l0GXWAuWb4CeoZ/J8bzK+EslXPv1cZDGIjmb6j9fIpxvex7w4qm8AdpVWn/JBDACDLnKfIbqEXNMswW1/Lr4SN0C9erIUUBLkM4j3Jcy+Lri8/Yo0Akm73H8v4k+XNt6iNwjDVdU7GQiRwPc9x3ZTgKpZ0uzdOSBe/SXlxih2oz9ptQLSQVgA+SsAIgaJA8j9aTqlBGoCrwRNmX8fHi9NF0Dh9S5AG/mN/3F1BZmyREsL0hN0TssYYIUfnqJWuQ9sDCB+s3Ab2dULTNmkXwHaC1/H/vhH+7+/+h7ZTyQLeCDT9uwOWHJcSNbzHy+/fkP57ikgNF9y8Tnpz85+13T1x/ryH5+LJ8JvvA5SPFtK8x9MswKplbfPaFsYqgUsk/vv4QPi4FmFP74K6atSf8PyacXQ+uqVSdqz4qx+zL/WsmfZM/7sk0+rqOuq9hMMfxv2MYy7qHc+xiX8D+Xr3153gHx+fiXdz9+T7k/SX4b4tPqHXcmfRr3H5afV+iPyEVleHWOQd0Ch98+nVV9844of/3D97renX3zvA+C1hQRB1Cwh2ka+92w0VP+7YwGiMgeEt9h7AjX0W335OgQUmbDxw2Xwq960S5kaQWV8ygam/1x8c/57YgD+LsKlOLblHxL2WWiBK1+e+lYHwKuiA2t7SzcW+svuJ1vUbf23T0WfZR/eCjv3//WuZ6F5EJnAbss2CeQI6Gu62H/eAX3Ai9herv+88zs9L+zsFcFtBwDazZMH3jPCDp/l5MPS1ALaa5atyVLLXrwPNlR2n3UL4G6qFoSvndDSO31rrP5x1WfKgjW88tOSuR9WSxMM6PRrP/th9XWH8dwIFj3YvP2y9NKLnmAo+O/b2G+bWcd/+/tfwHhvrf8JiHhhjYVnXup+jx/75bDK7gDzGeoRQCrdZxexVM52elbYf1QbLNj4dQ9KpbdA/m6D79DKF57fn6p0r53pb29fSeXdee+9IhgOsvfndimWMEgFsCC4fwUhePc/6iLf5wICBK0MmIzhPrkhNja2RQgKc4M1ThE+im4IfOtgiLN2McylfAQNEMTHXNzFUBuzyTW+RglqTSAOkPcK4y9LNxAveAjbI/w15tiBa/s2ilGo423XtkNRDkFQBIa4voN6Dvl9agry9F3Jl1KLBb81tIsx3nX97c3BMTByj7Ui/fowMGTaxBVz1K1DzbhfOgEZngx57Vw88TCouII1nUWbGIco0yGLSobDH/0UXdenuTf316OYXOyZO8scievEMUfrhDpohTTRG20MVf6AmlfU6TZnl4Q6PA/iPQrDAowfSEo+7xEtKjedaYqQ1DlWXKlyRvInnAsOUuWasiWl2ga9CibuFWNGNIcdh29tN/BaA9fQzMZpg4JyeNQPU/dgsCZxY7O1wp5wrhJ+T0u54lM5svGcji0ijynDtBUB68QqUkDGhU51v3SmsC24sxvzPOnUpkxuxERlejLndueDxYgbeWig+1D5FXTrJFhI9F5p7U0QP7ABxbYMct15/LnqTn5A4y15a2PIC4ZD3GfGJHX3cLaMq817LOdU1ygLYrhmtcOJL6wYdkkUOdKe6gx640SZRly3+tHYeLp4ZskouWqaxJ7XA2ZujgEWZ53Ui36XSWeskZBtOTzkVsRmRqCV+YrmyabfinfLjBurpNganVnaSrVgOuTVJihS2CNO2S3VHifo7OpUXa2PD+tu4Rza3ycpctTr1emjCh77eR/Eh50CF3fnqFV9paj7waM4kgxbUrVmHdbOmwxvnEuqNtd7qOx6joLM3uDje3kJZ+K4u8DkDhInfsqiLYJy9/jGUlQQ7FSdL4zbRdxZOHsZ4g2dhwkth3B3czgoIXN1j9xxkclZ6sz1HZPHmTKLHt9KRn2Pp9mw81Y1Esmxaty7EGd1gCs4uo7I0EmiJeKYPPE7KIT7UT2gkw3bwQXHUosa4BmdaDFsuUpQ2dDTnNNGZOOOtUNIDgI4JnyhSWtGwd0evmmhVc9dHreJO07TvsMfM26Ju0OfKfsqs5gmu5cSzdt9m4y7tcDkh+jShHdT4In+cOX6mdMtrdYveDtf0KMxXa+0tM53B++Bm3Kk7DenaJT1BqaoYfY63A1QAjEJ8PHPGCxeXXbWeN5uhJZrFeawP23XdEqNa9KYcrNn8HNqVbvyIO0tUOSY0wXdhaxYa+GZ525Iu+/ymhU7PizT+XAgETU8I1t6t2vWLn0QwrYVqKOAaDFnYGxiNxkubLLtoy7VAi52pSVZaqWG6dWKr8WZnschw/LTg6srn8kTm7RGkUW2B9vU0np9uaMaQvSP/eV4tNLrZAib+LCnWuMwtP0IE2G8vR2Udh0Su8vWcSQskViwD06NSiWru7U/mPHDTPN1xR7vsMXtacELN/tOE7prb50QZHLJTa0ZMYlcG6dLUkpFxlKcUulK3zTBPaRHut1udof8ATVXyNlf56YV6MTl0nkq8PUEnxEu1FqcQfxNQ18H4aIldwpJY+laOj4WMfkdzRCuQvwc5U9dW+4ndDxNdG00jMXtAtLGUVE/jltYi9xHNo5wmahq6uYtldeCcCbZNTIo++iabKrdJsKv55sC0+7jdNvXnnIqTL7ftvLuVEwSdg8IyrI2V/LYbvqzm+wxelrDRYHtBdi38ctN6c9wjqVTFTxc24nS9bn2CvnmG7ya8dZWT3i63TRX6YGdd/21IhnzOiWXyxBWPHpvMpaNeq/c7szLmlk35YSXrdCHfFrHSr92q0NEIPvOecBUvUuqzDjWG3wys9OldSt4ZiMDF6Py2lAio5Fueezv0i1WZGEar6Ze9nwvrfvdcElC2WkAn5vKCTADjRvbsMiPCVp7Yzns1pBRGRbUFj6a6LBMHDBKn69KCqdOxh2CcTfgUyFdPeEIQUjkAifkJE7gpRcrtnYxH3f2WPo5csMi6kbHUYy5EOvqze0aCcJcOes6vW/ExyBJncyFICkwZJC0Xm5OCWVusIN3rc+IYhJCpdrcrd7dGTfbwyiBoXjv6Rdb2msCdehvWesrTCbkIavjt2LkjZvEnx+6Om1JeoaRPIguI3ovAYc8ApVvVIF4WNilvYAAbLlGbXQXmnjqwcRMODi0Ysl7o1CrNE9mlondIlaIUqilTK9m2bJzPRfoTu1rhjym4RaeaDImysKC672szwluGSlkewIBXyihubPwHMEtXSdDJ/oCXfbsVYGZi+yIfeUc7VG7ZXwaETSIgTkoU2aet+vUdOJhE2bnkJKYvdxt8G63oWWW7wwiOT+EA0idUtiWpC4FQVBk/Joi4ewokJY7nAeKPQQMFKdjXbaMSxfx2N6DO+3UuTQaKd9R5R3rdUnmrid3DR+rm2U4QgrXtTRfzapmcJrE5Op62CFJdiQ3j4OuHbSzy2n3LtY95UbGmBIY6WE6qAer6s7O1LNrIoUMnL7vAl64tvK852n8fjFQTrWuIXmoCMdniDzPszZ0hmDN9bWAT0I+bcyjFDo3pE6CU9BR6RxqJxw9bM1K4yeEyjN9gw27um490SWoO8vQ+S4/W6GT1Ov0KIyxJq9PYgOl6pa0aNS410dShcMNlzHR3Ob4Q8bQQAAkMB+EALdaqaWKvjVzaXdMpyQSN62WWSNjHgajOeWufrrCtRyJ9zU92HIATVATq9FFxuHdKJrH1MiOlM1FjiVf74jiwWS1tnh5g7uiohBYxtsB80A52b3QGGsQZcMTD2wGLVaYcPDuaNw1RbjiWpJyZkQdpbRPVCHhWA3rj2w/+7dQbf2Zh3eNdYsP61wqO8orSUo72zzLsYdjZLBnA1EepaUm5Wm8cVdXNQUFT5jUrP17yI5+u7M48Zid6s3JrGNGRY4HT+Kg07Q3j+4gn3wv1CH5kh8NRS75cNO5gX2Vx7kqBbxyMlnXi46X1dsO3PbrI6lXGua2uGRJkHxU9EsR6Ca9U7LEixR0FsTmfKdr8XbIfU5o4y5+GHbL7TxTs7PIOOEHqKkuQ621EWXTXnrdsfDB9oZJRMT9RqjGSN6Zpiq2fRrK9+1emg7WOt+SWA4//Jr0XENhkGmPSM5mv5GzMjxYNNWluFHpF+3qnC9UAPf8fBYf5iWfFFe8t75ZWsmhVxN6i1yHQc70vGK5Wih4W8jXNbyGMglF6/4y2a1zsjYatBHr7SzWknYZjkgLWDi3SoGKcntfhCKDdHVgHcQIRyrXkTJMIVLETZWZKC0spvVLmjjj2ZTXuZNsdgHG8vrRpYbsqgHfyy7F4Ttz4qgctvyygS4xJ2coM9WTdbRceLwiaRa0o24id4cC+43Au887frrazA4+7Un4fol74XKKzzFoyyuVKQP0IV0Mhw7qwXs8ZvkA6ce4HUoJcgYvtI/yqScPzak6POg76snnM7p39kFetgapojvWgcXUlhtFal08u5u3vL9UiE5ADDsR+ZDVuHX0pDwoo+LhXuBwOyjGYz+eqL18kJOpoVtxHdrORULDLX+iNOfQ0Vocnc6ab24IREMAB58MkSkMjREPI32ERBLBMEsmWs/ASLWzDkM4VrqbXySNX9+cWJTuYrx3b+K4f+yMszLGaIN4HIKQiD0w/ABo6XbyCYvrxEAWTgSugsByryRJpRrlQ+ztml76o7K+5BTdVCZ0Q90uUBxRZM98n9xd91oc8guPqSGW9wF50zBoreQkdyry634nHrmt3ZREdo9lqU5EJ9PawsK2xQ1s/A4tZj5MEhEk2Z58YK8WP51Y3bldj92RayHnIfVI6UfVad2cyKLnJZzkPBvK7QGJCt+TQtWjJtquU3Qrmtt0Ko/K2a1LP+7L8Hh8KBNihjslut+F4tgWplx5qH/V/Alf46Rmq/ls8IIaWB5vFpm/naW1aeq0x993extrPHHdRgp+2Uto3YSN31Awc7+25117q6A1XmxMTXGY7Rq5wZ6NFPYcKBl18uEzsdfy4Z53HrzesodRPOYykRgFVZRlTV1Tq5+1OyGSNGVcRr7GBpxkB9Rh1uRAPvZ8wKMNx6qdhnvRw84TzmHIm5WIxOWQ6iwZQHgZgijV1xF5aUogz8TFHaO7KdbIOCjt3N5sRhjbzYHeBq7cuQKeejsbssBOJAW7UFi4a+7jpuw2JTqSpKSDPhrvTON4Y86UdIDHTjjvTiSpQ37ZC/PRCUMhKTuvUufZkGA+ufTkzpvSubyKBn46Y4qli5LfbugRut088UK57YFld9Rue0hcYdST9DxZCWl7thvui6Rw3JmrL5tMA9vzi08lu464ajQPwUec2mpzKtjrozxofGa2Alxtc8zdaHAENbM/lpdtxMJcoN9ul5t5oB0M0pEplAKve9xiaig2tXR7TCUrDpF9I5HzlZo2oogSu0C5o/y4JmCzMc5dje6lzYCsj5QLo0kXCYyD7ZNEoK2YORDkmSXuyoQW6hCAjcdOp7xmh01myPVTo4ezvaaIIwkm+o1gasRIhnZHOLGKBhvMvOFn6y7R/nTyz5chx4YgdiNDdO+u11qnUgzEeFvKCULy44VRpHJiw3EXXyuIYl3DT0EQmByBm9YpNUd13hrCrmeFUD+uS6dKD0xF7U9c62/aEXJ3U+NJQ0SvZe3oD5uCHIo5m2BW3muwseetsGK2VKINVGqfq0t4YqTeghyOY9AWn899NA41yuFlrRfICSO9YFe76v7WjJHlNInZQ/1DnV3V254Qv+P3chLCObm39DXnt/5tFtWx7o6X83zYoiN8oz0vpx7rbYg6ieheLFTXBYgh+GZ0KGw2PYjVBZMfsLjCkPV0I297vgGWcqGR3t6PywL63XP1a7pGAccIiow+7oovsdypG8FWvSS7U6m4A4up253B7k4eEiD9Wm83CkefzATayXjLc50FCvT5IJYQfsddwtPnI+oxhS/uMHXjIpKS+JSCr4nT7FcV2DjGO8gzqQ0e8w+4hwLCGPr77qadiHq+Et4EK8dAzHVKE4b1KVLb1LsT2flIVBCLEtn+Wtwz2KUCdcu4UAqBXWrmtad7mCe0sSkvONI5wdzhstRsOPuU2/hav9xYbGNz7GhklJiGSG5vy8sl62h/xOf67M48pW2ZVjCiaxVXnCfx4v7urAPX7nYM06BXYqjPlanCZwsLdXdM97G+J66DqOoV2Kn0IcEsnGOMQ5jo0h4EBMULQpNrJzcOhHl32zpm54P2SN0+qvNjy5t9sXagUknWadsj+Ei1wlFcs5YVXBXNmRMIq+Fku3FGmKKL5CSRBCdi1wuU6nciBNsQhSOj457YurFCdu7O3G8ZGLAYwQsIYaqQZYekLwxELw+Tjo0Uvd5DjX6KTiOWRXvzOhy74bEG/dE2QA2vVlq7uUHmuS488XA9kP4tyaUGY9mGPZV7/QhoROBHV2Av+F45n69gO+Hv8Unpp/XhYU343rzn2aOOshQ/Ix1pUj2p3/aMQO1INFYDcqIp3SCr0Axr0vRO2sCcs+SyRpH6avKYlZMydCnP1Wb0doGuRjjctmTnWcMc+/dYGru6dUGQKBWbO0EvrCFzHna3QZ9bNFJ4OSDOHZ+tz3uds7jtPUaSwbwQaXSUd87VUi1x0Oo2QIexgiqavOOKvOkjCQq3+vFuDAzcOI6GZ45mqsXFxiMNQvbZuuUr2LGNR0oONX7DkWzrcyl0avize3pYomMhjjY9JNmw+BzjBbsWhmjGQbv92ENrtkNzU1UfkHE82NQmSY9GB2i25TNIK4Tbdp91YagozH1mk7LPJF8oTnsszCpPndgio0eJQVHuHsrCY5xpEymOhfYoZXi/n+8015Szf8SGLkLQ/SO+4qoo0icbOkFJpYAaPwdV5T3YS7IVTlTEs4HhPGybxSe6hptaga7nsPaVwX3MlmfBvUZFe5i/XLqHJmkKUkJ528HNEZsbMaYZiDklsnzctzelGpm8mOca1I/KMxrFuK3Lo4+DbCXl4Oztcz/G/DtG4qjkeUnQsB4ms72jTMOGteFApTuKjQvIojfD+TGPKkShA5WH95vFmE15c+HtPeWl4JAlmOvyeHh8DK53OQRJZsSMyOKFATdKy68vtHr2VNk4FOoamaoqmc2148wNwol50p/YTKZuCINFjrlXR+90JCNO29jEaUcaHoaYBBliwby/q02SwycCGFS1cF0gIRnCPT6CDN+ZyjPDVrZIoS4DsRHS5MZj18M1w/VlUZkpe2NDtIBQVEGgZnDGU7CrLqebfKvcTYHFs10h5I05YRv4/kC8QUOC6GGQa6YnvTLF98M4PErqfkw5lKbpv719eFsOHd7Pev47f7qxfJH+/+z7/NdX719PeJ8nLr7tfXqu9em/hebvH94aNwZYXkcVbdaH71/u/9eDip//xXHhMnN6/RHEcv786L4egnV22L5gfTvk/2LHYPjrUG65aNwo7vznYfhy3hG36Z9PQMLltP+lHwD7fsoIMKLLMePb7/8HI/aNaDYpAAA= -->
