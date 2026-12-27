---
name: "rar-rapp-hacker-news"
description: "Fetches the current top stories from Hacker News. Returns title, URL, score, and author for each. Use when the user asks what's on Hacker News, what's trending in tech, or for news headlines."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/hacker_news", "rar_sha256": "1dd72a3c109f51919101198c8ea6dd4ab48e38f9ab52a2f324382a69acb911ae", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "RAPP", "tags": ["starter", "news", "http"]}
---

hacker_news_agent.py — top stories from Hacker News, via the public Firebase API.

Mirrors the OG local brainstem's hacker_news_agent.py. No API key, no auth.
In Pyodide we fall back to fetch() via JS interop because urllib/requests
need the browser networking layer.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "count": {
      "description": "How many top stories to return. Default 10, max 30.",
      "maximum": 30,
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `hacker_news_agent.py` and embedded as the fenced Python below (sha256 1dd72a3c109f5191…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `hacker_news_agent.py` first:

```bash
python3 hacker_news_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 hacker_news_agent.py   # or on stdin
python3 hacker_news_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/hacker_news_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/hacker_news_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/hacker_news/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
hacker_news_agent.py — top stories from Hacker News, via the public Firebase API.

Mirrors the OG local brainstem's hacker_news_agent.py. No API key, no auth.
In Pyodide we fall back to fetch() via JS interop because urllib/requests
need the browser networking layer.
"""

import json
from agents.basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/hacker_news",
    "version": "1.0.0",
    "display_name": "Hacker News",
    "description": "Fetches the top N stories from Hacker News.",
    "author": "RAPP",
    "tags": ["starter", "news", "http"],
    "category": "integrations",
    "quality_tier": "official",
    "requires_env": [],
    # Quick-click prompt the brainstem uses when you tap this agent's card/pill.
    "example_call": "What are the top 5 stories on Hacker News right now?",
}


_HN_TOP = "https://hacker-news.firebaseio.com/v0/topstories.json"
_HN_ITEM = "https://hacker-news.firebaseio.com/v0/item/{}.json"


def _fetch_json(url):
    """GET a URL → dict. Tries Pyodide JS fetch first, falls back to urllib."""
    try:
        from pyodide.http import open_url  # type: ignore
        return json.loads(open_url(url).read())
    except Exception:
        pass
    try:
        import urllib.request
        with urllib.request.urlopen(url, timeout=10) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception as e:
        raise RuntimeError(f"fetch failed: {e}")


class HackerNewsAgent(BasicAgent):
    def __init__(self):
        self.name = "HackerNews"
        self.metadata = {
            "name": self.name,
            "description": (
                "Fetches the current top stories from Hacker News. Returns title, "
                "URL, score, and author for each. Use when the user asks what's "
                "on Hacker News, what's trending in tech, or for news headlines."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "count": {
                        "type": "integer",
                        "description": "How many top stories to return. Default 10, max 30.",
                        "minimum": 1,
                        "maximum": 30,
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        count = max(1, min(30, int(kwargs.get("count", 10) or 10)))
        try:
            top_ids = _fetch_json(_HN_TOP)[:count]
        except Exception as e:
            return json.dumps({"status": "error", "message": str(e)})

        stories = []
        for sid in top_ids:
            try:
                d = _fetch_json(_HN_ITEM.format(sid))
                if not d:
                    continue
                stories.append({
                    "id": sid,
                    "title": d.get("title"),
                    "url": d.get("url") or f"https://news.ycombinator.com/item?id={sid}",
                    "score": d.get("score"),
                    "author": d.get("by"),
                    "comments": d.get("descendants", 0),
                })
            except Exception:
                continue

        # Markdown with proper [title](url) links + HN comments link.
        # The LLM tends to copy this format verbatim; pre-linked here means
        # the rendered chat bubble has clickable titles + comment threads.
        summary_lines = []
        for i, s in enumerate(stories):
            comments_url = f"https://news.ycombinator.com/item?id={s['id']}"
            summary_lines.append(
                f"{i+1}. **[{s['title']}]({s['url']})** "
                f"— {s.get('score', 0)} points, by {s.get('author', '?')} "
                f"· [{s.get('comments', 0)} comments]({comments_url})"
            )
        return json.dumps({
            "status": "success",
            "stories": stories,
            "summary": "Top Hacker News stories:\n\n" + "\n\n".join(summary_lines)
                       + "\n\nWhen presenting these to the user, render the titles as clickable markdown links exactly as written above.",
            "data_slush": {"count": len(stories), "top_url": stories[0]["url"] if stories else None},
        })
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
