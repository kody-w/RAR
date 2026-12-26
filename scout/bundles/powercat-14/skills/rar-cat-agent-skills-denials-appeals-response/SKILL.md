---
name: "rar-cat-agent-skills-denials-appeals-response"
description: "A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/denials_appeals_response", "rar_sha256": "102c2ee82b2993d36f329f7855224862949858f24323d3e1e1d003ba86c246f4", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "denials", "appeals", "revenue_cycle", "payer", "claims"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/denials_appeals_response`. The original RAPP
agent is preserved byte-for-byte in `denials_appeals_response_agent.py` and in the RCI capsule.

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

Denials & Appeals Response — A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/
  Upstream author: Microsoft
  Upstream version: 1.0.3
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `denials_appeals_response_agent.py` and embedded as the fenced Python below (sha256 102c2ee82b2993d3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `denials_appeals_response_agent.py` first:

```bash
python3 denials_appeals_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 denials_appeals_response_agent.py   # or on stdin
python3 denials_appeals_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/denials_appeals_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/denials_appeals_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/denials_appeals_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Denials & Appeals Response — A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/denials_appeals_response',
    "version": '3.0.4',
    "display_name": 'Denials & Appeals Response',
    "description": 'A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'denials', 'appeals', 'revenue_cycle', 'payer', 'claims'],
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
        "upstream_slug": 'denials-appeals-response',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e4c2e5d0bdc1fe7f',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class DenialsAppealsResponse(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DenialsAppealsResponse'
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
    print(DenialsAppealsResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+V6abPixprmX9GcjhiXW1VHaENSddyIESBASAghhBByOWwtqQ2hfff4v08Kzjlld9v39kTMt8GOKECZ7/K8y/MmeX57sZs6zMqXry/7yC2zKvPrl88vHqjcMsrrKEvhEx7xQBoBD3ETO7ojfpndkToESAnuUV3bqQuQOkNsxCttv0bsPAd28nVaXFWRPzyWTgLsBLFTD4nqCu60qyxF3Awq+ozYUIgbPtYFWQvKNEoDJLcHUCJ5lkTu8NjnhnZZI6CNoCwXfEZKO7099hQNaADiDFCJ7SVRCqZvU6jDnYTZTgKQ1k7gkknK08Zp29NOqPzpSxSENZKAFiSvEADQ2/c8AdXL159+/vwSwfcvX397ebgEAVk9vKn4h4RKA1WepRWA2xI7DeDzfICYpvBzDko/K+/wKw/4yNunTxVI/M/Iv//7rbPLoPrx67cUeXt9e5n+05r0YVOd2VU9wW7nthMlUT28InzS2cMEYN2UaQVBr+oSwvX63PldUpYj/5iefXoqeQ1A/enbSwZNsKeofnv5EclKqK9spvevk5T804+vSdaB8tOP3+VUjRMDt56EQatff3n7/CYWLvy+NPKRX06qsHzTBfGPcgCF/8G/6fU0/U3cGyS/PBd/yvLPyF9Lnvz5B7T3mZkOlPvXYiEGcOfLa5xF6ac3HSXMg3RK008//p1YNwTuLYmq+r8l96en4BDmG0TrDZIfPz/C9zOCvvn2IfPv1eYwYf5vPIHL39V9APV3sh+R/U+ip+qoPmL5l+L+agP6D+Snv/Xtn234jPjfYLUk0VshfkV+e6TITz9437/84effoeh/KeaUNaX7kPDL3U4jH1T1L7/89EP1+PqHn3/6oclhFgP7/ktTJn8l869wfej5E4Jvqz79eS/Uf05vadalyEcNIb9l+f8of39FDDuJvO/fV1+RP1bi9EKRyYl3pU8I/lCNFbT1Dzj++PI77Dkp9KZxH49h//i3f0M+GjRycrOmRmCA6+gOJuP1MKoQ+P+zK0Ncq2hqe891MP+nCE8WZz7y6/9y7fqLHYC0/lLdoiSpsGdzrn55dsQKFuOzof36iuhQYAZ7Y5TCVqnxqvotfWydlOVwHShb2KCcoQZfYB1/md4gUYr8+ncif3nsfs2HX59c8Gx02lKcmlzVJOB1cucy9e+n8a6dIqAHbgMFJ5kLrfCjZCINKDFL2qnXQ1MejiBeBNtInZVPvoDwfJ2E/frrr45dhd/SZ1cmkSe1VRhc8GEO8uULdMdPJhb4lgI3zJAffvv9B+R/I/9s10P4pEOFvPAGPrRwdzooCCym5g6XwbjASMJO8QD/t9/fQIViUshvMFSRH4HnZpiMN+C9I3za8l8Ieo44ACILUb3nWVlPzBjVr4joIx/2QqXTo4kMwqyqIQ3mIJ1IcqJeG7rzgWSa1UgFM67yh89IUz2IEvnVKe2HiXdY1Xb9K7JfqpB6smQi9fKNiuDmLI0g/B/xf34PhZQ/VMjiXcQrokzpB9m7tPOwtN90+PYzLpBy3rc/JoYUdN/SiV3BBNWjFp7wwEUQGfctpF+mmMNp4Q4L36vedT/W2BNB6g+iLL/BBHvmuV2Cd/4fkKCJvKn7/8dbSlVh1iTeAz9o6STpLQreW1QeOfjG8cj/RN5oHnnneeRbQ8xwCvn/bSyaUOE3G03Y8LqwQgRF167PaLlZWk9Rfc6ScE5BYMo+K/P77PLen97b9Lc0iWDqlcN/PFc+Yvy25tn6mhKCq/HaQz5MMOj4JPeR/1M+l+VUOfa39J0PIGbIo/lBEGGzgMU0ReBd4fT03dIQdoTp8/fZ4AFM6U1owBxH8saBECM+AJ5juxOi5VTDb6GHxQCmeu7C6C1C70oQKB3mHJSPQCOmoELOeECnZNBNGMFHnnwsj6aoQyu8xoXWhqAEr8gFluGUihWsfTiQTWsgCj88RCF3ADGGJn4gXIV2/jQmK2/vBtpvsfgj/m+PvpfNR8ZCmbZn1xDJbmrfHuifcf2w8i1SU2pPhf5MlD8F+81T5I+09R/f0oeFH4wB+0fySLzv0CCwbu/VIwen9lfBFnYHb+kD8+BB7q9Pfn4OAB+2fEWWvI7wz175IDLk0/2dIh9sev5zTL4iYV3n1VcM+1j2GkR12DivUYb9F1b8Mzl+eWOyL+9Mhv1JwxOMr985+k9P33LyK4K/zl7J6ZEcuVO5vjP+V6RJP5rQpz+8f4vZIybA+wwb5tRdYcZM6VmFwHvMLhr4HlRoSXaHnXTCepjK/5243pdA9gpKEEyLn0RWTfzXwd7wkA1h/5Z+BP6tKGCTSYOpJ1XZH4r1vW09o/RBMPBRWkPd3jTgBWA6TiWTu/CE9DVtkuTzS2rfwT87Rk3sAXMSojadumB1wEGpjsDjk9140QTd9P7Px9TD442dTAWUTb10oor6HcKH2V4JbZoqLogmwvgMO1sa1OHDk26qumnccKBnVQXJ25tMr4d8svV5zJoGs4+p7b9a8Chc2HG87OtUv5+RacL+jHwMy5+R9+PL44yZNvBk+NM0qE8+w6Xwn4+1H6dwB7z8/BdmvM3tf2/EW1P5/HDOdibmm1z8C5+gtBIUDaRab7Lnu4Pf9WZPZb8/7KyfZ9rfXt77xluU3qZMuBwW6JdqIlsMZjxUCD8/cw0+++/Pn28bYYODcxDcic8IlwCAJRyC40iPnPskwfkMS9MEQbFzgqM4lmZ9giIJ+BTgAPdmM9Kx2blLUHOfgvKeqfrLNEpEkzGER9EswxEe7gN37rDsbObNGIecefjc5WYk4dge4QD3+9YbrMU3D58eTfB9jMKPDH06+tuLM6fgyi1VifzztcRQw8YIJu5LE01nbG9dF5J9N4obdowC2XH6OvVyvrldXBUoUegeNUITibqI7tr9pDTLcsDmwpZcqlXKjfkt1AzpzJxnx0w4m32S3S3o6kFHUZaeWf5JRjmXwygBuCk99yJD3uLzotrSZ8dxDTuflUFNHmN6Z0pDmYr7wWiUERaEQ+lcUqSFx1vqSDqJVbEUcdfWmH7TseUOyO6lYbohS1aba1nM8KEId3N5r1mlrB3CQbqfiAwzN0DHG/EuWfolzd374SyU1jm08BUpAQ3d52IKtgsjG02wAuv7OrqfmY3B+o1MOO68QGkQNRyeNCfSi+Zoi4WEkAuXOyNWdLm3Vhxzq/MeY4Ek64Tr7DxlEOmde7G2yU4/9TVbHk9t15a3rtBrh6DgnOMM2+Bw44gd42vJiSLxU3lC3VHM4iCMLydbitUxHSRG8NnSqHeNeGjGk9qF8ozLWnxfidS43PDKeCHvMdEw4nVnDBlmMdt1mm6OozhDj7GiV5hqoTTh7NsrfgfswdW5ovB2p1Lfl4ZsS1imkMeCrYZid0WlKJ9Rg2tio70zSrfc3/OAbLgOY2vJTw6XGZYtPQuW5lpdb5K7VJZ7g2HLUyavLF8LYwKcdLTfssE6aIyVU9dSyOcWyrZqFlgRk6miy1eeYZ0tPTCvmramXEWuC03TnCI+CG4VOgYQbXJ2udvxOQ8KgdygpJtV1UWsehu3D75xIGc4KjOMxgos40fbE5ou9/0iPacjF2IZ2mF8L6n6ocfiGgtifh+M/gE0kknVuqXTPYNSCYaBg08lpyO4Cr17KnGj6JW2NfpKMRLJUa6CvxNvWkRrZTFGq5tSJ3brjeMZPXrH42Fx2xuHE43u2bNmHRenbR9WnkfrvmStCkbITFe6aiIkLarH9sejfT3Pb9bKCAZxH0sMHd8wQ8pP19JcifFu550dKx4CUoqs0A3Ox2Yn5GHOn/NBUVwyj1zHNX3nnGt23hiLbN2BG0nSA/TBmXVcRVINTm5ZBhPSDejN5CI2tlDyK0fLXYYXw/68UOVjQc9OFdatu3u1TOApnasC3A3rimwtWRNmC/5QNFK3l8WGslqB58Fg98sd3uvNrda1DT8Lk2Crn2yKd5nlpZPndXiUjt1VRytz4LYOUXHKbCGhZdXtBX3jR1J8F4+VABZ0fYVyjCK3lmZszym5WDA3Nhtho6A3pCeDPXZe8rmsxPdTHMrCyHLVftdWTY8xgULND1bJ301C5XKxCOnZ1VrLZbs8Frxg2JWxK/1ZGFY+e1oGm2XnaOIsLM/ORQ8VN1WV4pa0GOMocz0NeIVqqnOnZwv+LuCpRO2c4ijJTbpgHcbpS2nH73wDv3q7seQGV7yzibWXc27jLO7xCl36FnrfbgwGUOHpbpNJICi8mTT94PiS1rXsql3K60t373kDcxYnK+JAumWP+YmhA2uhxuWVVpxWwQ/ullLJC1cJMF+Soyzz3LEKmsuupyodswLCKHniIjRYAjtwic1Y3d16ZKD5V4ok0eJaJTLlk4pmaVGMU0eb4qzUDTXmmGwNrbxaUYBKR6bWhtNRHGsTxDgfkrOykxchpXVJc53vZXxvzZebMkyMtakokaGdK5wLHWukd+F8vurrK8dmQkho9iJmcWuJl/FNFdTkRkVybzdVr4i7U27TQeWKsqgm1Y1Z04bECq27YPRoxh4tTdtdTsOxKfeUQndFwqTsve7qVmOJ1hz22KwvnF3Kqm47v/s7LrsUXlfbbLo9O4OVWd26dXRMSYZ2BIvlfRiPi63PFblmriO20ShG4FM8VFfbQS4klby1s9l5URhFkrRirW8ri8lgcZxXtQ2kpGucUhqv84snbxw8aNGzkCyrzSVfX27nLrhZPua0sV+EsywSczdvTvJ6Tc2y7uCI1yjYcysGvVW7ZrE9tFf6LGchSUVjWLIxq/v+dn3dhXl+VimFhbjtRVPTxIA5HtiBjsxUYMYyvMzCJcPU69Vh1PGicrfS0hCjVjTKAt8nrqHnynLB6hTPU4VbXfX4mjEjrEbb2tmrEbsuM5x0uJGigW1m5PyiH+fbdZxqGndaUPYSVVQx7mS9zmPbujWOkbi3uRYLqxsz39sVtgCX1ZK5HENxw6inIFnIXlWtcLDq+ivesB17ryrCt44KY4mJmivYLp2nqL6Wshtm2lWLJ0xw7AnbEKnFNTIkirse2OM489au1CznKF7Zl13Xoam64BfMPhakVVN2zMG4nMWRW5rBVrkqC9HN2wiy4lyTQixartb1yclL/WyK5TzJQeSdLhez76s2pts1bjbBmQbLqFxIXtTfwH5xt6JrRWnkfsadxl01luY8rW7J7m7i2xMPaJs8l9KtokTjuLf9JRNwwgwNBJlP60simvIIjyzqNaK2knRWjmzPC7ztqEA7rRob3ckGfwRJewuUpp0vhFSzV801uZypDAts6baMsGpeMvKt1IUMi0aotcOuHkMd8HVZnU/bYi2IPW4nNhMsD7pXA8W7qbSDzqylqBWLYlZgqwQzhNUmoi79ktovk9G+3gxmk/r13qTPSxv1FCI6UUSyIWi2oTrQV17Lp2teCfDL3O69PdqhXA31qJm02BzLvvRE7ZRnWsEWRc7qPX+9ySfsQJZzdKWQnasKJ6boDJW9jWfRbzYpAebDLQwyjpYDbZ6HzW45P7shcYEBOamZlumOMOS2ftt6/alb37S1Vos8YGsvO1uw0v20WVCaqFRaf6zIfTK2kUGYzqpDhU7Eck1bBbozLCvj1lG3xD7sneR01QbzJgfUciOdnOU1qmQJG/Nl1t72HmcQvdFp6eK8Z7p7WdFmn/OlzXe5CGZ4AWOwTMNNMvab6r6S5kGgrRxydA441V1hLuV+ZKjtoBLiIejkDa2sdf4AMnAH1TokNsvLqaD7xc25GMfe7+iNnZrnSgEVldNHa732d5gSpvO1RHZFxdqBKBHJtfOEArcl4+SMzuV2SPkNy8qFSsZqeYvuuEpq152m2Gl765p+s77p2jBI+n69WRqmtz5k6/lKj5rhXhDEkKYro2iwrj/f0rQqmr1EXlLakYjBtmYgXqDXslpcMvaeb8/duIzu9z1uuNZeK+3dXWzvzj4EusJK+33b1ha5jfOEb7qIvTJYb+XSMjpfj+GpsOzz6JoqS/cBOTsHmNeyxXlO04bpX5UNlgf1CA8YugDqQijiqq3hoLwk4vwUweqQzWw2BIklW+Noe0sVSPrpTCx4YZEs/F0dOKWY86ahFc31dGy4rCYrcNiSnhnNuvTWGEsfrM+iDBjPOGqxhBX7i6DhAe1oGEXB+du7Gnh7BbnI39R5JCTAPGRoyg6XjWgpR/RC33E45tXEJeOChUeZ1gUPQzs3bVlS7u5CLhcykRrSjuB0jXbpc3AxVhx2P4Ry4/Zdq29sqxkOs6O2oBPthM+G8ynEGZnBI5zPFdmN6VmqWPmuuN1RtFsHF3c8WuheKLe2U2/tJh0JwamFdt6fltWOG1en/tRnkEJ3pdJE4jJvymPJrFkfV0hvvudYc2f048yGpnLblY3ztLm215fjqDD+Uo1Wd7Rr5It0cZpjfLXwTWBul3XN5eho+BchduucIy/tQJRkavl+ksXoOENHfFc6gANuHyyT4HbAjyx65QzNL4ztjoDzMrfl11s+7mWcTmZXdYHCtkPTlLxu2oEGVSri1Iq+8RTuRQ6dirCh5scdKqMLVLpnvMWsM9R0/KTfbdaLbMXhW1y/SfRxf9p2Nkut2m0ot6s+WHAe493Vpl/VldyxJ73oZVQe7xSldzvVwWb1RgyWW1Biu56ga0b2DqyhE6B26sWcSHxDaCXGiLNSO6hafPTplTc7D7m7X80TkxLwYnM4jJpJelf2WvI+OghaH6BhFexwS+hSQb+NhMjOz6Nuj97oN4sowxfLfesS8xVZdUq06bwWgteCc8Zo94U2OrPI8vzYkRc+GdcMcd22fbc8d5rt4w2zxJi4qHbjZiP31JHSxzqzZ0eFykltIBSjuya0daFMvrdIWml6Rl/2Tt/KYUnMcyPzt1p2MHLfos05mMSHa82hqeSKB5usCoAKz2OpqtU0a5OjoB9nrWkH8kasy2V9WO0dk6xauZsr88oxILxDUFsEuY8bv+6Klr0O4tGkoJ/MNmKEkjWTQ6hH27iOdtxaa3rQL0V6r457mgjkbtsF181eHThhf2OyOw/KZD6kQJAXs+O4JX1CdJcsrvF3LJrVl20VClyfni4HB7jHA+9JRJyxIlaGmkPObcyM+gvwNWN7U8OFXY7H8ZqfqqyeO4exUxaUbvGJRpXgEC81B/fW8exImbgzeGfTHOfG/qK2Xa9eiXJEjZXpXfc1iRNS6ERqa5GxkRX0Dayj2ZGR6FiHaWVbm8PWsLQSvW24fiPRC3xwyNS8x0p5DuH5zed4iyJgc7nR8x4NaFZtzVw3hm2JeaauDMHYNyqjwTPlwifyjCT9SzVmnil5iQnuhIUJio2LlXKcc9GWAtEgoLEyUEJXdkKmSi6jMAVOAPYqnFf0Rp1xOHenBF2yFgJ7G4pNTpaJAzvC1ckMpueVJSBZOCvMfP1QA3tPODYgV7Ozn+K+d85C18faVXzd5D5LLxuzJoxkRVADajDxhVhgWYPJs119ixvKNVBhrmYcJqZklKx9Mm3nVeAouV4LWcaT8fIuLuIhWRcEXfkCGWWK5l2D68rAy/R6WJR7dBtXy/uo3a6zy3KOF3qchPLVs/ptY92wvIrNlXRszvE53gzhKWBWoGRiXORPBsqdmqbikrXKoe2edzZCxMpXxsb7peSJbLqaba+maB2W9y0r2M7RRT1VDDrFnR9Xl5HOqAtHKY6Z0fwNuLbOAs1waGaPFfGVs8qdw0mgvdwX+XZZMPWG6u4mhxvYhoyPHjNf+LyL072cU1moHO2OdMgZDxR6sdps82ussJkfrFU68jtzhVpqdidSNqpXtLt2CNbzzLS/MYu7yN5Rb+kR/W65qSpU5o5jQ7CZRLcidnKy0Whd2t+j6FmvVnNOXUlnc1hvN7Z3BMTxfh426+C6XVHe8k6mxUJbq6vaTcmdlVI17cZNdjpROCRwazu/wG5J2rtyTJYg8BXqZmIHfj/DVekKx9yW3AmJfzwYbVukwzjHy+WNvZFgs91fUgG3zaG0tX6OVe6s9YKTr3tjOxTF8QJIUcx14gzAAbXnkKl8ukgy3wNzMetT7nDnzK068/Z0dsIjFZLYeXE4LNqjlVtJWwwVSEtsji2YQyslJaVqNHC5fD0cLqF4qDkcnGp8l8W57Aa4R47zObnK4LQGwNCses9RXJ0t4xMma5FJbK4cRrPkMFckkepYqRYF1Zjt3Dgl8hErFK6Q7ayi4tVqVl7m/Vxp10ZimwRD72RW3cNBa7FzQv5q38bb1jR8ySWURtrNj0bl9vPFbR1w8iCIW7E6CL3ALSwKl0w4gFbA6/jTIT5Q+0tIbB03XQlVRK4XGiY3sNWmOKE3yqFJSXiM3w57jzkdNnQ2wvJb4ZFmoJebzzXqAkc3FjYyaXuoGzOdYVQ5aJlkgb5db4fBGFEXI7l2l4kNv2qGRQjYZdiogdthQOtbxpfLWCniPF/Z5MZfM/Dco8BTj13omKneLpZf1nJtOdiKo7bL3mQSzD0QzfzY7iXWwEZxg9PEAUQqWRidO5P5IacJAHwfNuxz5OalN1jMzJTXqD0jz0uS2hpiEPFojqvz0Vl4Z17QZzN4qDJp2ZsBVW5yG1W8sL8OrtXtzzHtH51GqAVjHaCuSZ/2tyohvAV79qjZectmV9UqK7EeUQxaUgXiGczoVo23Tdpf90PcA0MbYOH5AuywImvEkh+QS1kbzjP9PJB8mRO2fKSYTQMMEsNUn8+zrR5IN1g/lI3Zu/38Msy5GRaUd3QfK6ikF7y91VoKMo2tUyq7UJNtylcuwfP8P14+v0y3Lm93J//yDyymX6z/n/1w/vyN+/2q9HFpAWzv60PX139tys+fX0o3mgx53AZUSRO8/YT+n+8Cvvzdddu0bXj+kcJ0hdvX73dJtR1Mf6X3EsLldejaJXjcnDykwHdvcqarBADNb8Av7uAmz0umAZTTjct0e19NNr5d00HTyNfZK/T6/wAppaMDHikAAA== -->
