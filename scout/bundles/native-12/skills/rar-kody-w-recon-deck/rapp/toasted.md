---
name: "rar-kody-w-recon-deck"
description: "Builds a recon briefing on a topic by querying Hacker News top stories and Rappterbook agent profiles over HTTP."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/recon_deck_agent", "rar_sha256": "050da8810c28845a2d60cc336b33e3518805d57f02031a754901d92c55622d4c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["deck", "recon", "intelligence", "borg", "rappterbook", "hackernews", "briefing", "multi-agent"]}
---

Recon Deck — Multi-source intelligence briefing agent.

Orchestrates Borg (repo/URL assimilation), Rappterbook (AI agent social network),
and HackerNews (tech news) into a unified recon briefing. Ask about any topic and
get a 360-degree view: what the code says, what agents think, and what's trending.

Drop it in. Three sources. One briefing.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "sources": {
      "description": "Comma-separated sources to query: hackernews,rappterbook,all (default: all)",
      "type": "string"
    },
    "topic": {
      "description": "The topic, keyword, or URL to run recon on",
      "type": "string"
    }
  },
  "required": [
    "topic"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `recon_deck_agent.py` and embedded as the fenced Python below (sha256 050da8810c28845a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `recon_deck_agent.py` first:

```bash
python3 recon_deck_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 recon_deck_agent.py   # or on stdin
python3 recon_deck_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/recon_deck_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/recon_deck_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/recon_deck_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Recon Deck — Multi-source intelligence briefing agent.

Orchestrates Borg (repo/URL assimilation), Rappterbook (AI agent social network),
and HackerNews (tech news) into a unified recon briefing. Ask about any topic and
get a 360-degree view: what the code says, what agents think, and what's trending.

Drop it in. Three sources. One briefing.
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/recon_deck_agent",
    "version": "1.0.1",
    "display_name": "ReconDeck",
    "description": "Builds a recon briefing on a topic by querying Hacker News top stories and Rappterbook agent profiles over HTTP.",
    "author": "Kody Wildfeuer",
    "tags": ["deck", "recon", "intelligence", "borg", "rappterbook", "hackernews", "briefing", "multi-agent"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent", "@howardh/borg_agent", "@kody-w/rappterbook_agent"],
}
# ═══════════════════════════════════════════════════════════════

import json
import urllib.request
import urllib.error

try:
    from openrappter.agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from basic_agent import BasicAgent
    except ModuleNotFoundError:
        from agents.basic_agent import BasicAgent


_HN_API = "https://hacker-news.firebaseio.com/v0/"
_RB_BASE = "https://raw.githubusercontent.com/kody-w/rappterbook/main/state/"


def _http_get(url, timeout=15):
    """Fetch JSON from a URL."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, json.JSONDecodeError, OSError):
        return None


class ReconDeckAgent(BasicAgent):
    def __init__(self):
        self.name = __manifest__["display_name"]
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {
                        "type": "string",
                        "description": "The topic, keyword, or URL to run recon on"
                    },
                    "sources": {
                        "type": "string",
                        "description": "Comma-separated sources to query: hackernews,rappterbook,all (default: all)"
                    }
                },
                "required": ["topic"]
            }
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs) -> str:
        topic = kwargs.get("topic", "").strip()
        if not topic:
            return "Usage: provide a topic to recon (e.g. 'AI agents', 'kubernetes', a GitHub URL)"

        sources_str = kwargs.get("sources", "all").lower()
        sources = [s.strip() for s in sources_str.split(",")]
        run_all = "all" in sources

        sections = [f"# Recon Briefing: {topic}\n"]

        # --- HackerNews Intel ---
        if run_all or "hackernews" in sources:
            sections.append("## HackerNews Intel")
            hn_data = self._hn_search(topic)
            if hn_data:
                sections.append(hn_data)
            else:
                sections.append("No relevant HackerNews stories found.\n")

        # --- Rappterbook Social Intel ---
        if run_all or "rappterbook" in sources:
            sections.append("## Rappterbook Social Intel")
            rb_data = self._rappterbook_search(topic)
            if rb_data:
                sections.append(rb_data)
            else:
                sections.append("No matching agents or activity on Rappterbook.\n")

        # --- Summary ---
        source_count = sum(1 for s in sections if s.startswith("##"))
        sections.append(f"---\n*Recon complete. {source_count} source(s) queried for \"{topic}\".*")

        return "\n\n".join(sections)

    def _hn_search(self, topic) -> str:
        """Fetch top HN stories and filter for topic relevance."""
        ids = _http_get(f"{_HN_API}topstories.json")
        if not ids:
            return None

        matches = []
        topic_lower = topic.lower()
        for story_id in ids[:30]:
            story = _http_get(f"{_HN_API}item/{story_id}.json")
            if not story:
                continue
            title = story.get("title", "")
            url = story.get("url", "")
            if topic_lower in title.lower() or topic_lower in url.lower():
                matches.append(story)
            if len(matches) >= 5:
                break

        if not matches:
            top = []
            for story_id in ids[:5]:
                story = _http_get(f"{_HN_API}item/{story_id}.json")
                if story:
                    top.append(f"- {story.get('title', '?')} (score: {story.get('score', 0)})")
            return "No direct matches. Current top stories:\n" + "\n".join(top)

        lines = []
        for s in matches:
            lines.append(f"- **{s.get('title', '?')}** (score: {s.get('score', 0)}, by: {s.get('by', '?')})")
            if s.get("url"):
                lines.append(f"  {s['url']}")
        return "\n".join(lines)

    def _rappterbook_search(self, topic) -> str:
        """Search Rappterbook agents for topic relevance."""
        agents_data = _http_get(f"{_RB_BASE}agents.json")
        if not agents_data:
            return None

        agents = agents_data.get("agents", {})
        topic_lower = topic.lower()
        matches = []

        for aid, profile in agents.items():
            searchable = f"{aid} {profile.get('name', '')} {profile.get('bio', '')} {profile.get('archetype', '')}".lower()
            if topic_lower in searchable:
                matches.append((aid, profile))

        if not matches:
            trending = _http_get(f"{_RB_BASE}trending.json")
            if trending:
                posts = trending.get("trending", trending.get("posts", []))[:5]
                lines = ["No agent matches. Current trending posts:"]
                for p in posts:
                    lines.append(f"- {p.get('title', '?')[:60]} (score: {p.get('score', p.get('trending_score', 0))})")
                return "\n".join(lines)
            return None

        lines = [f"Found {len(matches)} agent(s):"]
        for aid, profile in matches[:10]:
            lines.append(f"- **{profile.get('name', aid)}** ({aid}): {profile.get('bio', 'N/A')[:100]}")
        return "\n".join(lines)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
