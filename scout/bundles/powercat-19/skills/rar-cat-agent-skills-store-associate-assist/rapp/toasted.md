---
name: "rar-cat-agent-skills-store-associate-assist"
description: "The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/store_associate_assist", "rar_sha256": "0342fe0b14c32fdd74d9930b509437dab6515016f6cc6c2f37e0c4e3d401db5c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.10", "author": "Microsoft", "tags": ["retailer", "store_operations", "associate", "policy", "promotion", "product_compare"]}
---

Store Associate Assist — The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/store-associate-assist/
  Upstream author: Microsoft
  Upstream version: 1.0.9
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_associate_assist_agent.py` and embedded as the fenced Python below (sha256 0342fe0b14c32fdd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_associate_assist_agent.py` first:

```bash
python3 store_associate_assist_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 store_associate_assist_agent.py   # or on stdin
python3 store_associate_assist_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/store_associate_assist_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/store_associate_assist_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/store_associate_assist/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Store Associate Assist — The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/store-associate-assist/
  Upstream author: Microsoft
  Upstream version: 1.0.9
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/store_associate_assist',
    "version": '3.0.10',
    "display_name": 'Store Associate Assist',
    "description": "The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation.",
    "author": 'Microsoft',
    "tags": ['retailer', 'store_operations', 'associate', 'policy', 'promotion', 'product_compare'],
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
        "upstream_slug": 'store-associate-assist',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/store-associate-assist/',
        "upstream_version": '1.0.9',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '15c7d76494259488',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class StoreAssociateAssist(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StoreAssociateAssist'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(StoreAssociateAssist().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+15WZOjSJbuX9HES2UN2ckqlhxrs4sQIAkkECAQqmxLY9/3nbL+7+OKiFyqp2pmrtl9vIqHANz9O99Z/YD//uIMfVy1L59fzonXVl0V9i8fX/yg89qk7pOqBCNGHGycrqu8xOmDX7qNl/SBv3HKbgraTVVuejDexVW9CfOqaj9veicLuo2zaYage0JspqSPN11ftcHHTVvlAK30N35QO21fBGW/8aqyD+YeDAZ9mwQjWP3EdOo6TzzHBQvqClwtHzd1W/mD12+cHkx0h/4pB2B5Q9s+gcBwUT1FPqG6Kv+G9Lb8bWpVALng+TtUB4j0QVskZQLIek6eAzHPiYDL0JZPPf6obwue+K0TPp8BMzm58xT4CVgtmJ2izoPu5fNv//j4koDrl8+/v3g5sB2wov7Un/1mRnAB5IFFuVNGYLRegBtKcF8HbVi1BXjkB+Hm/e5DF+Thx82//3s2OW3U/fr5S7l5/315ef5pw5sb+srpnsQ8p3bcJE/65dOGzSdn6X7SpwO2K6NPbyt/IAEH/v059uFNyKco6D98eakAhVcNv7z8+lT+y0s7PK8/PVHqD79+yitglg+//sDpBjcNgI8AGGD96ev7/TssmPhjahJuvuoqz73LagMvqQMA/pN+z98b9Xe4d5N8fZv8oao/bv4c+anP3wHft2B2Ae6fwwIbgJUvn9IqKT+8y2irMSid0gs+/PpXsF4ceFkOnPi/wv3tDTgOHB9Y690kv358dd8/NtC7bt8x/1psDQLm/0YTMP2buO+G+ivsV8/+C3SelCBZvvnyT+H+bAH0981vf6nbf7fg4yb88rIP8mQEcQdS//Pm99cQ+e0X/8fDX/7xTwD9P8Lo1dB6rwhfC6dMQlCOvn797Zfu9fEv//jtl6EGURw4xdehzf8M88/s+irnDxZ8n/Xhj2uB/FuZldVUbr7n0Ob3qv639p+fNqaTJ/6P593nzc+Z+PxBm6cS34S+meCnbOwA15/s+OvLP0HFKYE2oKQ9h78VnM33irN5KzmbLwOGoMTm/xf1/0VRf3qZFUWNF1mD32/4i6HZn15N96odIPe2fYI6uwFFCdBKup9q7yZ5Y/otzL6UeeK2Trv8x9vMMAFWeJ/z5rqhBQQ0VnvFd0Ckta+4Sf9pcwQmdVpgScD+S/ktnoFaG5AU3dMjeeVlYHlffRf4HP3GNHa6+Hn/o7YBa3hV+zSC/6UEA4MLDLoJg8B3HS8DrACE/y1eyqoMNlW4meLEi/+g1Qagt8sT/xk3CTA+iPlX010qoGYZbULgwR/Tk+de9OYowDYO2uDTxoqdfgPKT7dxA7ChPOcAK/zyCrUpAmBjQPG7hbvYqd/IVG32jaCziQJgLyf/2QHvY28jT+e+UnmyB6CO7/TAlBPwQekH85tjv9N8dxXgWgBHvAfvH7z9rurm57z7jy/lK0Unetr8NRry/DXaf9hm8wzNtxgHxSTrNnFVBO/xAwLhtTp9eiswbxXsO5fPG441Nuwrtp4led5tPhTf+rbXcnD7o1M+b+K+r7vPMPx92qcIJO7gfkoq2HP6v70S/Vv3CgZ/+/fM6r99rw7PK5BH8B/w30zxefO9bfzD6HtIft6gn5BPzHNITrzgGXPvv8+boQSTkjABTvnw0/W7x149EvgfNyWoHO0zYJ7R2cWB/1p6teCHSwGTqnDe03zjLpu33rWDv0356kRRG0TPyV9f1e0+1QsI5OANGxj9S/nd7e854cWgLwu6j8AdP+Xq02VPJ775CPi2LKt+04Ghsgey/ef+FAXPXjB/qtsFL5/LIc8/vpROEfx1DwhqFxgHUdE9G0aQGqDK90nweve94j9v/tiXvyYNyHa/+vzMHVBIwe78cfN9o/24+db6vHan5QC6yt+em/xTJJgK/n2f+73pd4MX0Lz2S/3k+9YpPveW9z3/r0k86/ryXwpgXz1F/wsagGuDZkhArXsS+qHhD8HVm7R/vhLt3xri31++5ey7lZ5T3kiA5Phb51VDD4N4AwLB/Zunwdj/+a9R/vTC1+/h/dX55ofnMlBbsC0J1iE4gYUB4qKEh2Oh71OEzzA44m4RhsAp33HJLbpFUDIkPY/0sBCnAsQjAtwnENR3tx7AewuTr2B3KpInFcwntjTFYD4aBh7p0jSC+Ajl4oiPkh6D4Jjr+Jgb/LQ0A3nwrt+bPk/j1WCnC9rxab3fX97V/P3FJQkw80B0R/btx8EQ6sC4nM71ATog9LyDmd25ObB9oHg2RmHreCIpazWx/HEqqGQQdvaezS7zMebYx+TKD70gl0zNuPCcMfhdZVmNvV1ksDk2mZcPjXC9nxnVQFISgstBOBADA0NLD83KfTvb1iS1hdmX2+xCN8fea7JJge3UjseHSJUVSBpMRKRxX8Oyt/RLKsVeuSU7N3CPg19nWoiQPDxl94QRxiFBGumGFTvSFbe5nkG8fNOsWcqvfgLqBg+3qd2TOH/NPIPM6wAV9aU45471uDLrIQtjfV7aQ0QidgsLA5cKp5LHhUtGQuO2YW73EoXbkrgGZt0Zl5X2VLNAct4qlk4OglW8woFwdhUVHzHMC9bUntZhFuqjjR+5qb+s/LaxqhI+Pe7KfCmdu4zH0NXm3KpHQsqR3drwTak/CsbZz6Hbw9G0svCvK7xkiwjz985uL7v2CCWeMXJlL0JbNBEdPp+LxMZoY3xcOl9x5uQCS9O8FeayE9lj1sE3WZVpengUK04dwS4v3mnIJiGncEUh70a74E5aF5jq0kd5SpTSaETtrMJKlVv9cl6rWA5Idb8uXQxp270GJSie0y1iLrqD2clwme7j0jXR+VIQ6V7tzdOBUsOFVfRtpg7Y1PDc7Y6jEAP0snzN5yKBbEZp7pSdHwv8PYbvClbVj7xvPFubF6E75I8t74j9RZaVHfOonN47nU1MhIKaDy42pRhScw+hYJRDIu4EnNJSYZEue9o83vk9A+lKEVKy+UD3daKXKAVnRizy9v106OdD3itwxWNEAcOwOR4E7HJ78GviSqz4CM9TmysFj2pJaVrCoRrcw9RyYQ21J+7ERReMPs3RFlmE0xjvjWN8y7tUl/3lcD5nfRV7Yw08OHaXLqtyehGuertysazuanW2crk/NuzjZO+F2cx7ZycrenvKBGLU0UrXTnnSLNZWcqjKu1kkJG0FzIqSk0k2+KkTyD7H7pTEkoJc31VHwwNYzBj94MB1Yeg2f1G4m8Z5Iaxetk4/rj0EQVlDQwPVb0OGd/dpIKK6LC0cbZa22l54JX9IRCp4TYWFEmkW5lxUD5e4nNlrisBlgRctF7e2a+We2+js2drTOmsnV6vQt8G0Jec4LuKg2nc3rCdYs9Op7a7asmimnm6nSBSZg4z1jD+xppKPhRL4q3Kmq9uschkiAjy6RZ2pNmO5cKhke3rIHFtd5luu5M5sV7RePy7qIyV22aiHD4GjJS1hsIcsj9wwjeMstJCCTOK+EwZ5R1WKLzq9wR+maMtyudiKmkWJ0blPmeR6ZWlsb1/ETnEMcyKNa80sZCuwaRT7jwVNb8SIi+pyCnpWzy5Oebaxffm4nVF5i6fFcvNgapfWA+f0fnNwaHL1Ku5cniyKIwONnJxqvkc1Fj601dkR52OSne/IqZRcArcFYaynyVJ2aFTwmW0QVQVfqvY8e08XSd7JpGe+amczscjz+e4Y6R5iUAQ/nDhU9G8cCsLTtQ+tZZ/3j9Ui+u5KSfQq9NTdZrIuDEtlSsVQA0RXLbH0qRvhguiaeU5Qs9yLg2o98LMGZYIRRlfSmSqVQ8Q5U6KC0/FyOubXqm8F9SEfHG57qUxHUtDsclUsCBmlw66tIqfpAiq967odFBHtXtVQ0HuYdxzJXK9L5i/8WiqQbUmyyXsRGmxn/1hz9QJFLn28H9W86yh+a0o0f/B2lBEhy9WetYNlOleyPROX7dTkVEn7Lugp0hp1yOwBl8YNNcLJTEN46cKab26YO4d5Jh8il3m0GjKXSjKN9MgidMVS9/bONdf00WfNGW2IedgLjJcmR0KTywoRdLW87dh1vR/PqtHZIk4TeJgbozHCO7KAGbV7yOGUJLt4e4MixglA3IOqMS9VAQm9c7qVO/7M3WkshO9dF0rT3ZDFO5SOmndReBaro+RhCg55KInd7d7vudk76aR5TWHkiB8088gc4XNxzwuryfg7ZiBRWJ/OQ6/LBa5nhjyIgbdWyeAuk2xdY2ht8tuOWQ7J4JW6aGT5cIwz0V8FK+9qgztH1jliOSpWLl4cHgf2gZViurI0FZBZr+6V1YeaIDWbE8RXEKiyJoXS9ziS9tVZHPOdfpmsG9N3jis3cXK9ELAa5SdoYbqLaR+4hxCB7aP1Do+rAcUVikZqs2O9kTzcHtDBCgrqgQ53lV9GhID0FaZWhAa1VDfuOAyRFgMR0z1AMeHEszbbS0ltrSp/u7AEniW3nSqiSOcEJ63E5pVl+cuFmpJdcw5G9i5YDhdfnaOkx1cv5I52Ex5c0TTUdtLKdKeVdWgj4bElMypYsGU4N0b6CA+HoJWr/PqQusJszZOZ7LLgfMQeiTNk152HMeEq0YiAlxXb06zAUskNTQNndyC3mcuWolmxpxBOIyab+GiS2fJiFcf74TQP/tleYFGWvPPkzQzP6rY6+Jpx2tKKheyifO92/c4K+UJVOJ6DDFKrtXvItvbChRTum4ec1If+Zgh2lqpb25No+u41KCadzFyP44q8rJfHtAtPPRZz2GLxHeycY95G2ckxw3mB20RLr5lMRJ4oJAkTXfsYJohWE4SM78Zy1ze34VxrwxCa9LBWlorPRhKJlRRetMcAuUXoLylvp6gQ7GCJfnjSMDb1kB61wbr28kIG6n1RSmM/0eY6yBcLltbjZDSkA18f3RDo3H5bLLt9pdyPWdtoyPYUMsf+mERWfV4NMT+NVw8XDqwVc7Lo3ZxBHPFaW9BlWqKs39spF0fLyT5ihF7JO9pCRYvXTyfZzZo2kZxdmGvuNu6OJm/U+2pyxOu2Rzj8GsmBZziu1F6SOId2ecO5IS3xJ3diO5h386Na4dpjFjhBq26Q1mq2JaOHyVI9JTVFl1+xOL+NmAddWV3oTlKSQphKZKnkK6Rss6d6JVP96h94aUk1G0+W8XgSDjeyPShtXapai67+Okh0ZxrilUcdPhAc3bedrbEGSL1QmZNb4dY5nW7Ydj+dJJ4rnQNlaaAJEJlt0p6squOUbWPgZ0Q9N/zURK51dFFrvy8zyTTIrtIhcsQTCI0eBH7fq2S6ZgQXWmLJFZYJu49SwvhbGaiT2cPX5CruxS26c4eUSPWVN8h9ZTaCfZQ0y8swJEPgmt77KuxV/vrI+jK87PQe65Z6okAkJVCO5/1acKyzUMjQEccwSq8VVwcEYRf782AFO/lcrLL1QKLm7tfOhaGdMiZWptK3yLlDFGeCqtYNdqyjefkFSRj/Qe9SH5t0vEHcZLtVD21NM9h0yMp7OvUC5RElZmBudpgH15pPEnlj4Pty4jkB8YX96eAuCWlDacquWxLhlXtkgW2p8S7BPrfrzkNnKDPHY0JliIC4jlCLSH64ws05yhUi6P0d7japc9WUgWQo+FZQDtUOY74iD/xB5j7Fo+0IqWdisUeymKbGZSZt0E5HmckzQtXIHVLR554gbviM66Wh4P39SgXMJTEq73Fbjikk07vIKaqjzaWG4pqgPrIV/Uh2DHneXcNJkUrQULAP/pDBNquGoBx5Qnq1yN1AXUIV4vesGVd0edND7C7OSIRleiBSKYVm2LlRUgKH8opBrbosxmC3XYdJHS8Sdj7COrFznJ1Vbffq7J5l/HqgzUtzrIqKTsJp1o3OezC4Zz60vjvV9uLR08jOGk9W/hXf6zcDks+BsaY66qdqqS1bzHV3lAhfAz9hefa0cpW1De+jYnnRTNanmLrSTTcxcBG78YpLziGteoqL9wi8ykxLcTCVNt1pFRZ5IDQiXfuxwa4qeiMeVkEjTcTLKKvH5DqKD6+dByHBU+++v4/zNb1CSmt7rQMv+rhN4UDBeLCn3fT20LEznxkoAV46CdIfldSCHonL5SR129mYGQnW1K7dKqIMJSeYkg6liHLUQlfyzb9QEnWgQkmmhLPOHiCkw4J4GmcdF5l9ZRETQdn6XWNJ5NZFsWrIuK4tsqHz0VGcW5b2NeikkKf9HZQ6OkNu+uSJZygLIXQXoZFW8TOEX6rFp8GrRAd6UUqb9ltkt7Ns726qDtPsfLg9EQwE6YZ0bL0daRtJUZREd2771Rc9jVe4/TkvKgvVM6KwLoZh+7wq+A5cmjuUCUpjt4chJZ3V5hymwPd3ztVof0EsIqFmP9s6UvAQ46oXlCVxbfKa6s3RiIUAX8fRKD1zBhu/XzAzuq1wZz4erw94GS40Z9zcxWWOq+lDeyO5+SOR1nTgJDR+wi8iQftDMlUC7BTpFfYNQ4nRcIeAimRvS1ZC2lsyoVy7xTxiGAg+GC/L8Qwsxh0XPcavo2ymGgsSFDbK63BPtS7O+HTRpXNQBAM6sNs0GOL7wLP0kfLO9WH/gC4SSu2N01i3d3XWSM9kmDERtvSghIcbPDgxrqVbkljW3cEnxo53MgmHjwg/5PUkOwHlDjAJXigfPSpod4bCmdONLbION0DHDrou92oYkWMfxJbKAhr2rxEqoOkuutytzo8qtlmJUFFJ98J6CRLMFWj7ztUFVkpBLZzI14SmeGQsYjb8xaUE1wtiabeUTG0yZHEmakgV8GiPkOY+8CWoyLksWMGb5VkmlVLTOeWino9WoOC0ZVuJfdzi1s2NcniHJXXs+Kp3TI36CreY3HoKUaKOczBk1xUOMcXyY3+7FLlvqydYGqikZVClr/fjtAvoql7pWxTXp/6OKYQCNZxxOMs2gcuZNpaGsVRw5kJDmUJSX+OSvFrmDmP6A+4LkC3O9XKQRvxW+KyfxvJeScoQp/yo0UGTqWYNdTZdXCnh82ieSTYYjWnpD7RmLsXhJj5JnePcEXcTfWDrftvkd20/be87Zra2oqzgCNNkXXe52X2xXbJxwQfQvEBQZNQHQ5cFGDf2l911QS8WJzPIg/CRMYvDs6BgxoK2XAdnpS4c6KHgb6bjXEaZyO/osIRhtIS6H0nSgoonNW1EJF5P4WAx61IuyrhtczsMApBvc0gaF3JUQn55rFNe81ATL0cu8PZWtOpo10nLOcRhmoSP/OAEuasdjNW/ejVKKhbom/t+G+gUpiRK1i97H/dVNwWdw4T3W0oiVKHv0FlduotM9+IpsE8poDdXzDCLx14vxUNs1lzsNGmb3SBUCWFNzU0XFUqeuHo5iZuq1pPNudUh6346hXUbM5h+km/HfeoVXkQS7dbJ5susqbo0GqIKylIm1IE9s49LOuVsWYkHrKZOEiSpy8Q+9tfSE2WbOvSDnEfWzk2zitrjodkYJHzCxdIyqH533TMCiJ/D/ow8ZjvYkcm5heVFgYpDTMJcO2G4XQV9d9/yDJEyMiJKdz2clbmCCzqGGwq/m9qZFTw+FOnjsfTCcx0pWZnCA1O6/ZXvsLh3o3YZ4St9QUIiW/IYCo/dQt2de7DiA3eYgkPSHWSYuLQ+8nDsB23B61FEt5gSJCqeCIiHrALDYp7Y0kjiPaiecNE2rEv5zt1X2Dx2EavUuNrg7u7i7XhjQg2TuwnGQKr3eLkxoThMRP9QjoToaPRYnTDOKuQkeqgyXYHXJZ1SIkhSaEtOh+vlQM8YH2ynMA1ojGVl1bnh5VziRtUdHg9ikCLmqPRlug+IPJDiTI3usRAxknNqbDcyEcrfVZ6/3lUJh+BSjW7Ivp4EyxtrQgoZvjDdrRc04ezDdzFaQy0jEzHOXJLbBlkG7WF23zXXBLxSXFn25ePL83Tg/Rv/n39dfvsc/alent92/599Yn77GvztPO/1637g+J9fZX3+n4j84+NL6yWAxts38y4fovdPzf/6xfxvf34g9Fy0dH1QfH0/6/122tE7UfdGpneAYdrnxFcyP46vwaPvcM/jiNez3JdXbd4Oe9+un4e5X99Pd5+E38+VAE/8E/IJRV7++Z/cAAebwiQAAA== -->
