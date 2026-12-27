---
name: "rar-aibast-library-briefing-pack-builder"
description: "Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/briefing_pack_builder", "rar_sha256": "4b5a0b1747a9c0e5a094edb3f6a31017a5085f293faac0ed87c23c622aad6617", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["government", "state_and_local", "briefing", "budget_hearing", "document_drafting"]}
---

Briefing Pack Builder Agent — Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/briefing_pack_builder_stack/briefing_pack_builder_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `briefing_pack_builder_agent.py` and embedded as the fenced Python below (sha256 4b5a0b1747a9c0e5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `briefing_pack_builder_agent.py` first:

```bash
python3 briefing_pack_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 briefing_pack_builder_agent.py   # or on stdin
python3 briefing_pack_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/briefing_pack_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/briefing_pack_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/briefing_pack_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Briefing Pack Builder Agent — Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/briefing_pack_builder_stack/briefing_pack_builder_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/briefing_pack_builder',
    "version": '3.0.0',
    "display_name": 'Briefing Pack Builder Agent',
    "description": "Turn a government team's source documents into cited, template-ready briefs in minutes, with conflicting figures flagged and missing content named, so specialists verify instead of rebuild.",
    "author": 'AIBAST',
    "tags": ['government', 'state_and_local', 'briefing', 'budget_hearing', 'document_drafting'],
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
        "upstream_slug": 'briefing-pack-builder',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/briefing_pack_builder_stack/briefing_pack_builder_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '0070834734c21b94',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/slg_government_stacks/briefing_pack_builder_stack/briefing_pack_builder_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:verify'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class BriefingPackBuilder(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BriefingPackBuilder'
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
    print(BriefingPackBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6Z4/jRrfmX9H2F9vL8TCISXPxAsscREnMlOQxBsxBzFky3v++pQ4z9q597y6wX1YzQIusqnOek5461dV/vPjTmDX9y5cXRmEZy3759BLFQ9jn7Zg3NXhtT3298TdpM8d9XcX1uBljv/pp2AzN1IfxJmrC6fl62OT12GzCfIyjT2BO1Zb+GP/ax3503wR9HifPGZsqr6cxHj5tlnzMNmFTJ2UejnmdbpI8nfp42CSln6ZxtPHrCMwehucYmDc+Vdd+9ZQ+NJuhjcPcL/MBKAbI8uQOpA8AWrRpkk0fB1NeRp+BNfHqAyjx8PLlt98/veTg+8uXP17C0h/Aqxf2CQxo0P3wxj6XxD1YU/p1CgbbO3BNDZ7buE+avgKvojjZvD/9PMRl8mnz3//7bfH7dPjly9d68/75+vL8Z071Zszizdj4AFi0Cf3WD/IyH++fN0y5+PcB4ByBewfg32HsAYzPbyt/SGrazb+eYz+/KfmcxuPPX18aAMF/xufryy+bpgf6+un5/fNTSvvzL5/LZon7n3/5IWeYgiIOx6cwgPrzt/fnd7Fg4o+pebL5ZukC966rB35uYyD8T/Y9P2/Q38W9u+Tb2+Sfm/bT5u8lP+35F8D7lmMBkPv3YoEPwMqXz0WT1z+/6+hBCtZ+HcY///JPYsMsDm/PpPg/kvvbm+AMJA3w1rtLfvn0Gr7fN9C7bd9l/rNakOr1/40lYPqHuu+O+ifZr5H9X0SXeQ0K5SOWfyvu7xZA/9r89o+2/WcLPm2Sry98XOag0vygjL9s/nhNkd9+in68/On3fwPR/6UY65U2nhK+VX6dJ/Ewfvv2209vbPLT77/9NLUgiwHFfJv68u9k/p1fX/X8xYPvs37+61qg36lvdbPUm+81tPmjaf9b/+/PGxfQSfTj/fBl8+dKfH6gzdOID6VvLvhTNQ4A65/8+MvLvwHhAFLqp/B1+E98s3kSzuadcTZM+iS3rxOGoPjm/2vCfYaAkSRTkBhb4DfC0TYvnzc2YMEPiW/7DSDBDWAMwI/58Cdi3ICnJ2V+5MDXusyD3u/v//E2M8nL+GPOm1+BBdHGZMxX+T5Ig/5Vbj5+3igjkNwDRwB+/Vp/JNsn4FuAf3hGvmzCG1gOvPih8Dn6gTTzh+z5/IN4gJlh07966msNBqYA+HKTxHEUPMM5Zk/nf8Sxbur46Zoly8PsL1ZtgPT+/pS/ASBy4FCQkK+uOzbAzGdo+qb6MT1/bhQARTSFAG0W9/HnjZf54wZww7AJYsD2zznACz+9itpUMfAxgPjdw0Pmt29gmv72AdAHUuc8Xv7s//chkI/PnAbaXpE8wQOZfuSPwJMLCEEdxetbXL+jfI8UEFqBOLzF6K/Bfrd08+ea+I+v9StC/7UEXpOhLJ908ifXgOTuq+E1P0Gh34ZN1lTxe/rE72Xx+a3439jlO5Yvm7eu5q3Cho32/v7nKg/7ZmiS8bVenb8G5ssmG8d2+ALDKaiZKfgcNhX8fQXs5wHY0H99RTz8+q4KDsomgJ+Ww28D8P/4+3lDmX77UdvfhhFkzgAH77zwrQWP34I3Xngb/IexV7Gf2/tf8L/5+8Pqvwy95/yXDfoZ+Yw8h7Q8jJ9J/f75sjko9tOLZvwj/EBgUwFye0YFsMp989YaDvDHFIAj7eP0OfkN0gAwgZwHw0DjM0Bf6+8p8l4+YQb6qyclAVr5UdbP8D4D/k5zoV/XzbgZwFA9At3Rc59J42dLVz6BD/HLl3oqy08vT476x1au9XswDBJoeLZ9oIgAWY95/PoETAEDuf/8/tem9/T6xS/fUhyEoY78/pUo3kvGT585DsgE7NQ1IJlnvwVs8d86PtAl+lM5PrGO9/YJ7q29e24I33eL/13ra00DHVHz5VnanzbPnf3T5vsm/Wnz0Ta9Nrb1BDrS354NwtNOMBX8+D73ex8fxC+//w2M937hH0DkT1p5EtGbuXH0gzNeY9X6I6BGx9Q+fd+Onn3ocAcbQvU3ZgOFfdxNOSDrJ+QfPvgBrXnD8+9XU8a3dvuPlw/WeQ/ec8obTFBLvw5hM40wyGegEDy/5R8Y+6i876X5dwX0vgYwI0aQYBEeED4SoBRO+bsQicHDDge8vk1If4siKOUTCE0k2G6b+D4Yj2gqxLYhiWG+H5EkSgF5b5n7DbBFlT9xUL6PUEmyxUNiR/sEGW/pBPFpMsHoOADrSRII34Xoj6U3QKzvxr0Z8/RcCzbpuJ+frvvj5d3GP14CEgczZXxQmLcPB0NuQJ214tgGu55MmENB3x5h5hDYoT9A/bgNUko3y3Nk7s/ba+2Ut7hMnUwxbneTFzis11XSX4m8rrn4eoB2DFdZTbXUWFT5qHxFWw+xJi3HZSiOuQeT5AEMUz6M70nqpN13YuMfA9e19LzBsEvn2GrCzRGn37zuLNqS1Qr9eMzKpBZpLSZzwzxNXl3CY34jHVpLLK6eFwoSsrA/GNAe3yplIF20CRvzqVL3/N688oo3talSxUQ7u6JXmJNm7S+21/cXae8JmmtO15XfhlYWS2Rp68d8jxj9rGaMffeMfCw0clf3pN0l5daZ19mhikCKanye+wg6GeMxdUybDOy6XtReFyn9cK63NL218qvIDuaV7vZHbkrzCGmN+7zWZIrkdhZg8bjVjztukRCPoncY7jbnaqtcyWrtriqZ3JzL3bpaV6jdcdMqw+o1sIKc728oTx+s+eRrtK1xp8OSpXyIzoRhn6NbqHSrc4l2RY48isPlxp1Xe2cP5Lx2ZHXVZ4LxpxsjzrZtUftIa3buvoVGUev0YA00R5UfbEofaY3G73QE26FYtofAqfAamfgGovFDKJ68bXJB4nbKR2FUJRHj2p6+4rQmdJpthllWI34+wbhIm2k/qlCEIIIy2XcMmreXocup9KAcmCkiKsd8CIaRVfJCq8roi1ZMcRUkOAeWUtG6cx22T0ypHY5cxSuuEwTRvbCwS26Ldo5F8RSecZg2zliNt2a1FaRyJylBLky9Xhc8Rd8XKLMp/bE/wyAesmEyIDCzvSS82Z+L0eaS0z4MhC0Mk0dYgo4C4w0hDu3V40R6VabuvVNmhEUW30/3HKkFK7q0zCTqADOB3wZULc3DiGu7FJLv68Vw8pQS7AkXBcnqMyUSAxuyup22qupFPe93bINnMc/7Xt3JoeGMddiMVhBfB63aj8IdWUPNsPe0URAGxWjokBl8KTGpnMInkGktCe3OBERFSd4nyazB5INg7LZVagviJiR0Yk5iQvdm3EtkihBep81RjIk+YI79hZcxZMbWTDceXFowXSMv+tKjKe1kJaZqsmKcJRZWDclN+RuvMuc49Rym8G2qvBQswWnskVwumhPO/hbZMnxH6km4MFhrc/p+sdJHsHfYuo20SpSGUunOhHDhojLnYDWykouoRtkQBW5PCVd22OVGcDQyH293EdcedzdMhAmWswMD4gf3dJvDOj80+1jCXKMLyLoW/LtHiY4V+MUhKqAb47B5xQexyARoRdyowlYfgIbUXF5T1KfaYduePFWXDFOnRCOtLfGw9nsjXRE29h9Tze56Klh7RWY16dA+sIFCIejQKF7CknpQprxbGOx5gO6WaVEFemF2wjCWPj9chZaKvEDbj/Qo5QlDMdebGk5bqxHVG0uigDyRh36+uARBQPpYNPcqRL3VzO25mii8YSl5ZphmBM4cLb7OhxMLrdoweU40IqNJoOuxvM18WdGGKh2CG+RKMkW4etl2p93hHGMEFAbybnnc8NsZZyo4Jp3MhPUGPsAyuiYziwtNVDNEhrk+54ZCkCrkblBl82RfPf4i7H1S947HrL2Q1UAVV7yIz8rhciAP8t1v9O7m40pUPbx7Sa37ZL4aWaeqx8M5d902Jc1cvHeP7Dxo6uKpJhGjueKSKrRIrbzLmpTgCmjInCzyrpcOZlcNqdeDFuDBoUNHVqdvfhFfIQvz+3oIrgyaYLkwN0o0RnapnWJhTehulOihq7RjsWdyKup63A29x30nmSR2JO6KctlfL7l/FJEVJ0WxTBKSKI5x5yncIM3Q7TAo+bFWxWmtT7DRmOoeeQxkjJ5to0JjBS5bhQlEsVn9hp1KjZzO7YwqUJndHG8/o4w1ED2LS+bqpCrKXEm5XtnUNsXhVCjmOUmzLX7TqhnnaRd42zkPzjUVt6DU2F0ZVneALBzr5TCfnINBodRF7LV0ci/jAQ+RlWnr61JMJOvnrUOGtnwRFu9wUHExmLJHiinyXcvjsIAaZ030bVta9vIYtkknt2jAnHslkBtyulD42a1nKaV5i2ZGwzfNMRwyuq4opRPuxOB0hHpmHfxKWNgVwpAghJtep3tGt+PAtlLydJBEXUqzPR8OZcjgBTqL7UObclq6ZCbCso74CBifT1jXWEAUpEdF0u3J5Jd7twy3Oj34Rz66ONqdinUdq6BpKw+DhhLtzUtkyzFMTvYBYbH5IwqRVNAeapLvPc9Zb7wcXFH8ZvEZ7Ut98MgfAYEP51rbUlvSi5MEbq+7Qy3fdzuYqJNBXYDzFCuFL2q9zTx63HXGZC3YqNXwhaAh95ixkVIy8tEsfXjEFbWtcI4hB37XMLSXm2Ivx1t8KKObrfkaNt32+vVSoheyYXHF8GRzLjidmnL2UN2rg3EQONs+P2ZtUSE72rYgm2+Vcwk0HNYe12FAl1tHy665Fo3tPNZ0KFIXRSVJq+3c89d6G+MD687pgsOORfYUxRy08729IpJ8cLK+5FEqBAd82bny14FuEJWj/Fjieip03cwY6a1/BPrTC89cjAOkmw/R2clelY47PtD5kxgLmC5pjkTmhBVbEsS20Uk8FphMKfcion1mCcRb+2j59VhFLi/5ueP5hxt6OhRKVxkobilk5x+phM20BMsUizsy3ilPcCJCvX4hw9ODXRRXu1kih8cGr19psPFXCmbGk359MmI0xaxL4eUDnxU843NXSWGE6tA4crRIQYxcgDMtDO6jpI0nbZmy0krMsmBztj2cUSIatkdcCORhTZYOc/EqdrAWQacZU1oIRGQiZOXIbtW9hLtDj0rTcm5uqlEEt0Nb2qOwRMRJYsaccU6tI5mafiEUIumvAEp48hAD74JxV9j10D4eJ0MulTZHIsYX0d09y4UIVbEDVxBjQ2GSwEq0Yt7TZX0cT6KD6+pBOR7qkcPKEzQ1TqvwTBirJwzQYYZ3Mi6sOfA/UulN2qC+mrfMXjC3F2UPsyrnD8tVI21U0bFSoi5kbl/ieOYYVKkhgWDKI+teucshr9LQwGX/ru3didjhE62EXt3X837ca3arMVmh+grnGXqQclHXFOsNuCqbV6100soMHOU6TEfiahHTqTiQD28eDmVS9bxSV2fRrzy0gx2y3oNtegm0OFXP4lYkW+psH9i5ckRV2ZaQ46Cj4QwDbKBH1WYE1o+Jw2GZLWOfuBbtEnc/tjxiXEATwWf93R1xcay2vLoGVkeXdGCF8jx7KElcs/uV01DummvbaHcnLB4/No/7eeDF/jrMJb9lfCt2IQ89bR/uvLVnf3cUI7YrFJuOtu6ElEciLi8PCFdBawg53oOJpjws6+nkHQudLlSSP28jqhV0Onys4RG/yTRGeIer56iPcc12FCRjhMLKiXDUFg7SHvuduRT1vuc6+i7wtqkXFoLDvaCVeFyk+w4qyUqfLBY7362i5nXmvExH/HJ2bQu3R9qJU+ecQeqYF4itp7XoxfEtvO0SpjiLeyGkm5OrCDJtG4IXXsmUFkjcVW+zhCqrUASPoOlzR1YvnFPEboHz+j1jVaJ/MBrN9l02TkL8/KXPraob93y4zE69s9vHHChly4OOboYU9WhNwSGgqmi3Dff64dr051k5ukbR3bqOUR/mpNpOxlyJccgQZ6CJg8U0nAbLvvoYIhKGjApsd+G1zJY4XQzNc07bbl9wXTN3qoYglF4rJHI+BUTdwSnysPiHCaJZDKQcqxR/dmXNRLW5a+99u5dxzxjXhxiW83wxEYo0+60lRQSSstJ2q7BcFyS3DPy3Vx+0uZ1QXX2dy1c+SAS2ImsJUZh+h1vdxEFEfRvNE4RRZCRlvD77UmqDujjzebWv9+3pxBy4axTPduOmWX3XEbAzSVuP8ihJ0s1BZztDhbb3fkYjkdc82EpGhLClNA52d+RMk9QBHWuuxdTinETx5e5yXFl4FJrDV7Lbs6h1PT2Ui6zQTLnYipvjbl+Jk57w69DD9yUL3XMks2smkFvNHB82f2T9/bBWUXEjFXDWgyNTYI/zYC2T4h5OUy1ekTgzCLcpoeiMKmhcXmlSlk46JCmQaRXHktlyWfOQF9I8Sxrus3csHBRwNJj366Lr9IyOJHIpIwUcmqi+9i2OiYi2pvsQ7Lsclhq2cMJoV754qhPzcjrQInVrJyONYlTTVvuen5yIzeCFPJ538rgeUpV/iDSrikUI2shC0O/XB+6P5CWTt0VFHQqxYyIkGbKZJTBZ84pgL9QXMgnKo0c368oe8/62bQ9LB2khIsDxaXuOl0QnGCbUDngE8VTf9Y3aCwNPwAYTLKMSV0aPlzrmtjOvpn0HC4/goUM9VYfiMlcHiCQ6NetRUsVuiVx2Ohq5XZeQK7zlr9zALUu1CgODijd+BUd55U6NtV5I4KRHSiXVh9GFi9MCw5vHAPvoDtZobJ9N55PDaRhsYAoeYBFobCFv63EXZWLrHAuOqVbjfVD6rKAnF3AuU085M18KHD+YGM1OVnYENRMPPogC2LXqKZ9KcqpnLjoK0+yfzkq2KA9wgA4gLV8vVnOLZDjVZLE70QmDuXrrDkIpmMpMjl5yX8NZn283XtC3zOqdVS+/kEjy8CsY8ZQuNdHiuCJ0CTjNvEQ4oEAfrlzWDePeEh8wpBa5TqoWT93b6LB7LNsLMB6eFexRdq2aBlL4qB8+N9gUpnfqXhVEYmQmRW+gRMbttsEgCzp68OXK34XT/qDXhgS5tESFwHdnI4TqVUTVjuSOeBw4PJlURyc+EcvD0Kr0gKGIv6977oJME7m9L7Yl0zSHiWYlSV2U8EK47R1uPsO+EBsus5huxEd6ucVkOWf4/Qoz8k7ECm/IcF1Oc+dCHKNY1mOlxKb1PAkGrVDhccfYV+i4R3eE3fXtw9GpDIrcHYrmN4KeTonsUJPPwpaY8lM63uJEltliPiA2YcEZN816H93lI4bBLAUvUDEP93ny9JTMp7PtarFxh2juklYF42CNRoJeMIHlSELPci7K9hheVoUv6P5EC6GoJIypHttx3DqCGjCgUaHv6ZaGQge6dKwreN2lMnam35zRfnDHtRMaWYGP/jyFay3qKz3TzEUSKvhxgy9oxmkjsisLgb9s0+uRk2SI25/tELoMikEjIWlbAn+fcYvek2KL7BbreCp5aL6AXQeqErcdosM4AovlgQFRNDDfRYuwpu3t4CYPFBqVaGJAqyx6SZ47qpJY6hAtux0iFdglXtfTeV/A+g0ur7CRrPQjXtXRI9xEshp9OzYQ1Wu0SvtxahUw2tZGfWGspWj6bUEjl/usVeFM7aWt7B3PPczXqF3dxF6g9R6QvkuzGZr1Dq/W6yTtslDnUo2yri2K23RsLkkIdFn99AixZd/LjsS7Q9hq0LHP5grOfYG0tuh9jXcH+mEIyGijtyzeY6my3fH3FvJJsB9p1rB/QFakOMlKXqzyTgDmmnM38ch2Ih76wYyunstpuk1KSErtk1MFkW7Q8hrs3ml9kl3BweGdUoFYG/foQDQGmuumSTjs6cTOxjW7imOej3Hdwx3EUlDnC3PZ3U7gu6XdrsfcCANqIkqts03Z8Qi2Iy/1DplcdwkqGhzs5ALbdkTR2nIJWYUAD4cVxZ3LLdmu7F5z2jXDHd9ovL6pSFEfzRpGihWp0Oi6ngRZ9UfURoJ46C1kLtHFOpMxnkS33EI5Bt+qhXKatNgjDlF4tpG8R9YCKRSV9c/gQCLZF1w1VFInluYyiHBMc8U6MFyE+DpPexh+Dyz8Wk5zw6baTeftliy86DRglL8zNHIfaaYu7UFLlkFSl0JDCPiKTBORwvdzsYaLSZKPyd9RrA7tl8zPb85NvxfElaPg+5m+uNoRFsEpU0oQrR7sI7FwVf14dLs6aAOnPzpntNFi8gEmHRI9rKu4wGl2JdDpAnpTypPgZTmpaeJOeHzWplnUCwyEueO7ZSfDR4HiY/jkqxkgFG/Kgjt0OpmOuoDDe2stcsXqlbugS0lroN9WGL6LCvKILfaZMQUadVCjOvKu7Z9uenR2jok0mcZ0PSkEtb9CcyOhHNZxeQqFZ8I83IayimLai/CbK9Nzo1/HQYkeOUyiEGAuL0baWS/4qV4D5G6vsWverYjSRXL3UPFeMiAWkqsC6ZqKyDD2bI+IzELbY0j3MAWFEG+nxz3bPbIdzhAwYl3RCZwaWliqV/8EOgd19TjQsyR3976TV1ymGWPyS8dawMbK/Ovl08vzguT9Suo/v7l7/tr//9ntw9tFwcdF9eu9UOxHX151ffkvcPz+6aUPc4Di7SplKKf04xLiLxcpv37I+fUp59cfFylv9z7fXi/O1/HjXm700+dfXb38uO18Th1fLw3r6FvZhH4J3nwIfX6dojQen3+Q07+9+Lhc+hb1fvL8o4Un1vebTABx+7zKfPn3/wTSh9DsxSYAAA== -->
