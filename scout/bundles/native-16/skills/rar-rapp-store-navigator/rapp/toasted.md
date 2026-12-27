---
name: "rar-rapp-store-navigator"
description: "Help the user navigate the kody-w/RAPP_Store catalog. Call this whenever the user asks what's in the store, what they should install, what categories exist, how to install a rapplication, or how two rapplications compare. Actions: list (browse all, optional category/tag filter), search (keyword match), describe (full details by id), recommend (natural-language goal \u2192 top 3 with rationale), install (curl one-liner), compare (side-by-side two ids), categories (facet counts), spec (explain the spec)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/store_navigator_agent", "rar_sha256": "909f0778d6d9066e668adffc72f75be4d55de9552ab781df337afe6fd54e0d03", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "0.1.4", "author": "RAPP", "tags": ["meta", "navigator", "store", "discovery", "rapplication"]}
---

store_navigator_agent.py — help users navigate the RAPP store catalog.

Drop into any RAPP brainstem's agents/ dir, or load into the rapp_store
vBrainstem. The navigator is the entry point a new user should reach for
when they ask "what should I install?" or "what can this store do?".

Stdlib only. Uses utils.llm.call_llm (host-provided) when available for the
'recommend' action; falls back to keyword scoring offline.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Which navigator action to run.",
      "enum": [
        "list",
        "search",
        "describe",
        "recommend",
        "install",
        "compare",
        "categories",
        "spec"
      ],
      "type": "string"
    },
    "category": {
      "description": "Filter 'list' results to this category. One of: productivity, creative, analysis, data, integration, platform, workspace.",
      "type": "string"
    },
    "id": {
      "description": "Rapp id (e.g. 'bookfactoryagent') for describe / install.",
      "type": "string"
    },
    "ids": {
      "description": "Exactly two ids for 'compare'.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "limit": {
      "description": "Cap on results (default 10).",
      "type": "integer"
    },
    "query": {
      "description": "Keywords for 'search' OR a natural-language goal for 'recommend'.",
      "type": "string"
    },
    "tag": {
      "description": "Filter 'list' results to rapps carrying this tag.",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_navigator_agent.py` and embedded as the fenced Python below (sha256 909f0778d6d9066e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_navigator_agent.py` first:

```bash
python3 store_navigator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 store_navigator_agent.py   # or on stdin
python3 store_navigator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/store_navigator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/store_navigator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/store_navigator_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""store_navigator_agent.py — help users navigate the RAPP store catalog.

Drop into any RAPP brainstem's agents/ dir, or load into the rapp_store
vBrainstem. The navigator is the entry point a new user should reach for
when they ask "what should I install?" or "what can this store do?".

Stdlib only. Uses utils.llm.call_llm (host-provided) when available for the
'recommend' action; falls back to keyword scoring offline.
"""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.request

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover - cloud / openrappter / fallback
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        from openrappter.agents.basic_agent import BasicAgent  # type: ignore


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/store_navigator_agent",
    "display_name": "StoreNavigator",
    "description": (
        "Lists, searches, compares, and recommends rapplications from the RAPP_Store catalog over HTTP, with keyword scoring when no LLM is available."
    ),
    "author": "RAPP",
    "version": "0.1.4",
    "tags": ["meta", "navigator", "store", "discovery", "rapplication"],
    "category": "platform",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "args": {
            "action": "recommend",
            "query": "I want to turn raw meeting notes into a publishable chapter",
        }
    },
}


_CATALOG_URL = "https://raw.githubusercontent.com/kody-w/rapp_store/main/index.json"
_SPEC_URL_HUMAN = "https://github.com/kody-w/RAPP_Store/blob/main/SPEC.md"
_CONSTITUTION_XXVII = (
    "https://github.com/kody-w/RAPP/blob/main/CONSTITUTION.md"
    "#article-xxvii--rar-holds-files-the-rapp-store-holds-bundles"
)


def _fetch_json(url: str, timeout: int = 15):
    req = urllib.request.Request(url, headers={
        "User-Agent": "store-navigator/0.1",
        "Accept": "application/json",
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def _haystack(rapp: dict) -> str:
    parts = [
        str(rapp.get("name", "")),
        str(rapp.get("id", "")),
        str(rapp.get("summary", "")),
        str(rapp.get("tagline", "")),
        str(rapp.get("category", "")),
        " ".join(str(t) for t in rapp.get("tags", []) or []),
    ]
    return " ".join(parts).lower()


def _score(rapp: dict, terms: list) -> int:
    hay = _haystack(rapp)
    name = str(rapp.get("name", "")).lower()
    score = 0
    for t in terms:
        t = t.strip().lower()
        if not t:
            continue
        if t in name:
            score += 5
        score += hay.count(t)
    return score


class StoreNavigatorAgent(BasicAgent):
    def __init__(self):
        self.name = "StoreNavigator"
        self.metadata = {
            "name": self.name,
            "description": (
                "Help the user navigate the kody-w/RAPP_Store catalog. Call "
                "this whenever the user asks what's in the store, what they "
                "should install, what categories exist, how to install a "
                "rapplication, or how two rapplications compare. Actions: "
                "list (browse all, optional category/tag filter), search "
                "(keyword match), describe (full details by id), recommend "
                "(natural-language goal → top 3 with rationale), install "
                "(curl one-liner), compare (side-by-side two ids), "
                "categories (facet counts), spec (explain the spec)."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": [
                            "list", "search", "describe", "recommend",
                            "install", "compare", "categories", "spec",
                        ],
                        "description": "Which navigator action to run.",
                    },
                    "query": {
                        "type": "string",
                        "description": (
                            "Keywords for 'search' OR a natural-language "
                            "goal for 'recommend'."
                        ),
                    },
                    "id": {
                        "type": "string",
                        "description": "Rapp id (e.g. 'bookfactoryagent') for describe / install.",
                    },
                    "ids": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Exactly two ids for 'compare'.",
                    },
                    "category": {
                        "type": "string",
                        "description": (
                            "Filter 'list' results to this category. One of: "
                            "productivity, creative, analysis, data, "
                            "integration, platform, workspace."
                        ),
                    },
                    "tag": {
                        "type": "string",
                        "description": "Filter 'list' results to rapps carrying this tag.",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Cap on results (default 10).",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)
        self._catalog = None

    def _load_catalog(self):
        if self._catalog is None:
            try:
                self._catalog = _fetch_json(_CATALOG_URL)
            except urllib.error.HTTPError as e:
                return None, f"catalog HTTP {e.code}"
            except Exception as e:
                return None, f"catalog fetch failed: {e}"
        return self._catalog, None

    def perform(self, **kwargs):
        action = kwargs.get("action", "list")
        cat, err = self._load_catalog()
        if err and action != "spec":
            return json.dumps({"error": err})
        rapps = (cat or {}).get("rapplications", [])
        try:
            if action == "list":
                return self._list(rapps, kwargs)
            if action == "search":
                return self._search(rapps, kwargs)
            if action == "describe":
                return self._describe(rapps, kwargs)
            if action == "recommend":
                return self._recommend(rapps, kwargs)
            if action == "install":
                return self._install(rapps, kwargs)
            if action == "compare":
                return self._compare(rapps, kwargs)
            if action == "categories":
                return self._categories(rapps)
            if action == "spec":
                return self._spec(cat)
            return json.dumps({"error": f"unknown action: {action}"})
        except Exception as e:
            return json.dumps({"error": f"navigator error: {e}"})

    # ── action handlers ──────────────────────────────────────────────────

    def _list(self, rapps, kw):
        category = (kw.get("category") or "").lower()
        tag = (kw.get("tag") or "").lower()
        out = []
        for r in rapps:
            if category and (r.get("category") or "").lower() != category:
                continue
            if tag and tag not in [str(t).lower() for t in r.get("tags", []) or []]:
                continue
            out.append({
                "id": r.get("id"),
                "name": r.get("name"),
                "version": r.get("version"),
                "category": r.get("category"),
                "summary": (r.get("summary") or "")[:200],
                "tagline": r.get("tagline"),
                "has_ui": bool(r.get("ui_url")),
                "has_service": bool(r.get("service_url")),
                "has_eggs": bool(r.get("egg_url")),
                "publisher": r.get("publisher"),
                "quality_tier": r.get("quality_tier"),
            })
        limit = max(1, int(kw.get("limit") or 25))
        return json.dumps({
            "filter": {"category": category or None, "tag": tag or None},
            "count": len(out),
            "rapps": out[:limit],
        })

    def _search(self, rapps, kw):
        q = (kw.get("query") or "").strip()
        if not q:
            return json.dumps({"error": "query is required for action=search"})
        terms = [t for t in re.split(r"\s+", q) if len(t) > 1]
        scored = [(r, _score(r, terms)) for r in rapps]
        scored = [(r, s) for r, s in scored if s > 0]
        scored.sort(key=lambda x: -x[1])
        limit = max(1, int(kw.get("limit") or 10))
        return json.dumps({
            "query": q,
            "method": "keyword",
            "matches": [{
                "id": r.get("id"),
                "name": r.get("name"),
                "score": s,
                "category": r.get("category"),
                "summary": (r.get("summary") or "")[:200],
            } for r, s in scored[:limit]],
        })

    def _describe(self, rapps, kw):
        rid = kw.get("id")
        if not rid:
            return json.dumps({"error": "id is required for action=describe"})
        r = next((x for x in rapps if x.get("id") == rid), None)
        if not r:
            return json.dumps({
                "error": f"rapp '{rid}' is not in the catalog",
                "hint": "use action='search' to find the right id",
            })
        return json.dumps(r)

    def _install(self, rapps, kw):
        rid = kw.get("id")
        if not rid:
            return json.dumps({"error": "id is required for action=install"})
        r = next((x for x in rapps if x.get("id") == rid), None)
        if not r:
            return json.dumps({"error": f"rapp '{rid}' not in catalog"})
        out = {
            "id": rid,
            "name": r.get("name"),
            "version": r.get("version"),
            "agent_install_curl": None,
            "ui_url": r.get("ui_url"),
            "egg_url": r.get("egg_url"),
            "service_url": r.get("service_url"),
            "install": (
                f"Use install_agent(id='{rid}') — "
                f"the installer fetches singleton, service, ui, and registers "
                f"the rapp in .brainstem_data/agents.json."
            ),
        }
        if r.get("singleton_url") and r.get("singleton_filename"):
            out["agent_install_curl"] = (
                f"curl -fsSL {r['singleton_url']} "
                f"-o ~/.brainstem/src/rapp_brainstem/agents/{r['singleton_filename']}"
            )
        if r.get("singleton_sha256"):
            out["singleton_sha256"] = r["singleton_sha256"]
        return json.dumps(out)

    def _compare(self, rapps, kw):
        ids = kw.get("ids") or []
        if not isinstance(ids, list) or len(ids) != 2:
            return json.dumps({"error": "ids must be a list of exactly 2 rapp ids"})
        by_id = {r.get("id"): r for r in rapps}
        missing = [i for i in ids if i not in by_id]
        if missing:
            return json.dumps({
                "error": f"not in catalog: {missing}",
                "hint": "use action='search' or action='list' to find valid ids",
            })
        keys = [
            "name", "version", "category", "publisher", "quality_tier",
            "tagline", "summary", "tags", "singleton_lines", "singleton_bytes",
            "singleton_url", "ui_url",
        ]
        a = by_id[ids[0]]
        b = by_id[ids[1]]
        return json.dumps({
            "a": {k: a.get(k) for k in keys},
            "b": {k: b.get(k) for k in keys},
        })

    def _categories(self, rapps):
        counts = {}
        for r in rapps:
            c = r.get("category") or "?"
            counts[c] = counts.get(c, 0) + 1
        ordered = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        return json.dumps({
            "categories": [{"name": k, "count": v} for k, v in ordered],
            "locked_enum": [
                "productivity", "creative", "analysis", "data",
                "integration", "platform", "workspace",
            ],
        })

    def _recommend(self, rapps, kw):
        q = (kw.get("query") or "").strip()
        if not q:
            return json.dumps({"error": "query is required for action=recommend"})
        # Try LLM-augmented ranking via the host's call_llm shim.
        try:
            from utils.llm import call_llm  # type: ignore
            catalog_brief = "\n".join(
                f"- {r.get('id')}: {r.get('name')} ({r.get('category', '?')}) — "
                f"{(r.get('summary') or '')[:160]}"
                for r in rapps
            )
            prompt = (
                f"User goal: {q}\n\n"
                f"Catalog of available rapplications:\n{catalog_brief}\n\n"
                f"Pick the 1-3 rapplications that best fit the user's goal. "
                f'Respond as a JSON array: [{{"id": "<exact-id>", '
                f'"why": "one concrete sentence"}}, ...]. '
                f"If nothing in the catalog fits, return [] and explain why "
                f"in a separate JSON field 'note'. Quote the user's goal "
                f"verbatim in your reasoning."
            )
            messages = [
                {"role": "system", "content": (
                    "You match a user's stated goal to the right rapplication "
                    "from the kody-w/RAPP_Store catalog. Be concrete. Don't "
                    "recommend rapplications that aren't in the catalog."
                )},
                {"role": "user", "content": prompt},
            ]
            resp = call_llm(messages)
            picks = []
            note = None
            m = re.search(r"\[\s*(?:\{[^}]*\}\s*,?\s*)*\]", resp, re.DOTALL)
            if m:
                try:
                    picks = json.loads(m.group(0))
                except Exception:
                    picks = []
            if not picks:
                nm = re.search(r'"note"\s*:\s*"([^"]+)"', resp)
                if nm:
                    note = nm.group(1)
            valid_ids = {r.get("id") for r in rapps}
            picks = [p for p in picks if isinstance(p, dict) and p.get("id") in valid_ids]
            return json.dumps({
                "query": q,
                "method": "llm",
                "recommendations": picks,
                "note": note,
                "raw_llm_response_preview": resp[:280] if resp else None,
            })
        except Exception:
            # Offline fallback — keyword scoring.
            terms = [t for t in re.split(r"\s+", q.lower()) if len(t) > 2]
            scored = [(r, _score(r, terms)) for r in rapps]
            scored = [(r, s) for r, s in scored if s > 0]
            scored.sort(key=lambda x: -x[1])
            return json.dumps({
                "query": q,
                "method": "keyword-fallback",
                "recommendations": [{
                    "id": r.get("id"),
                    "why": f"keyword match across name/summary/tags (score {s})",
                } for r, s in scored[:3]],
            })

    def _spec(self, cat):
        return json.dumps({
            "what_is_a_rapplication": (
                "A packaged directory containing one Python agent plus AT "
                "LEAST ONE of: a UI (manifest.ui), an HTTP service "
                "(manifest.service), or a state cartridge (eggs/*.egg). Per "
                "Constitution Article XXVII, bare agent.py files belong in "
                "kody-w/RAR, not the rapp store."
            ),
            "categories_locked": [
                "productivity", "creative", "analysis", "data",
                "integration", "platform", "workspace",
            ],
            "quality_tiers": [
                "featured (≤7 hand-curated)",
                "official",
                "verified",
                "community (default for federation submissions)",
                "experimental",
                "deprecated",
            ],
            "submission_paths": [
                "publish_to_rapp_store agent: validate locally + open issue",
                "[RAPP] issue template",
                "Direct PR (bundle mode only)",
            ],
            "spec_url": _SPEC_URL_HUMAN,
            "constitution_article_xxvii": _CONSTITUTION_XXVII,
            "rar_for_bare_agents": "https://github.com/kody-w/RAR",
            "catalog_count": len((cat or {}).get("rapplications", [])),
            "catalog_generated_at": (cat or {}).get("generated_at"),
        })
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
