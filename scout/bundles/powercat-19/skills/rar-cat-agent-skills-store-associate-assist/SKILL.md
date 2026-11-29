---
name: "rar-cat-agent-skills-store-associate-assist"
description: "The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/store_associate_assist", "rar_sha256": "9060e24fd8ccb773cb27d458f7eedd84f5df9f7ccbeec95ac277f63daaa5a642", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.9", "author": "Microsoft", "tags": ["retailer", "store_operations", "associate", "policy", "promotion", "product_compare"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#store-associate-assist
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_associate_assist_agent.py` and embedded as the fenced Python below (sha256 9060e24fd8ccb773…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_associate_assist_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#store-associate-assist
  Upstream author: Microsoft
  Upstream version: 1.0.9
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/store_associate_assist',
    "version": '3.0.9',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#store-associate-assist',
        "upstream_version": '1.0.9',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'bcd3a15d88b4cce3',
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
