---
name: "rar-cat-agent-skills-store-associate-assist"
description: "Points to \"Store Associate Assist\" in \"CAT Agent Skills\" and doesn't do it itself: The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/store_associate_assist", "rar_sha256": "1553adbc2573769919a48e0c6d4983d1f89b8354ad5ad7db1be48be21c6bff6d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.11", "author": "Microsoft", "tags": ["retailer", "store_operations", "associate", "policy", "promotion", "product_compare"]}
---

Store Associate Assist — Points to "Store Associate Assist" in "CAT Agent Skills" and doesn't do it itself: The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_associate_assist_agent.py` and embedded as the fenced Python below (sha256 1553adbc25737699…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_associate_assist_agent.py` first:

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
Store Associate Assist — Points to "Store Associate Assist" in "CAT Agent Skills" and doesn't do it itself: The associate's cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.0.11',
    "display_name": 'Store Associate Assist',
    "description": 'Points to "Store Associate Assist" in "CAT Agent Skills" and doesn\'t do it itself: The associate\'s cited answer on the shop floor: takes a question with store, role and department context, retrieves the applicable policy, product attributes and current promotion, resolves the policy and compares products deterministically, and returns a cited answer or a drafted escalation.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(StoreAssociateAssist().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
