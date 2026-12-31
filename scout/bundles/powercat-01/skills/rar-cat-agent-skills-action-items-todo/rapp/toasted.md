---
name: "rar-cat-agent-skills-action-items-todo"
description: "Points to \"Action Items to To Do\" in \"CAT Agent Skills\" and doesn't do it itself: Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/action_items_todo", "rar_sha256": "dc813b5df959579487709562c7cf1b72d2b39521af21d5fb2f1082e075afc6b2", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Matteo Pagani", "tags": ["productivity", "automation", "tasks", "teams", "email", "meetings", "microsoft_365", "action_items"]}
---

Action Items to To Do — Points to "Action Items to To Do" in "CAT Agent Skills" and doesn't do it itself: Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/action-items-todo/
  Upstream author: Matteo Pagani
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `action_items_todo_agent.py` and embedded as the fenced Python below (sha256 dc813b5df9595794…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `action_items_todo_agent.py` first:

```bash
python3 action_items_todo_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 action_items_todo_agent.py   # or on stdin
python3 action_items_todo_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/action_items_todo_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/action_items_todo_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/action_items_todo/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Action Items to To Do — Points to "Action Items to To Do" in "CAT Agent Skills" and doesn't do it itself: Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/action-items-todo/
  Upstream author: Matteo Pagani
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/action_items_todo',
    "version": '3.0.4',
    "display_name": 'Action Items to To Do',
    "description": 'Points to "Action Items to To Do" in "CAT Agent Skills" and doesn\'t do it itself: Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link.',
    "author": 'Matteo Pagani',
    "tags": ['productivity', 'automation', 'tasks', 'teams', 'email', 'meetings', 'microsoft_365', 'action_items'],
    "category": 'productivity',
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
        "upstream_slug": 'action-items-todo',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/action-items-todo/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2213620b4b3550ec',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ActionItemsTodo(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ActionItemsTodo'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(ActionItemsTodo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16abObyLblX1GfL+V6uMw8+cWNaBCDkEBIgBBSucLBPM+DgIr73zt1zrFddW/Ve90d/bGxI4Acdu5h7ZUb5fn9xR2HpO5ePr9o7jCE9ebkxm6Vvnx8CcLe79JmSOsK9J7qtBr6zVBvvrxw/rNxowxh+dpi1Ruh/vKySSvQueWsDReH1bAx87QoetDuVsEmqMO++mkA9006gP99WESfN1d38JOw3yz12G2s0AXy/MQd+o+bMgyHtIo3Q+dWb3qAxqcgfRyKus43pZsWm6juNkMCxvWbJqybIty4/jC6RbFs3D4Pg6fgp4ZB/TY5SguwWuj6yaauwOB+42601O/qvo6GNzs2A5i5eaRDAvqCMdwE7hB+3DRdWnfpsLzJ6YG+frgp0ir/BFwVzm4JFu9fPv/628eXFDy/fP79xS/cHjS9u+vVW1Yd1GB84VYx6GgW4PoKvDdhBywpQVMQRpv3tw9PF33c/Md/5A+3i/ufP3+pNu/Xl5fnP2OsgPEhsM/tB2Cr7zaulxZAyU8brni4S7/pwmHsqqeV/dABN316m/lDUt1s/vHs+/C2yKc4HD58eamBCu5T6S8vP2+Ai7+8dOPz+dNTSvPh509F/Qi7Dz//kNOPXhb6w1MY0PrT1/f3d7Fg4I+habT5ap7E7ftaXeinTQiE/8G+5/Wm+ru4d5d8fRv8oW4+bv5a8tOefwB938DrAbl/LRb4AMx8+ZQBWH94X6Orp7ByKz/88PPfiQVg9fMi7Yf/A7l9GldN3Q8fft5Am1/f2pLQDYAD373088fXiP4G+t+6vy/z95o0AEP/t0q82wskfNPguzv/brnX+P/LagD9IJm+R/x/c4W/kgH9Y/Pr33rgv5rwcRN9eRHCIp0AYL0i/Lz5/RVbv/4U/Gj86bd/AtH/rRjzNaefEr6WgAGjsB++fv31p7dU/+m3X38aGwB/wFFfx674K5l/5f3Xdf7k1PdRH/48F6x/qfKqflSb78m3+b1u/kf3z08b2y3S4Ed7/3nzxxR+XtDmacS3Rd9c8Ic0BiT82x/8+PPLPwFLVcCa8ZWafpDUv3D65suIISix+f/k/3fk/4wsJ8uGKHOWKGzEo2XcPm0swMp+XQ1PR7ztr2DyN337PxD1Brw9KfwbtL5URep1brf859vIp8rfxryFa+yAYQZnvMp3Abq6V7np8AmEBEjuuhQY6X6pvmEY6LwBidA/g1bU/tMvwCffFnz2ftM0cfvk+f6DCAFY/boLnlZ/qUDH6BWpv4nCMPBcPwdaARHBN5BUT6fW0eaRpMDDf7RqA6R3y1M+cPwz/BuA81fXWd+N/ANEnlOz2ns1qPmOvGcrEFY8Y/ceh+cO19dgftcDVAFxITAUBL/qwe70aXOsX9Gxibq6/KFL+twVgYnB6ANXJGEHUv7NvWHTP+HpBgFwYBd+qQCQQQK9rtj/iF6fuM2boXWXbz68xRdQeAko/W2tp7gyHFwAHnfzAAGsgnD+9EYC5jfwvIZ583nzrymz+VB+w+Rryl7+7MTPm2QYmv4zDH8f9ikGeB29T2kN++7wi/sU9kv/Kgx+v7mvSftL+kzaXwZQhMB/Ev1mw+fNn0rAP414R9DnDfoJ+YQ8u9TUD58Qeb8+b8YKDEqjFHj1wx+e39Hx6oMw+Lh5DdIzBE8w9UkYvLKjEb45+1nHAG3qEvCW/5rK3rJ5pwD425Cvbhx3Yfwc/PXV2v5TswDchW+ygfu/VN/j/Q5hwCwgnoBG+voPqfWE0ROP7yntu1VVD5sedFUDWDt4biFx+Czxiqe5ffjyuRqL4uNL5ZbhX5Z2jduBrgG461kCApwBDh7S8PXNHYP06bPn85+ra/31wS0+ba5J/YR58ArFd9+96ht0QJkndmOwK4bdxw3QMX7yFDDhAWjzqfzGe9JaP5Zh8NR5WJqnkm+l35Pzv28I/67B9SnilSw/b8BmDzgPbN4fN9/34Y+bbyXVa8FbjaBa/fVZFjxtBkPB7fvY7x8PXvjy21+o8V4S/L0S7+n5luauV4/Dq4l/YROQ1oXtmAJWfOrzw8Af69Zvi/3zVc/hrc7+/eVbfr5H6TnkTQeQlr/0PlgSBlAHC4L3N5CBvv/5b/n1llhfXxPr6/AGgecMQBIYST0Lep9BcY8MIpZkSZolGJpGWJLCfNqPUI/GAszDWRJD3QhDAzLysAhFGCxEaNKNfMrDgLw3cH7167JMn1qwCBbRDOr6EREgEcLgEYa5hE+QSEiTFMUA9Pi4FwQ/puYg+95NezPl6bemC/uwm56OA9B8s/D3F48iwMgd0Svc27WFIdv1nJM3JztoLdjZsKizt63O/X1Akpb2Djtyf7qfRDkfh4Y6Pq48R6R1wu12ezzXDAP1yxO1hXsVKtfw4Z85Udpb6W2NIonweIWgdXxY6NNJndI9dPThiDEiJqIJUrRuR5W6DF2To1RutKtpcRO783IbURyNFpfWIap28PWJ6Kyt497d/VEPuz060naWw1LV8AJMBNFWBdloXAu7vlySntk1hVoGnH27O4q9NxVUJMVCZpuJlFu0RqWdfrGwoR2Hu7W9SuVN9g1WruspuFvlqHJGPTujZXJl1h32mGjNI3tqUKwI8ezh7FiFuQRBuc8oP8oQ3byN6ODbvT46kos5Pb0LTtEUNcEWy9YDKdXt2Rg99TxLs2pZ01zR2aW0ErcM9AlycoG7+y1mkEEyh41zj1RNsq2d4UjiNb/c79XlAjPNUZ7mgJa1lW+XqvZSi6lDxMkrTLzXqXVxycwziutCKURg01I3rlmMrNnxVqtqrqw2HcEzRDVUGCXSjq1jeEdLzmqZBw/sT8atOa7aoTW2OBEUST/fRRMmU3lB2l0biHOFH+YRsqRd4qWssApXZ0/ekCuTtevNlI+PCn90Zn3KsERQq9pJV/ghIXakTEfWEIndTd8VeJi6parXWMxtWfOkp4Mmabws3vgqOmHO3ZWG8qokkyEygpn47VGQ06pARWgQD854y+x7cipSQ85MaVUb+zRBOk5k0KGTeLIx0lmUE4irrZSHOm0nnIjbFYGS1Tyu1Ale6YVT4l6cSwRj9p5mOM2jYS7tPoJxwsLl9NLXe4cbKOnh9PA+2t2hww3e8jp2ZngkmxLn4BMmb6RCBR1XyeNSP5MZ1Vjhe6kpyrJ9xLzTqEYTpXLPZ5mop3itxAVls43WXnrOIuvkZF0KvyITUUjbs6AKlHnlbsdJnkSTTJYqyu68Mcl3JDunyoQUWXeb3avDmukSSUdXUVlyb6apucTqsG2QtgrGKZf12DNJuYCuF0LmZ5gNHBpFmaCiUWhvk3AIe1C3SNXtMC8m6ipmzhEnu2nS9SgbnqFpdCt75Bm6X+V+nvLd9dYgKDtVtLPnTXobz7qIWPVVucM7jneLu7pX3LXm487WfY2vYyRQbI6DqTSdcmmXq8sFwWILa+kwGZvQd1uxirYUNt55utBMG+12xnY/03HYVRoCtpBGXK4XZ90fzwc74ZRsj+mtdG1u277H1kWLr1d2fwRaeEnU6nW0X8fOAmOF3TSHapTngHU6ocDSTFjLzmAHwV44krZ5Vb8IqXEcI+Oyn73wcEYO/XDsekmToMc2HfLsIAvB3eTQg3+9ibO0PxpcaR4G/hEHrY1BZBmszIM6DI+k8Agx7iRnRgGlQSWmlLnnmpoo6KIniVMu+EQ7y7mtjjNA1inY8XJmGVfpRq2wzw6UDi2dvTqx94Dx68Tj84nHSX07KUHVnOZTZBzvB8PYqjEgVkYU1zMswWJG85ULW1dpf4YEZr2E91tOkWa5O10g8cE/LqFj77z98WoQ24Rai74gtF08VbfLIOXacbgVXCEkIH+mxMdRV71IzcgKS5y49KEMa7ugpuauaeWDbSV4ePA3NZfm/eNmn7N0SR6HE8lQreKKk/YY97bn7UHajrkqW4ooJK56qJjrFpa2OEfXsyLydomkh2rVQIYGB/9hWceVPR0bBecRqE7OR9g8hctkXTQ2IwfWQfeCLUkl4hSglpgOiGNiPqpCSfWADRwmNcKxK9WwiHubADxfEc8xMv/EM1SnCo3kno97bH9L3O5AGdPgTbFwvWmQKdRNFHElcRvQRwp4LiLuJlaIj0oYWcRkFm4sBsq4hOiAw4/wti0Y59hc85DbEktUrhMFFwJ2OSDd9QwBhji1jMCx5/EcuOl+EFCC6w/4tiJ8A2yGXMcgOSyaZ5yuI1DjP0p1L15SzIP5HRPXQjAsN8GZ8dDxfYZUEqV3hlrsAUt1yVgEWKnv6kUT7d1jj3hbN6fzHlmWRGtEzrzwpuNTM0/JzILsqodRm/4J1Qr8sIxQdFXRA3UM15JwePh2t2PcARl67kZr6eFtPXq3tPXUy3x1mm1+ulmjE6HWkKE3rmpwV+HOMY6ul4tbe2wi6sQ6Xb1tTZe7olzi1bpDSE0U4snBKco7naqVvMOVR9IqeO6z25ZeurjZESIsnLjMx5qaPdd7mc4PsUTE6BwfNCIl1iQ7QQnPX5WiKfOiZQ4zdm1aS+HZhg+SuIcDs5Yvt17f7zWo5aVL64loPnM8TrkQ5eJKnR1OKEqEAfGY7LtUHrZyNeSzuXdd4nE04kNOZklE1sRYnhsMGifGN8bt7jS5JgWxkzG6F7HnVKsYuTRKsnjNH7HZEbhB2o0pLQzbFCZGTEaKX+JYzT2wARNh76rlISK0oeG4uzRu2+sA7ZXRN24aKSL9FnifM5JCrNc2M7uVVJ0rwT36xS4Yltn2QeWnNnbgd5kk0cZsQMDjuWxaZTIeA2xqhAXZu+fLQY0wPKK10jbZVrbSSzofOiU/irc8bACudyrC1VMlsHU+7hN7HCNf67P6csIfVsrJl+awJ9agv+Yjxu8Os9Cas7nNjJRkSn2wGr9ogvaG6XF1qySKmboiDLdXHj5VjOwW0H53uESWv5umS4DcpYCEqXNpHKOmLO3EsnM7cBxDbguID6TL5Ti75SVr9EWgJTWTtYfme1TaNuuuPgtoA4q7TDA52aXV0HjM2eU03NVWanVUtve17+iWYRarW57uiPBY84YyJFLW1YJv0GYRnMPJ0fJhm0+623qtkTVJX7cKdFCm/BhA13K5xKbDbbXTfREQ1ZIQdKzXa87zItdu+WlbgWpAWO7J42JxiqlEYzowhX3Y3wWdWSxG2Ptmaezu9Wojc6m3Xj8fL06aFi5CJBZzb5FrKSFxLYLEsGQsN+pq9VfD7ChZHq9n275IxlbGfMyx9jMnNeXgy7wZYmfU3Y/Ho9n3TT7FCMthPnft1vGBBxpzUHqJh69HbTmIJemlMrXKqIiapra7FftTLE8kf0dEarC5ITW70lGyygq0MXqA72hh3mHx3tElb7+D+v2ZPlpEJOjU6ojdbSui7EgZ8rGXD9cbq6gH3dW3EYH4qKmsvcIvQxQ1QmCftgGn3/e6M5/yLX+JltwWD8JZ2KmyREFlTMAnkZlWF3dRf6zIKz4KWnTYW0zTdDQvtFcDa7xmbvfSJdW0Q2HwCleIon0w9TTSAYPW1WG+ndRCVzhE6w+tiPAAjyJfXZrCEi25a6SGrRZQMLaUnIgMsip2l6gG7+le326JvRcYNEIvO6sZdrDE3TKhQ7qeNlBQVCdjzuXdgqPH0/kRR4t8vpj2sbUjgy4z9OL20qSBFClurlyamGFh4/zQxi7FAr3V5p3B4NK81Fk9dH4560HbWDshQLwuXc+lKZxOyii7bb8suj4pXtRfx/vlDvMi0+yLqyMyOz2auP29h7wwS+nE2ffHsXSdNSNjCS2Rgq8kYkuW1AC213OaUtbNC8QYRfhLj878fMLP8imzXMnioyIQoNCMzvOlCBx0LRKBQFloPucN580sscW2CbFeFRyUWeuOX9qwC4eyyNDSu/ZmNGANHvRsp1b0fVrpRh+MTl1v+jFk10JWueqsmVjqDFDl53s2xdSKv59YyeEC5HigTu1VCulImHsKOJi8sj5hm4pLyR1OB4eM0wpxLcv5dACfex6BNyIqJno9OqFXkSPfnWuW09sH1Przlg4XK2SdjGdJcc8SLcp5Hfiun8nhMd3FftgRNGdDW4LCIOC+KmspFFJjozqvJwh2LSEyAS1LGruqFGwUTSKPoBIeG8M7ZFD2OLDSbd4SxyW2yux+3jF6hIi0eL75noPYd9Pm+IbAfIYXVGPmyKavDV7XQYlUanOL75DGpv3Oq24pahzBd2jAbklMO0xHX0dPZORMB9EnFqYhR+qstVPM0rk5EDQd1DwV9YGkIprD1mE8Qkzb8mSK7ulI8VWy98DGMswinizIUSYbaS+Cb9A1vOP4aeExdDu6a9cVNXbrnXryjGm0a3g9T6QJdzs81LRtU/uCvr2b2wMN8EoT+xnF72NkafHZvxzu1wVnDhw1RbvMH0S/YBj3PDejFdU7Gl0Dqlgdzad9NWYhKztNhyoL9VFpdUEgZsZhl4gdXGJIetwwDA5QuZXdVdsQaEC9+gI2UblZa0VVK7O+VGL1qKZbt2ipFeJNh2WGfApph1AawA1z4FMTQHTfSRFgtizpelRaLUMxDrtONWlTv9buo0XhDKLXxFvqgjbXwTwTadM8vEwzUG8a+2pkqtwenOa+OEcsFTt0umcFhC8Y9LAuW44dFPZ0nkoii9KIvyj+rVfuyaBkuXLVDMYPT7N4gA32pqZrLTPHBZmmcxY7zWQvyCP3yvaakSflfNMNq1ox7pLeIM943PaQjHMaYSYEIMkloQ/ao9W38pa6XFnoQDLMaDXIymn42T+QGNhxzrDvoEZVM4Oxx1xfk/QYs8uCuUgcffYUZ3RnOEe4zk9kaW5bi8P0G9mRzL6HUYjAo50/kqOCsZWry6TQ2rG32oVw7aEzC0/9jTpkwnA/xQIk8NShXR+Cj41CCO3JqV4hvfHGiLcjfmEXynHmne7W8LBPcxbUiq5gei0/t2vaeQedPfVJux8OuHp3bw9ujBZ/AMkyDblFFg6/DShH97Cmsmw949I44haYX6iTm+4yJtzyxjHHUXvC7UZIEAg/J2xAZ7QTJT3dzhCxY7X7CgKne/luRiicvQ4Cu46wR4FPnYmZ4vNVyOUBbqeQQu3mDjuMbplO1xhbizErVz33N9ZkrzID7QRQ1p71retfYcT3/dVKHfzI9g3m5uqcVfTlxg4tsfXyIGwoh7QGBUmO6DwIlyLJ0MyPquAsXMpWQJT94KpkCT76dqFn0Ewbniel5e382t3GM2u4vUN2o9airagAni7btetv63IiGCeMNaG0IukcDe25cTB6V0fFySaJw/lMJmwsJCgOp4/txfH1o4ZXiNHB5AEarYt/YpRaIINth/FZCFOGG9zhfTf4hwCP4tZGKJ1NG+3ewS4Epw4qwubBixiAt4SIl+xyj0d0qv01auZgZZnRuEKen9kKuYWX8ZpABZI+CsUKne2VnXYgHyFtuiGGitbKoh7razWS1EyEbKiptv1QoTAbeDSzXZh2QipA4uZWzWSo3wB5aXo/uPFdG48zzngxKUqRKxynk4t68Tnyk4TO7YY5teRe7S6rsI+jxlc0dSDKB6gEtiGDp0bEIBxrXBiSs+MUDvJ9A7G5DAsiOhRYcy329P4k6jqplxfTRRArtGYdnvw8i+I1MjzFtl25kzWWkpF4PUy4Ak13ixYGvKExFcnSUmUK2rgfI4K+CUrViXLPLvXO79V7zFFrL7f8MDkJQ0FbYbXyhmVEpJ7mKxKTu/WW0zxEj/crk1p3aZ9EuVy1aASxWAsJN+fURAdIXe4eGhhMx15htV6FddtfYVaeZ8pEkjmpEe98c9v8TpyCRdtGcq7bYWBL1Y44+0WLE7oxLI8jfWWuzl6J7nA8XK97YUJU897feZT0FmyfdekS5uhV1MLc4mvV8o2FW7ydoPCC0TmtgZ3vegA9MC6RiaEaIdXzvePW1xeZdxC191ioPWQonpVHfSwdE4p3ixKsd0k4eSdCl3j2poQRiu0iFX/Y07FlsSOJ1j6G42eYWOcDgokX3/Gr+mGvkAnb9ErUysjx4xJmEbPlx1N8e8C+nnkt5DiQ1+pJhJqPYW6JJnKjbFRR+brvpm5RNQzFCmxg6XhkHD5SnyC9StAD2bEonk6QKyVhkFV1xkJDQB+3D8XlPO60m+BmvSa6Ro2UHzlrPMrRYvMdeXQJTNzWMl0heOqRQh3HbUhtz/UaXNApm+kA5fDRIw36cIemWka3WLtNY8Z3yLOW90UZhMwlIPLLjjxe14hzR3woBhk2MIWmIdgZFeqqY2wbZaZzrOZhoddwZzL4DuDF3U2mH+JS0O0e+pHB+wI9oqcRN6lTWRM4Bim7IiTgVee8C0/O+jWKRkaXWCVB8GVmdnTuwJQ+ZlAoK75dHc2tQ2fiLoYhweVFmK0P+pnjXj6+PM+M3k9+/u2H/7dDgk/N8vzZ/f/Zr/9vP9R/O499PXIJ3eDz61qf/wsdfvv40vkp0ODtEKMvxvj9AOBfjzB++bezwef4pQevX19Phufh26EXYJnnnzi9vB3PDOmUDk9rv53Xvf4p0/MAvX/en+f5z5Oi51E9uL8f6T+bvh9cfsUp8jn/D2Y8FX8/awT64p+QT8TLP/8XaXws1aUmAAA= -->
