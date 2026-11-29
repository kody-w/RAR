---
name: "rar-aibast-library-claims-processing"
description: "Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/claims_processing", "rar_sha256": "5dc490df07719ed502f8772bb8b48b4baabacf7b3935747fd673dae48da19efe", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["claims", "insurance", "adjudication", "fraud", "settlement", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/claims_processing`. The original RAPP
agent is preserved byte-for-byte in `claims_processing_agent.py` and in the RCI capsule.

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

Claims Processing Agent — Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `claims_processing_agent.py` and embedded as the fenced Python below (sha256 5dc490df07719ed5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `claims_processing_agent.py` first:

```bash
python3 claims_processing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 claims_processing_agent.py   # or on stdin
python3 claims_processing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/claims_processing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/claims_processing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/claims_processing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Claims Processing Agent — Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/claims_processing',
    "version": '3.0.0',
    "display_name": 'Claims Processing Agent',
    "description": 'Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.',
    "author": 'AIBAST',
    "tags": ['claims', 'insurance', 'adjudication', 'fraud', 'settlement', 'financial_services'],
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
        "upstream_slug": 'claims-processing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '8720e1bfdde5578b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py'},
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['word:automate'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class ClaimsProcessing(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClaimsProcessing'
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
    print(ClaimsProcessing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/7166bLi1pLuq9C7f9hulUvzQJ04ES0QQmKQQAJJ4HKUNc/zLLffvZeA2mW37dP3Rty4VEVsDWvlnF9msvj1zWybIK/ePr2x4opVL28f3hy3tquwaMI8mx+3TZ6ajbuwEzNM60VR5bZb12HmL/q8ir0k7+tFky8cNwk7t1p4Zt241YeFnWd1CC6z5sPCzJxFmleARp4WSWhmzZPaIm8b8MitPwK27mCCl2799umnnz+8heD67dOvb2BdDR69rR/cT+/MwYbEBH8+vRUjUCAD94VbeXmVgkeO6y1ed9/XbuJ9WPzHf8S9Wfn1D58+Z4vX5/Pb/E9ps0UTuECFWXBnYZuFaYVJ2IwfF2zSm2O9qNymrbJ6YS7qpgK8Pz53fqOUF4t/zu++fzL56LvN95/fciCCOVvx89sPi7wC/Kp2vv44Uym+/+EjMJ1bff/DNzp1a0Wu3czEgNQfv7zuX2TBwm9LQ2/xRT1t1i9elWuHhQuI/06/+fMU/UXuZZIvz8Xf58WHxV9TnvX5J5D3GQkWoPvXZIENwM63j1EeZt+/eFR552ZmZrvf//B3ZO3AteMEBMf/Ed2fnoQD13SAtV4m+eHDw30/L6CXbu80/55tAQLm/0YTsPwru3dD/R3th2f/B+kkzNz63Zd/Se6vNkD/XPz0t7r9qw0fFt7nN+6ZhqaVuJ8Wvz5C5KfvnG8Pv/v5N0D6fyWj5m1lPyh8Sc0s9Ny6+fLlp+/qx+Pvfv7pu7YAUeya6Ze2Sv6K5l/Z9cHnDxZ8rfr+j3sB/2sWZ3mfLd5zaPFrXvxb9dvHhWYmofPtef1p8ftMnD/QYlbiK9OnCX6XjTWQ9Xd2/OHtN4A2GdCmtR+vAX78+78vjqFd5XXuNQvVBii1AA5uwtSdhb8EYb0A/2fUqFxg1zoEhn2tA/E/e3iWOPcWv/ynGVoAV35MQqsyqxF+guiXbyD6y8fFBdDJq9APMzNZKOzp9DkzfYCbM4+icmu36gAuWWPj/gjS98f5YhFmi1/+ROvLY9vHYvzlgbjhE9iUtTiDWt0m7sdZfD1ws5ewtpkt3MG1W0AxyW3A3gsBAn8AatV50gFQnFWt4zBJFk4IYKPJq/FBG5jj00zsl19+AfoFn7MnCuOLZ+moYbDgXZzFjz8CPbwk9IPmc+baQb747tffvlv81+Jf7XoQn3mcQAV4GRtIuFNlaQGSp03BMuAH4DmADA9j//rby5qATAZKEXBN6IXuczMIvth1vppWFdgfMZJaWK431yVQbfKqmWta2HxciN7iXV7AdH41g3+Q1w0oc4WbOW5mj4CqCdR5t2SWN4saRFjtjR8Wbe0+uP4C3P4QMQVZbDa/LI7rEyg1eTKXzOpVesDmPAuB+d8d/3wOiFTf1YvVVxIfF9IcbovCrMwiqMwXD898+gWUmK/bAXFzkbn952yuo+5sqkfsP80DFgHL2C+X/jj7fK7MINGd+ivvxxpzLoiXR2GsPmf1K67NanaFDXAeMPXb0JnR/h+vkKqDvE2ch/2ApDOllxecl1ceMfis5otv5XzBPiT/3GIISiz+//QcsyDsdqtstuxlwy020kW5PQ0E6MxEFs/eCLQCCxAlz2T41h58hYCvSPg5eyX5P54rH2Z9rXmiS1sBKyis8qAPfDpLDug+Qm4Ooaqag9X8nH2FXKDF4oEvwOogP0H8zlp/ZTi//SppAJJwvv9Wfh8uqpzZDiCsFkVrJcDlnus6lmnHQKpqTpuXwUH8uXMK9UFoB3/QagGoAzcD+gsgRAgSAcDyw3RSDtQEHvGqPP22PJzbJSCF09pA2sCt3I8LHUT+7P0apBtw3bwGWOG7B6lF6gIbAxHfLVwHZvEUBrj6q4Dm7ItXTHzzwOvlt1h9yDKLD6iajtkAW/YzWDru8PTsu5wvXwFh0zm7Hpv+6O6Xrovf14Z/fM4eMr7jM0jaZC6rvzPOAoQiiNk5/mbMqQFupO4rgEAkPCrox2cRfFbZd1k+LZ49+DMZ6sXh9fz79GsxetSt6x9d82kRNE1Rf4JhP2yC1voIoht+3wG/CtBD4vq9DllJbsGz5vDzBfyff73OC+dgCs3ky1yGQpCFX+oGxE/950r2fAH/fVX6g+xPW3/V+A+vXhH/aYF+RD4i86sDYDyH9OvzaXEUL7MFFfeb61/xMcNoMoJq+V5Tvi4BcviV68+LnyLVc2nqQTV8gCpwzufsPTxeyQMwO/Pngljnv0vqR3EF/nn68h37wausAbydGZN8d55pklnw2n37lLVJ8uEtM1P3r2eZGdJBzALN56EHGA90K03oPu7eO5f55o/D2SOzZiDMP80J9mExd5kAB782jB8WX1v4x4SVtWA6+mluVmeWYCn48772ffKz3DcwgDVjMcv6nHjmHunVu/5ZiDmvXu6eZfmaqDPHPxEBF77vVn8mIj8uzOSFFiCW5qIbvpeEGsjpgBbmwwJ4C+QeSCeAki3Y8Gc2gE/lli2obs6s7jf7fVMrf+ry28MMzXNs/PXtK2q8fPBq5MBykAs/1nN9g0FMAobg/hlD4N3/2uK91gNcAx0H2EA6NrFEHA+haXTpOiSCeQxNY5bFWAT4b5kmQGiPtvAlTtIE7TkUjTumSzCOCdZ7LqD3jLwvc9EOZxlo00Roz8MJm1wyJkm5OOMhJkN5GONaDG1TlEeZSxv9tjUGoPhS7KnIbLX3bnM2wEu/X98sigArBaIW2ednDUOaSet0NDQGVFHt7RgxcXPZoym1E3MXw+yLaXXsDQt1vtsOapuLtJhfzoNyEW0kqVYV0bjKHuq15SHLVgkUVntntUZVZ7ut78YhnY49OeGZPEB+xNhLGF4hMNFWDJOIV7kKNMXTc2ybR2KAVL4Dq1HBWolyPsTqfU8f7MIoUG8tyBWBRnmwW7pCXjRpxyJ4n1BM6iGxFYrDetPY5LbAt2tKOthlsXZDdaPbY8Llt/Ae2yWH7tIYtcJ8ndpDTul7az9qx/yyn/xDaHSdXydTtfJJ7KYIPu6TATtE8hAzGxyFJVwOY7hbHTwqVI5L7BZ0FQpJsFbwyzYcV9Ykn2G3KO8373QIY9KbqvtuqBUtKPNBRHyRPhqthiAVcxijSd8NPNnlzjTZZ3vXbgNaXnZLgW+SiZYLPDvWnWxu7DFKrpADIqAeDPiwtFRrLVQ3FGYMtLQRI8n0jRWvU2kspU6Ul1dM6fcNz3daJvB1tb32oohzAh1OJSxX7R1ZwqhS0qxmITIwVe6Qm027PFJ1femlJNoQ2H6g83vvDElewpOHos1NJsfzESKogiRF1eXTHQ4pRKY6qnD2FUu/+c7QsktdM6+r3G48dqIbFYZGgWFdMtkHNYJsEG5LXjyDZnRbcVB6s1t3zm6vBZZ9zlqYxutjhSZjW3cB27J37CT7pDrI0Ymviug6bQM7OijspbBC94KI4Y4XWrRparojI+hsjMXtxmBGKKjyKSKJ4GAZ0xjQpY2ebNDVtzEMkzUsMvCkpMub5QKPFzWxw8adB9NLAdozB2nvHFg2kalIqZwwg3Tk2sPyzkBErScpMtyyp8Re+ktGyb3NeLPj/aDiEn87BuFB3ZrFLUUOp5W4NRhE7uBxpFrcICnYg1vSPXUoRNUwRAy5ut4o5+LmD3xvrOggtQqEiHeJDTi4hAqtb2R6FxNnlPBd70rXxBjKNatr54RLiM05CBlgXCyyNn2cbVbWLWXQkcvbs9hLV4Vij9mGCy3kzBaZqN141W2TUsbRC4UTa47aoiV1JZIjm+1V8YhySL0RJ6ZBK/ao7BW9vRvcIWIbdxdfM+U0FIEIUB3DsxO7V5n+tFMyjj10fJUhq8SgbEKA+jPppu32Nl76EJ6kdc/RID/tXD1bTFYQIrqtVtejkko9zG0ObOKwDbTNtXK6j/XUrk5WUl0ztUOkVY5rFEuGuXBccm2fmZJ92V1X97FZuzLnXAWTSSiPIQhMVuW9SGfOEa8uYSiyx8S+HhpScvfLo2vvmoywx+l6xLBgwwo2uxc3DVqnzUZr2BHa8InvKSu2MDfQ3jyBUNBvaxAytYCTKBAZzrJ4icl1cIkRi+d3JwjjtO0ZweSY4CL3ggZ0Fu3szJEuUE0YNlygJ1RElNowb3s56Tb7SWgzQmeq4cD5TujvGbET8liqKNSSUCOzrGGkeCIiD3BvuKejXA47CrcgHpKrENYDpFBKTkbATForq4qF16tDJtv7oFwfzH509O2q6ZytWBDQiLobVGD3+6PJH8ndZjWq0UWc9H2XtJii1NUGFe0rMgbE0QivQG9q50y3/qAJd/Ogl51gopsS5uFbiNFk4q/pQIFk8ehX9jSg6TI1MG/c4WsM3l5Y3ah3Ucgj98GLmbIkqQ2mq/2pBDC91ssmGNtKUr3yhMgY6oo6V/UtS+0oow6l3pGt2sF5d21t7eN13E1ldMIuhKFka7pSKijq9nclU1cUcGtyo08B4wrAQp1wrm572ixO6Qqt7n1odnw3MklttyUilvgqIXeUcEJPieclQ0kOcZ449GV3N9HdnTsHR7Yri9ZzC+xSyOZYsH0NTz2+DPdTgEmx4eHGtTvnaMx7DH9nudXpWKPMmReUEhMFnN+wNz+zWOfObodMW18knFrzNi37B9rny30SlfgRTMhRfPCrSdA3+HFcJ6etNGndWQ867ZRfMhqW1Ole4E437BGqG8SdfIwQx+hXU9yJwqAKaOEeNUyyddSu+GCTdocyUYljtiVFY6PruiN4zdXBtY6+MxTiI07O2JcDH8N9vvMJkLhovyc4CwuxqFPP9FXagHje9dy+VfKjhirR+pBiKqPpicjkwrU8HuTddDsTrr/e7ybGBUXBabtqyVBxiNZqAaWDWlsNkUV7Zx32cY47mi+Y8okD5fESC2JMycpZJnzYS6OmlhvDOUae1x2GNayNwk0PoBrtTl3WYAV+u3j73mSTVTAYJ5jnekwv+Ht1uCGtAPnwnSlP4ZoJ3N7NefuWuttrdLymq5aH1iaEcDG2umfbXXjwkjGHrztyXegRv5VrFdI1UVEkXTKDMeW6vqZs5KCZsgNxeNpdAiq9BIzeltSa3ByOdYxxBWkcU0i9HB1xHFwe4lLtOA3+ScZby5f70+ROa10/BFvMO9u2r9R8eJeuKKVJt2rQ65LbDloeFpKfBhdk2mm3zVEIh2uP7da0KU/bYmmrl6DkO6NZnQUhNqONfa5d7pxFIymY3BZDDnU9nbthe0HDIigLjhD2626jIU1zE88CJIbYhdlirkihgapZ6HRTeM4Ozoq+54/JLTre/Rt/tfu1FfRaKNFYPibedNkUgyCKbWQwdmfuNAJX3WV+l3m1WKlmj5rQaVsnIxPqp+qa0PdBa6sDZxM2kJeyL4R9Duh1FN9XVqV5vHpheuQc9oNSrFzVTtG6PYiNV8XlAeFX4aqQDJR0alwiCYcOUa83J20AZbUymmq5qTcJUnMB34fnPVttsmGo7ooEN3Erxj1niWi1QcZiH+Tb9gKHhrYqpeJGsqk0jLsQLYM9d/VdOcHux1FID9cBI/b2WgoSdrWpbnEA6n3M9+lSokX1qF314aLTxqguff22Ca9efhg1h8xNLvB3Mst5ond19UMhZWuR5kVOgDi/OQ/33sqOhWLmMdr7qIeKHrGD9QlEf35BKhlU2M1qo635VmQMziQSwryEJ/Z6EQaKuC37spB3cbAsi8spIJYsh8WqeS1KdSMDyIjia8RQwjZrsuM5NdgEoEaq153ZTX1wsTjzuoP2/Z0a9g5CKcWZM32baJFIU3ZxPbqFdE6Ipbxru6UZdnR9QSMPS7bbvatGNibgDn+pN7y6ncwtVt8ZflNAKFGe0jqx6TSSYSe8UtDyepW4IRXSxjkW9J6YerUlr5LcW1O5Suh14VidvzocTO5sxXBuiOkV1Eh5s47xi8eD4iWDflWnemk3RtvzEaUqFq/FGzeARiqMcWN/CZulA9oTosycAiABt79rp+K4Wa6TZlx7oVLW/BF2bj7oEDgF8ynQScXQWEmY0N18UL3WQU71Kx9iWP18laO8X51sSq/x7UbMw/WZ9GNdRauA7ZsBuVEJpXTnOl/b+cW/r1q1WxF2aS7Vhlz3+bq7NEZ1ws4gDIuTSY9n1rZT0CXuD/fmvF7VF5CKCdfWnBjU7dna3Jau75j0JNt+oXEauyWhRhC0ACUL5XgsCd0CsHCJprTtVm65P9hQzo3+jsuu9xxgyLRl6TUoG9Recne5gpdEuvIUPZ3crrxEqy3Z1nYYIhQ0NZKVaOfNwFocq9YcGG3u8oa8mEG54oT4EKwy1b736RaRs5N3S6724Xq0UBaWlj1FY37tS5kCG5dUXRdFT+q6IIGkgnS56C+Vvie1aBO4zFoy18xVOpoNkklH30m2V62lpdKoCjatDmBcJUryoPkgY6eqx+4r2eE32vGAxaPrjN6FHZtxN8h9eYKG2owQmifgRm729B5Cq1t1aimNVnG993H87h3gegAxRlmYUBkZ49QFtBqL5NSiLlPs+T0OIilyq1O0ubDZab/vUZdcnunumO+xZLTux7A5Y+rK3SBDnNRwCO9a+V7uwxthpqrdedx4aPfExcqPFILtBArJrs4O1gK1hyUhzoia7pl6ya3929KpQFHzrtuWsJhJn0R7G6/17YW6Q6ulrbso1l9iu13iFh5otYbghugt5Uax20PmaI6XYbSCorHekEfMZZstiyUTo0w3dHt3T/fRvJrNbixjaHUqU5urSFfBjyG1W+trJFSM9gb7G7F0YqOGLCi9nCzu0FwkWcmsmDhGQt4c+wuEW1d3GQYFhanieSgnSMPwJrfrcWimAxVM14tLD6uSxnAZN8HAcj6udmKjrDrapSjGcp1rTLZWwhLcCRloc4vveCZMJALVZeMkoy0fy6az1NjIKpjCPHRVkWNyZ+SVpdTuPffu2JVqlpUAhipheY3s4rqTWEkpWMaF25UE0eVEoE0ptnSppyirK5dO17w6tfQmu+vGgJQoMeYXWUgjNBPqUSZJel3CfSS6rDdKmQUm7nZnEKE1BodICJ1AdAQhVNaDsKPuE8+OCnXl2H4V6sWwZOwrQ8YkgJaRpH1c6U+yfdj0Nj+lwcpyd2B4Z4m15ZmVepcF173JrL3WWgVYATSlBxxS4SwcbNuDaLI7oaytbxv5bmmVuzzdZa4XLWR9G+9sJgYxTekryOrhwylRCBjDhLLcWadeGwgMYhhiRXH4WNz77pq0aDvwB3uF0Kez3fH0JuhafeTqloAF6kq75xXheEcRHe6uUEsoKhk7T/fcdocRG1k60lnOGVtGpanb8u5dJeg0bYrIHpiGQHjCsiUtuvJpW3rYJIOQtqS91p1MXuMMF8f3YUo5O7SxfQSVi91RwR1HXLndMLLuVWPxwHByR1zqhhSKIscgHtOidhrzoCuLCrJPtpJmWGG7pwzZyTWaYIWzFVU4GGSURqYlcr930ZSKTlPZtcHtejKmG8k4F2jqQBdbOU0+SYiDMA7i5pKED8r55BDLpI07ZK86XovHELPzLJqpqKCis7NxyBU+2zt4tM1YFiXSoNIMvqUhiF9pK2RSCqxt7sWkHq/GGcdI3cFu+TRZSZP6W4MzqMu0n7p+OFv0/rzPfU3XYhbhy1iy6I1lmyueu18gLIeW45FoXYOffN4nEhy7ZkuyPof4nS6O5yyTSEo7BwMsJqc89Y7Z7jygZBw4d5lmGMELqCRAlvHZtdUD06oYltY3eB/dlkV1WEq1YQXhMI1MpVd6I5MJDNBg4JfO5g75Qh8mjh2u7bWo6AIiIctlfqLsPIgiRlYEV6cYMB55JxuNa/1iSe0OXpcZI68R2lgb94g5u1OyaS1HDyxTUM9D1RgRjBzvepptWhrlzEELNAruwbBqFaxkksGyBm1YE6XCdduomyk7E020muwtIWIklRmJ4I/Gjul1shQheEgNMM/v88GUo/QOg0zCMTpMyaXo+p5GxBdYZo1r6V6LgxF65S2E6ljwUFfb3hr+dDDra1ZIeBFMPH5OozVmmJMs6U5F8rQNsV2+viS+DgYRKdq32DDJHqYzcam7687NsrxT3f3xRHcon2nGVAbHsK2TKxikzzQRSNeVoN+1Yt+p5d47CXjmXYtW6xpSkOgTDmaGyYpj4pTd6b2nra5lOYnN6Vx4bjQihgtgDi3PvYsvrcPSPDNdqOKXup84oVFCDnfwOK/VKOL6EDuLepWnND81ZwNGXAo9qHV364IgXurUjtziBx9rLPRmxwWUQSzoLn0nz7nV/SiH1LWgDq26YXoTle0lO7G+SZKXDRfr++V1LH0ILrVDckcGb0+wLWjcbeFwo/kG5/vxcGt2SoliLox72NJBboanOzTo9CNIcw6KxQn6ichdhQqOFXxQ91AmBLHnkDZqmNoOb6DlMaN5+9woanWWiAIyzx3MJEvN9GQ4xFh52m/5adqlDBNcOIdEStA1N+0mLGXKVPEWgXpD1id8N2RVLcTyCepSuUVLNEyZrds3KWnQkd7ROBhLmL4ajKXcO116UxkFguw2ko7T1Mnldgn7lWARRAR7423XaxzP3EGhXeMYqoHui4UK7URN1kqLV5sLflXIo1dkKXBdgl8bL23j4T4Ske9cTom9kpG02KNX53QBk2UfhvogkAg/FPA+FPGMi5y47Sdj2UICv6oO5yvcpVm27fSpzxlcObvXizoqRcesx2hADqk9BC1khps2jwolXllcjhkDbkgMdOgmQvaU9iwLR6NooXXPD6i6o1rtCLiNhjM6R5CvamOWax1ufIISPOTQJKtKhmqcZdl/vn14mw94Xsc0f3+SNX+N/v/s2/znF+9fj20f5zOu6Xx68Pr0L2T4+cNbZYdAgueRRJ20/tcv9P9wIPHjk8aPfziQqMfnbxLm4+Oh+Xo+1Zj+/PO7l+Zvj9/FtNVDrA9vphO1Tmg/T1KAoSqzdWZKbtM8f2HwsN7/PC6cxXwd6AHp8PlE7+23/wbwG7oYdigAAA== -->
