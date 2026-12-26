---
name: "rar-cat-agent-skills-copilot-agents-news-scout"
description: "A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_agents_news_scout", "rar_sha256": "385dabdb91c1d566cbd2555cce90955b5d031dccf8c14d4b437b0733b247eb87", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Elliot Margot", "tags": ["news", "copilot", "agent", "digest", "automation", "weekly", "teams"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_agents_news_scout`. The original RAPP
agent is preserved byte-for-byte in `copilot_agents_news_scout_agent.py` and in the RCI capsule.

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

Copilot & Agents News Scout — A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/
  Upstream author: Elliot Margot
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_agents_news_scout_agent.py` and embedded as the fenced Python below (sha256 385dabdb91c1d566…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_agents_news_scout_agent.py` first:

```bash
python3 copilot_agents_news_scout_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_agents_news_scout_agent.py   # or on stdin
python3 copilot_agents_news_scout_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_agents_news_scout_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_agents_news_scout_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_agents_news_scout/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot & Agents News Scout — A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_agents_news_scout',
    "version": '3.0.3',
    "display_name": 'Copilot & Agents News Scout',
    "description": "A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.",
    "author": 'Elliot Margot',
    "tags": ['news', 'copilot', 'agent', 'digest', 'automation', 'weekly', 'teams'],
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
        "upstream_slug": 'copilot-agents-news-scout',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8788508bf8b6f1d2',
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'kind:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class CopilotAgentsNewsScout(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotAgentsNewsScout'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(CopilotAgentsNewsScout().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6abOjxprmX9GcjhiXm1MHEHvdcMSA0IZAIBYhyXWjzL7vIEBu//dJJJ1Tdtu+3R0xX0ZVEYcl8813fZ43lfr1xerasKhfvrws0zQq2plk1UHRvry+uF7j1FHZRkUO3rIzqchda/ycFXUe5cFMc4qunYHZRWZNY2ZtaLWzxrHyZvaQGbXgxdWbSZFTF03hg7dFVzteM/OLGgz3ZqXVtLPe85IfmtmiKKO0aF/fL2Za27lR8TqzcndmBV7eznKvb+63ZdG04GrmFLkTNd7rLI3yxHNnbhR4QGJbzHTPypo3YIU3WFmZes3Ll5//+foSgeuXL7++OKnVgEcvz7XYSXyzB+LvVoFpqZUH4H05AkNycF96NVA6A49cz5897z41Xuq/zv7935MeOK358cvXfPb8fH2Z/qldfrezLYChQD/HKi07SqN2fJuxaW+Nzaz22q6eXDZr2hr49e0x87ukopz9NL379FjkLfDaT19fCqDC3e1fX36cAW9+fam76fptklJ++vEtLXqv/vTjdzlNZ8ee007CgNZv3573T7Fg4PehkT/7pinLxXOt2nOi0gPCf2ff9Hmo/hT3dMm3x+BPRfk6+2vJkz0/AX0f6WUDuX8tFvgAzHx5i4so//Rcoy6uXm7ljvfpx78T64Sek6RR0/635P78EBx6lgu89XTJj6/38P1zBj1t+5D598uWIGH+J5aA4e/LfTjq72TfI/ufRIOEB3X0Hsu/FPdXE6CfZj//rW3/asLrzP/6wnspqOfaslPvy+zXe4r8/IP7/eEP//wNiP4vxWh3FJgkfMusPPJByX779vMPD3D44Z8//9CVIItBAX/r6vSvZP6VX+/r/MGDz1Gf/jgXrG/kSV70+eyjhma/FuX/qn97mx2tNHK/P2++zH5fidMHmk1GvC/6cMHvqrEBuv7Ojz++/AYwJwfWdM79NcCPf/u33wHiA0RBgNso8ybl9TBqZuD/hBq1B/zaRMCxz3Eg/6cITxoX/uyX/+NY7ec7Mn5ukihNG9h5wNm3+8Pm24SX35pp6i9vMx1IBJgcRLmVzlRWUb7mD1QFq5W113j1FSCUPbbeZ1DIn6eLWZTPfvlbmY8nb+X4yx2TowfUqYvtBHNNl3pvk0Fm6OVP9QE1zLzBczogOS0coIYfAWR+BYY2RQqIop2Mv5sCkBwASVvU4102cNCXSdgvv/xiW034NX/gMjZ7MFQDgwEf6sw+fwb2+GkUhO3X3HPCYvbDr7/9MPuP2b+adRc+raEAZni6H2goaPJ+BsqpyybrZ1MsAVbc3f/rb0+vAjG5V89AsCI/8h6TH4T07mJtw36eE+TM9oBrgVuzsqjbiUSj9m229Wcf+oJFp1cTHYSA42auV3q56+XOeKfXr/mHJ3PAkA3IucYfX2dd491X/cWurbuKGahrq/1lJi0UQD5FOlFi/SQjMLnII+D+jwR4PAdCasDD3LuIt9l+SkBA0rVVhrX1XMO3HnEBpPM+HQi3JnL+mk/86k2uulfDwz1gEPCM8wzp5ynmgLgzUPpu8772fYw1UaR+p8r6a948M92qp1A4APnBokEXuRP+/+OZUk1YdKl795/3aCmeUXCfUbnn4HtH8b9nD6KfTUz/lPC1myMoPvv/sr2ZbGPXa3W5ZvUlP1vudfX88DmY2U4i3zUdnzqB+vreg7zjzDvcfs3TCCRQPf7jMfIeqeeYB4R1NdBCZdW7fJAmwOeT3HsWT1lZ11P+W1/zd1wH5s3uIAYcCEp+MgJo/77g68PGu6YhqOvp/jvH36Neu5NHQKbOys5OQRb5nufalpMAreqpEp/xAyntTVXZh5ET/sGqGZAOMgfInwElIuBYgP131+0LYCYItV8X2ffh0dSTAS3czgHahl7tvc3MKfYgoRpQwaCxmsYAL/xwFzXLPOBjoOKHh5vQKh/KFHXyrqD1nkve7yPwfPk9/e+6TOoDqZZrtcCX/YTDrjc8Ivuh5zNWQNlsKtj7pD+G+2nr7PcE9I+v+V3HD+gHOJBO3P0758xA/WWPTJwSrwFQlHkfSf1I8rcH0z6o/EOXL7MFqz+KbKbdKWn2KXsvjzsvGn+MypdZ2LZl8wWGP4a9BVEbdvZbVMB/4rc/0tzjXfN5qpvPd0qC/7DEwxtfZn/Y2PxhxDM1v8zQN+QNmV6JkeNNuff8fJl1+QeifPrd9TNw98B47iuo3QkqQeJMWdqEnntvRVTve2TfoWRy+Ah49oOF3ocAKgpqL5gGP8l2IrMe8OddNvD91/wj+s/aACifBxOFNsXvavZOxyCWj1B9sAV4lbdgbXfq1wJv2h2lk7mN9/Il79L09SW3Mu9f7YomKgCJCbw2baJAkYC+p428+91HDzTd/HHveC8fUPdu8WWqotfZ1K++zj5az9fZ+2bgvmPLO7DP+nlqe6clwVDw52Psx8bU9l7Ahq4dy0njx95p6raeXfCflZiKB2gM8LmZdHmvxmnFPwkBF0Hg1X8WIt8vrPQJCU1rTWQdfdBIA/R0QevzOgMxA0UAagZAYQcm/HkZsE7tVR1gRXcy97v/vptVPGz57e6G9rEB/fXlHRqeMXi2hGA4qMFnHYB8BguC+0cmgXf/g2bxORPAGOhZwFSMJlzLdm0GdVCXIEnHducEQTiOxyAMQdiEi2Co6zg+7aC4i9s4RtkIhWH2HKc8m6aAvEcmfptoP5q0mbs4QVPM3EV9zyFtmkYQF6FsDHFR0mEQbG5b7tz2nO9TE1BqTxMfJk3+++hbJ1c8Lf31xSZxMHKDN1v28VnA0NGiTDweiBNzI73CPuxFqVpZ56GjNjk3d6O5MtA4C4fcOhki7hDzKyoSL4Yt1yfXaPlqc9wGkCrQo07sBxu9MI1WFgPb6OdAX0Rd1XaYXfjAK/ZgwEsMhudHeNy2g3dKSWFbhO3xuIV2timu5CQ79mu4VJtoPxYVgQiJBpHYusIbrG/xxNIqLRYYb1NU7S0PLZI1GChWSFUcLhEudbETHZtL0FHn+Y48J0W7jNB4edRuW13ia91TV35cRjttfh5Nsb6sd+ZSTN2GGDaIFVWQpPNber7NhXXHZEtOEdzFZS5d64G8jpSwuPrXgYWFY9Yw2Lnz65q0w0pbtV00yn5O3Aa8miMDDImXFQF5NnGUInK+be1thPQG0pza1FqcoBVhZCvTrT3YcG+Uc3B2StwzCYQt9BVAoFWk45jUwIq2kC9lUzkQAoXYuYZXWlu2BI+aWgiVeHObd7Q09lEsSTaLrWyvqs+UlEbpfFdm8Vypla3EyQUCG6KMreawgnm3mzjuL7myySXYqpQzg+SVRppiwY3IraVcYPZVVfprH9xqHb/C+/7opaOdYMsOReYxdcMH3CCuLhPaREqe8LDY9d1gMHak+KmVcrYtIlsJuvXGFXLg5XZOjMXZ3Q/yNnUav2ZIwRku6ApZsKZ2uZxCmzuxarhmbUxkIlPtTmWgbV1E1Vm6zuWaLYvy6IzrwV+kQrZl1njeMNEuUlWqPYnVyR4vcAHj+2K9mYdLKXHPm8si6AqfopcHl45kTClcQ3egK0zQdLHYiupu7kC0B0d9d1rzNzB4seWjGoYZE44O+Xht0MC75bZ1WWZz2mIS04tckRPm2+tQL0+emWckqh0qOth5sD7u4vpIxeKp93ZOQfXztaGhTbBvD3uj3dbSroGiXRfF3H5/4CzK506JAeM3lQ60MTmT0SCIjnBMwu1qaILlbsmOkIEJec9sCrxtrxhFQUwnuiQJr8gB9q4+Go9ytvAOhlArB9rbIgdE2EiEVgqkmkPb6CRi3HmNJ5cyCHs0HFy33jnhesWtVTML2GanD5p8Sc31MC75gWuTMjay3r2li2Ok1uQ2a0H1JCyXKJkR2IFsH50YOJG53BZ0FF8xObZRI2vwYJT220zIOokWB6c0kgRN6tVuyF1JWsS8wPtSVdy8AlmkS92+5fhSEBp+NM5tUNp46zBBE9IIEzibGse8/VkejFFjkNPycnCgVqrCs0JsNolXmvVKq5jbYT0foBsALNXmOrAFVazaGV2hrZ1mXY1RSB3buGIC2zv2vnLeGSvrQIzSRVttPFxETBHF8uqG0jTJJfF1YVwo3bVgv9AWhnDyOUqxV9HmeMOdk6ejMhFkkh3h4SK7IKKMF+OOupAlVGzdcLmv+nQYVKZWPTtCHYNKkVsURaudvrkchaQf4KvrKjftcMSZqnBxFdsc1Rs1v12IQ3gZKNSMGvxA31bkTd0nq9zXKEVVTx3L0xLRSYsbzeWeL7jLqBElmOhEqZHPFwFjBUIxL/DW7JC9ujpecD1bLXAzwnYlKasZc8TpfidK8Y6jliS7QKWkUoyjIbFY2MX7WD/jt+h4U1BTdpIe2oXzbkmzR8GQNB3iBbQkNBeP4FuOGfwy2WbisIu63mWHsxR2eHzhru1qMNd26kSlH9nJgeKzEVG1UMVMAEFd5fS3G3cTMYVYUiHlB/yu3Zx1+GSWbeb3DOkfaTgeZKtUFn2NHEDkY3Qlqw3pOOvrsjLq6FYyliy78m4+NwH2D861ljSkz4tsaG97hhAANhDKPoYKBkGhxM+rQO/NVj4SeHFaePMsvBWrE7fan9Y0p9qiX952h+yYJmakiRLrCfpwgWGvEmCRY9WisgXbyAgVAri8Q8471hdLz2dT1V0S3brROofdwntOGdbmnqwAW+I+XbrXbT5s5MUa0jNcpzF8dU179irzyIFaUWe+3h34CwKQrXAGtswveNyQrBVdLlsys5pRM5XFlQtL3hGLZcHzrFRR4Ybtqquk3xjoYjRzwOsUDbj3hGOEFm/pDZpuvIDOuMLj072y41lx25a1eEEqOw1bg+IuHd/ciAwyfMCmi3QVb/tl7WzKgy6kCWayCs8G6xPKRzKcWGkLkYF90vQKUn0lh+FNA3k14ytHn8ThWIdvbAfV+O4QLVC2YtkzJdMHH9mo7WrLWb4gnU1iWFX2oYNPdJfq6UGyTvOarZWjmRX2jmtZwetxJXEqJb4sRzIdA4cIonEQ9hgaR2KAMrp+5dalKO4LEjoOLuOvtvla5pB+vIUYzemK4seD7VAI3jb83oHOKaqiVs8Qphbv2NpS1Wu+wrzxkpRc1F+IY6mtRoS5pPocv4Zjt0SbKwrtuTJkyn4j2Zthb5GrBehXCLcw8Kglh1UyGB0dA+2lg41q3Emcxxp5g0Rj2MlBMx4zOtMXV0yd1+0xinykPcwXF7M0W5xNEqyic6PlUhGeh1ttAaDdy0+001bbwDbCdY846Uqz9gcBEu3QqSUzMWQUZkTUiXA0zUicdpAGChr/Gm+WrFtoyfKYU9sCZ+i1oka8cez5Jr/ETXIuF6viKBwjI4Q4LWSNXKzo66kmcX5/G87XLYvt6JPisucKWc1jHWUY3tI0zT8c2XjO8Y55NAry3KTMsl7IxVD3F2Os5jd76cZpIBbhJbYOC2jQpnxL3SI8nCRaSGTSYr0z6m7swCYCnDoGgYCSeFChBRdzpO2JR6ciVNyG1qOoqSXW8xZyxsH+zB/31Upej5LKB3GdCWWXduSOaYu9ehlif1eLGXt0DKXztgMkSCMb48UBrnxHQDEtOs55sRT343IMFmhxYPvYEBRhMLDlVSwPVSotDLmTVzGfOaCe1jQS6AceNIpqH10a7LgIL1LDsWOSVYSGZx0i26LFnfN9tjMxb4vdfArddOsd38VZfLuQw85HQPkXB4v1rY5h64ruW40SBaGSeJE8D61NCgk8P9xaTiHIMuK9A2QtXYU9CBfqGB/OhqtkO7JdrWk0xa1iwdbNXLDqKxkVhYwMOF+XqrCu1vL6CO+IYr6FJcjUq+7GQhACOqe15XaLFrSDI7sf9/1SWMkUxtH8bbNemxkhl2wS4BupJPo9triwbXdxudzgs5aBVP4aLIfGgylb2qx8JKuv6VLwrA4UGxkSUsJsl511qtidH4+LYGVF+6vFV9bx0J3IS3+LSnQHcyd0iyd9WGA9165UQW54HWbN6riPd+uCE9tUrdYaGYfGofWsPqkrRtgq3GWuSmvjlNaB5uwgv6IgY39m0y3FyLdbgnUKqYt9VNS+znM3w1wk8vImGbobZZUintzz2lzfCBtfxzBGlAaU1/3q3FgV3zZ5vMvz3K6QC2qZjg6Rcykw5VO+VgwERgQDYrhhjqrKPjxf/MDRxzNb4zcdNtekWEVG7xfHiybr7s4ntj3qxdFcMBybOg0ps8V2u5SLwvmaTw/7UxSPjpVg9KbnhV3KS8kW1XMTaSj/jF8Zbr5K0p2IsKt93o8nlXcHl+K6uNEFDiHYMTVPG14LcEnP0VB0FaMqzcDXFpgWHgohQK5ovK3Qihy9kx2YMV/0YhfpZceTO7CRbcq6XVy7Riyybs7Jh6OiEQMpLACvbizMqtXar2ksPNf+pjiKc4hE9VuVz1vVIcka61pLbFfXjoROipq7ca1hjW52ME6ribxiRNlNqz2kI6Yux/yeD9BsGJXAzNQNDlKv6y1zba5sjZD9tX5QWWrtGfRNjmQlgoequZC7hRUQx/RiUnyvYFVzpoxm0c9xnk70Qgmu5FDuzvJmmZNzseibPc8EW5S5ApbW0dbuZFhCmxslRJzIC4zUIwTSMXHNdS1CLDLiitZ2Verd4kTsQzhqT8rFY+AbdSmY+WhfxqyNI95l9xt3mUxw2LB6h2bH9TBQxgle5pdNbzB8TNXGIPaBhNvebhkOARQ4QdnpzraMNoREMJLMyFp7aQgF2w6FaCDZqaHIGAPNuWqOaiC7/nXMas8404d0cHvQC5xdmPN3VInFYItVnNpBD+RD2TUKzF/rui721bJTEDwkuRujdPO+HBz4CpW70zAWC/Ea6qdo3NQQQnGJLQSSB4Ee0mLAzqXaDKgdtxelSUXGgbG4DTe7nCXPQs1KqrBkPCUECmP2rUCv2TnrK6hDWXOvUqZrO6ZtXq8X7xT2Nnqe1yeZT+NjbTuaTEHYuoY5W+Q4PaiZW+PZ7OE6nE4kstjK0LjNDW0Dp9TynKsRFBmcxd5Mtl/yZzT0nBDayZCgnDJ8pJFeRorNcOOQTAm1M3YQrWHntbwp5b6gN+JmVcm0z8rHRY82y5Q+NFeyM/0x8xXl2jT8UsECr2Z32cpaILvjEbvGdLQAm7zlnJs7S0nvLuf1SgkRAz6uYthNhCNqoYqq3HASYgFSSMK15EbevIku40ZbD49syCtSU+guIndutzLIYInZxkh2yEPUOx/gLO2BCV1hETJ1q4cho4IDngyd1ys0pF49/XRdk/G1Jx0t22NL97ouug4OjfORoGo+cYONwNlMlVhnrF5YaNdZ7Xgm6ozeEbV6tkI0XR57ZoUKDF+n/T48BasDLdgdDMVVtU+GbcGPkj+Kei0IonkgN/pc20le5nVyl5Yh2w2nbsnSW8o7b9dqA2etxZjl9YQwRd4FsFyNlKQuaAhTlLg6YXuWKtbu1Y2YLvQyg1GqJebSliFjR5lARhvDzlWH4Xvfk6QL050YbQ/DhZgi61FJtJYey4i16JVqo8eRgOrrvrcCUi1Gq64NmUL4FYEouVsrJL4l8DbrCFZX2LqV6LHB6Gwh+NJlUWkrUwI93JZ3BPIKCWYwcGCDI4O6IY+Gf6vpg3A9L/hBjJnyhEgFEqO6criEzoDgu7M+CES4uBFzOOJ54wa4LPMTIxLp+bH1ogZx8WGbjwR6bDZaCR/XKDmudap2bJuLxv1hbp5QsBmlSbjbgexi1oECH0Q8TT0nQpzdVjc3zR5xmeUKls/aMECnLWgociZVocOVPkZKFlv7roSl8uD5vMnk65zuIUk57FW4Qm6Ffo2FrYoe65Gyac+8lbkIjXE7gGoi4b6kEarkdoPCk7QzHH327J4vKEteyJNanE98f15ESGa53tLfJM4GW9p6obsQeC0cz1YxWPs4FXz06rRIS98OuSbPA1OE65hfcfqI7s2FSGiIsIaFLpAB20Gt1RcKaIrD8LYqB2m+u6jtFmf8ueeYm/NxzbCGflJt45xASmFrGymFKBFeVPaWhMnuGDJg2xNdV3DZzCuaNHQhVxZmooOtyjYQQL9g8Yp4iBixGigfvtV4dCYc0mpLd72iuDE/4YS1xOdzLEXFq3Bcu4Kdreuy909r3D3tA1ufn8A+8TJ9oZ/i2okgpQPU26vrol7nGjoXVC2Xmw1bjysWTbpu0CmDgJklZKGtAZg75Eazdg1mjVUV0oqE6yQplHVL5bJN3EMg78fLyNfRNa30JbZaMtuKkc4M6KYPZkrESy6Zywtj4QWWTySGRpWd5wasJscyLpnDfGM7J37bRH3KHOkUJqguRzG928tdjmmLIB+3LqXJa6i4RT3Co4l6hEzDZxqFQ2mwz0/dEsk9jEINnz4OC2QltVssqglrQcGFX2nnpbE8sRx2Yfurx22xvN+d/esuwZg23Q8JqsJm2NqxDtn0BZJxRUqwiIjzsZZadN7Omz0W3ORVgOxgR6lbFFtgorSjtSvR8BbY+ivDhrplo2StApVz3ZaCBVMxVmPiYVmPBZ1Z93ApF4DiF4XKLXnmVrloBrHkdrsD2JHsDGqez3Ep32PH9ipfD4fIkhFksyPGtkiJxbyS44I0TgS3TZsj5HKO5eLIZU3jZ+UiNluUwHw+6uc9stqTNJEOFKXihmyXxXXHloLEYB3nqQF0vO2cAJMFbnEydIScs3WIWCJOUVnlHzGM3vtcqco5eywhmuxRCBk1sO+uMR3adlky7E9YK/ds4Vpw0p3KFsB9z/VHMqc3vMOy7E8/vby+TAcyz2OV//qXFNPX3f/PvnV/fEH+fpp6P1HxLPfLfa0v/w1d/vn6UjsR0ORxmNCkXfD8Av4/HyV8/tsDuWne+Pg9wnTOO7TvJ02tFUw/yXuZhk7HOw8B4OrxLf7ry+Ose3rwcQQPbqbD9HRyUzsdgE8qPo/wJoe9IW/Yy2//Fxp8jzrSKAAA -->
