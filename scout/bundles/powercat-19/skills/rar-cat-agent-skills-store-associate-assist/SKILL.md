---
name: "rar-cat-agent-skills-store-associate-assist"
description: "The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/store_associate_assist", "rar_sha256": "0342fe0b14c32fdd74d9930b509437dab6515016f6cc6c2f37e0c4e3d401db5c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.10", "author": "Microsoft", "tags": ["retailer", "store_operations", "associate", "policy", "promotion", "product_compare"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/store_associate_assist`. The original RAPP
agent is preserved byte-for-byte in `store_associate_assist_agent.py` and in the RCI capsule.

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

<!-- rci-capsule:v1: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 -->
