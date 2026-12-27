---
name: "rar-kody-w-rappterpedia"
description: "Generates wiki articles, forum threads, and replies for the Rappterpedia knowledge base from rules-as-data templates."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rappterpedia_agent", "rar_sha256": "078d5bbb37e91cb052e9cfdc540aa5024d6a573f0be14df860c7df4c4ba08f69", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.1", "author": "Kody Wildfeuer", "tags": ["wiki", "forum", "content", "community", "rappterpedia", "engine"]}
---

Rappterpedia Agent — Community wiki & forum content engine for the RAPP ecosystem.

Generates wiki articles, forum threads, and replies using rules-as-data templates.
Can be harnessed by the Virtual Brainstem or any CommunityRAPP runtime to pump
high-quality, contextual content into the Rappterpedia knowledge base.

Operations:
  - search:            Search articles and threads by keyword
  - generate_article:  Generate a wiki article from rules-as-data templates
  - generate_thread:   Generate a forum thread with replies
  - list_articles:     List existing wiki articles (optionally by category)
  - list_threads:      List existing forum threads (optionally by channel)
  - generate_burst:    Generate multiple articles and threads in one call
  - export:            Export all generated content as JSON
  - stats:             Show content generation statistics

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "category": {
      "description": "Filter by category/channel",
      "type": "string"
    },
    "count": {
      "description": "Number of items to generate (for burst)",
      "type": "integer"
    },
    "operation": {
      "description": "The operation to perform",
      "enum": [
        "search",
        "generate_article",
        "generate_thread",
        "list_articles",
        "list_threads",
        "generate_burst",
        "export",
        "stats"
      ],
      "type": "string"
    },
    "query": {
      "description": "Search query (for search operation)",
      "type": "string"
    },
    "topic": {
      "description": "Optional topic hint for generation",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rappterpedia_agent.py` and embedded as the fenced Python below (sha256 078d5bbb37e91cb0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rappterpedia_agent.py` first:

```bash
python3 rappterpedia_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rappterpedia_agent.py   # or on stdin
python3 rappterpedia_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rappterpedia_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rappterpedia_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rappterpedia_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Rappterpedia Agent — Community wiki & forum content engine for the RAPP ecosystem.

Generates wiki articles, forum threads, and replies using rules-as-data templates.
Can be harnessed by the Virtual Brainstem or any CommunityRAPP runtime to pump
high-quality, contextual content into the Rappterpedia knowledge base.

Operations:
  - search:            Search articles and threads by keyword
  - generate_article:  Generate a wiki article from rules-as-data templates
  - generate_thread:   Generate a forum thread with replies
  - list_articles:     List existing wiki articles (optionally by category)
  - list_threads:      List existing forum threads (optionally by channel)
  - generate_burst:    Generate multiple articles and threads in one call
  - export:            Export all generated content as JSON
  - stats:             Show content generation statistics
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/rappterpedia_agent",
    "version": "1.1.1",
    "display_name": "RappterpediaAgent",
    "description": "Generates wiki articles, forum threads, and replies for the Rappterpedia knowledge base from rules-as-data templates.",
    "author": "Kody Wildfeuer",
    "tags": ["wiki", "forum", "content", "community", "rappterpedia", "engine"],
    "category": "productivity",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import json
import os
import random
from datetime import datetime, timezone
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ARTICLE RULES — data-driven wiki article generation
# Adding new article types = adding a dict entry, zero code changes
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ARTICLE_RULES = {
    "agent_deep_dive": {
        "category": "agents",
        "weight": 6,
        "tags": ["agent", "deep-dive", "reference"],
        "titles": [
            "Deep Dive: {agent_display} — What It Does and How to Use It",
            "Understanding {agent_display}: A Complete Guide",
            "{agent_display} Explained: From Install to Production",
        ],
        "sections": [
            ("Overview", [
                "**{agent_display}** (`{agent_name}`) is a {category} agent in the RAPP registry. {description}\n\nPublished by `{publisher}`, it's at version {version} with **{quality_tier}** quality tier.",
            ]),
            ("Installation", [
                "### From the Agent Store\n\nBrowse to the agent card and download the `.py` file. Drop it into your `agents/` folder.\n\n### Direct Fetch\n\n```bash\ncurl -O https://raw.githubusercontent.com/kody-w/RAR/main/agents/{agent_path}\n```\n\n### From Chat\n\nAsk the RAPP Remote Agent: *\"Install {agent_name}\"*",
            ]),
            ("How It Works", [
                "{agent_display} inherits from `BasicAgent` and implements `perform(**kwargs)`. Call it with your parameters and get a string result back. Tags: {tag_list}.",
            ]),
        ],
    },
    "how_to_guide": {
        "category": "getting-started",
        "weight": 5,
        "tags": ["howto", "guide", "tutorial"],
        "titles": [
            "How To: {topic}",
            "Step-by-Step: {topic}",
            "A Beginner's Guide to {topic}",
        ],
        "sections": [
            ("What You'll Learn", [
                "This guide walks you through **{topic_lower}**. By the end you'll understand the key concepts and be ready to apply them.",
            ]),
            ("Prerequisites", [
                "- Python 3.11+\n- A text editor\n- The RAPP repo cloned or forked\n- About 15 minutes",
            ]),
        ],
        "topics": [
            "Writing Your First Agent", "The __manifest__ Dict — Every Field Explained",
            "Testing Agents Locally Before Publishing", "Using the Agent Workbench",
            "Publishing to the RAPP Registry", "Agent Versioning with Semver",
            "Debugging Common Manifest Errors", "The Single-File Principle and Why It Matters",
            "Working with the Agent Store Offline", "Setting Up Environment Variables for Agents",
            "Forking RAPP for Your Organization", "Creating Integration Agents for External APIs",
        ],
    },
    "best_practice": {
        "category": "best-practices",
        "weight": 4,
        "tags": ["best-practices", "patterns", "quality"],
        "titles": [
            "Best Practice: {topic}",
            "Pattern: {topic}",
            "Do This, Not That: {topic}",
        ],
        "sections": [
            ("The Pattern", [
                "This article covers a proven pattern for **{topic_lower}** in the RAPP ecosystem.",
            ]),
            ("Why It Matters", [
                "Agents that follow this pattern get higher community ratings, faster tier promotion, and fewer issues in production.",
            ]),
        ],
        "topics": [
            "Error Handling in perform()", "Writing Descriptive Manifest Metadata",
            "Graceful Degradation Without API Keys", "Keeping Agents Under 200 Lines",
            "Testing Agents Before Submission", "Returning Structured Data as Strings",
        ],
    },
    "troubleshooting": {
        "category": "troubleshooting",
        "weight": 3,
        "tags": ["troubleshooting", "debugging", "errors"],
        "titles": [
            "Troubleshooting: {topic}",
            "Fix: {topic}",
            "Why Your Agent {topic} (And How to Fix It)",
        ],
        "sections": [
            ("Symptoms", [
                "You'll encounter this when building or testing agents. The typical symptom is an error or unexpected behavior.",
            ]),
            ("Solution", [
                "1. Check your `__manifest__` for syntax errors\n2. Run `python build_registry.py` locally\n3. Run `pytest tests/test_agent_contract.py -k \"your-agent\"`\n4. Compare against the template in CONTRIBUTING.md",
            ]),
        ],
        "topics": [
            "Fails build_registry.py Validation", "perform() Returns None Instead of String",
            "Manifest Not Found by AST Parser", "display_name Mismatch Error",
            "Agent Works Locally but Fails CI", "Agent File Not Discovered by Registry",
        ],
    },
    "architecture_explainer": {
        "category": "architecture",
        "weight": 3,
        "tags": ["architecture", "internals", "technical"],
        "titles": [
            "Architecture: {topic}",
            "How {topic} Works in RAPP",
            "Inside RAPP: {topic}",
        ],
        "sections": [
            ("Overview", [
                "This article explains **{topic_lower}** — a core architectural decision in RAPP. Understanding this helps you build better agents.",
            ]),
        ],
        "topics": [
            "AST-Based Manifest Extraction", "The Registry Build Pipeline",
            "GitHub Issues as an API", "The Federation Protocol",
            "Zero-Dependency Web Store Architecture", "Contract Testing with Pytest",
        ],
    },
}


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# THREAD RULES — data-driven forum thread generation
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

THREAD_RULES = {
    "help_question": {
        "channel": "help", "weight": 6,
        "titles": ["How do I {action}?", "Help: {action}", "Quick question about {action}"],
        "bodies": [
            "I'm trying to {action_lower} but I'm stuck. Has anyone done this?",
            "Probably basic but — how do I {action_lower}? Still learning the ropes.",
        ],
        "actions": [
            "test my agent locally before submitting", "add environment variables to my agent",
            "get my agent promoted to verified", "debug why build_registry.py rejects my manifest",
            "handle missing API keys gracefully", "use the Agent Workbench in the browser",
            "run pytest for just my agent", "install agents from chat using the remote agent",
            "write an agent that calls an external REST API",
        ],
    },
    "discussion": {
        "channel": "general", "weight": 5,
        "titles": ["What's your experience with {topic}?", "Thoughts on {topic}?", "The case for {topic}"],
        "bodies": ["Curious what the community thinks about {topic_lower}.", "What's worked for you with {topic_lower}?"],
        "topics": [
            "the single-file principle", "the Holo card system", "federation for enterprise",
            "agent testing tooling", "community quality standards", "documentation best practices",
        ],
    },
    "showcase": {
        "channel": "showcase", "weight": 4,
        "titles": ["Just published: {agent_display}", "Showcase: {agent_display}", "My first agent: {agent_display}"],
        "bodies": [
            "Excited to share **{agent_display}** (`{agent_name}`)! {description}\n\nFeedback welcome!",
            "Just got **{agent_display}** published. A {category} agent that {description_lower}.\n\nCheck it out on the Agent Store!",
        ],
    },
    "idea": {
        "channel": "ideas", "weight": 3,
        "titles": ["Idea: {idea}", "Feature request: {idea}", "What if we had {idea}?"],
        "bodies": ["I think {idea_lower} would make RAPP significantly better."],
        "ideas": [
            "an agent dependency graph visualizer", "automatic Holo card generation on publish",
            "agent analytics with download counts", "a diff view for version updates",
            "cross-instance agent search", "periodic community build challenges",
        ],
    },
}


REPLY_RULES = {
    "helpful_answer": {
        "weight": 6,
        "templates": [
            "Here's what worked for me:\n\n1. Check your `__manifest__`\n2. Run `python build_registry.py` locally\n3. Check the wiki for more details\n\nHope that helps!",
            "I had the same issue. The fix was to check the manifest fields match what the AST parser expects.",
            "Short answer: the key thing is that the registry builder uses AST parsing, not imports. Your code structure matters.",
        ],
    },
    "agree": {
        "weight": 4,
        "templates": ["Totally agree. Same experience.", "+1 on this.", "This. Someone needed to say it."],
    },
    "share_experience": {
        "weight": 5,
        "templates": [
            "I built something similar. Keep `perform()` focused on one thing and return clean strings.",
            "The single-file constraint actually makes things simpler. You stop overthinking architecture.",
            "From my experience publishing agents: reading other people's code teaches you more than docs.",
        ],
    },
    "constructive_feedback": {
        "weight": 3,
        "templates": [
            "Nice work! Consider adding more tags for discoverability.",
            "Looks solid. Have you thought about handling missing API keys gracefully?",
            "Good start! Look at how `@kody-w/context_memory.py` handles similar patterns — clean reference.",
        ],
    },
}


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# AUTHORS — simulated community members
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

AUTHORS = [
    "AgentSmith", "RAPPBuilder", "CodeForge", "SingleFileDevotee",
    "ManifestMaster", "PyAgent", "RegistryRunner", "HoloDeckEng",
    "FederationFan", "WorkbenchWizard", "PipelinePro", "IntegrationDev",
]


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ENGINE CORE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def _uid():
    return f"{int(datetime.now(timezone.utc).timestamp())}-{random.randint(1000,9999)}"

def _pick_weighted(rules):
    names = list(rules.keys())
    weights = [rules[n]["weight"] for n in names]
    chosen = random.choices(names, weights=weights, k=1)[0]
    return chosen, rules[chosen]

def _fill(template, ctx):
    try:
        return template.format(**ctx)
    except (KeyError, IndexError):
        return template

def _load_registry():
    """Load agents from registry.json for real agent data."""
    reg_path = Path(__file__).parent.parent / "registry.json"
    if not reg_path.exists():
        return []
    with open(reg_path) as f:
        data = json.load(f)
    return data.get("agents", [])

def _agent_context(agent):
    name = agent.get("name", "@unknown/unknown")
    pub = name.split("/")[0].lstrip("@") if "/" in name else "unknown"
    tags = agent.get("tags", [])
    return {
        "agent_name": name,
        "agent_display": agent.get("display_name", name),
        "description": agent.get("description", "An agent in the RAPP registry."),
        "description_lower": agent.get("description", "").lower().rstrip("."),
        "publisher": f"@{pub}", "publisher_slug": pub,
        "category": agent.get("category", "community"),
        "quality_tier": agent.get("quality_tier", "community"),
        "version": agent.get("version", "1.0.0"),
        "agent_path": agent.get("_file", f"@{pub}/{name.split('/')[-1]}.py"),
        "tag_list": ", ".join(tags) if tags else "none",
        "tags": tags,
    }


class RappterpediaAgent(BasicAgent):
    def __init__(self):
        self.name = __manifest__["display_name"]
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "description": "The operation to perform",
                        "enum": [
                            "search", "generate_article", "generate_thread",
                            "list_articles", "list_threads",
                            "generate_burst", "export", "stats",
                        ],
                    },
                    "query": {
                        "type": "string",
                        "description": "Search query (for search operation)",
                    },
                    "category": {
                        "type": "string",
                        "description": "Filter by category/channel",
                    },
                    "count": {
                        "type": "integer",
                        "description": "Number of items to generate (for burst)",
                    },
                    "topic": {
                        "type": "string",
                        "description": "Optional topic hint for generation",
                    },
                },
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)
        self._articles = []
        self._threads = []
        self._agents = _load_registry()
        self._tick = 0

    def perform(self, **kwargs):
        """Dispatch to operation handlers."""
        operation = kwargs.get("operation", "stats")
        handlers = {
            "search": self._search,
            "generate_article": self._generate_article,
            "generate_thread": self._generate_thread,
            "list_articles": self._list_articles,
            "list_threads": self._list_threads,
            "generate_burst": self._generate_burst,
            "export": self._export,
            "stats": self._stats,
        }
        handler = handlers.get(operation)
        if not handler:
            return f"Unknown operation: {operation}. Available: {', '.join(handlers.keys())}"
        return handler(kwargs)

    # ── Operations ────────────────────────────────────

    def _search(self, params):
        query = params.get("query", "").lower()
        if not query:
            return "Please provide a 'query' parameter to search."
        results = []
        for a in self._articles:
            text = (a["title"] + " " + a["content"] + " " + " ".join(a.get("tags", []))).lower()
            if query in text:
                results.append(f"[WIKI] {a['title']} ({a['category']})")
        for t in self._threads:
            text = (t["title"] + " " + t["content"]).lower()
            if query in text:
                results.append(f"[FORUM] {t['title']} ({t['channel']})")
        if not results:
            return f"No results found for '{query}'."
        return f"Found {len(results)} results:\n\n" + "\n".join(results[:20])

    def _generate_article(self, params):
        self._tick += 1
        rule_name, rule = _pick_weighted(ARTICLE_RULES)
        ctx = {"tick": self._tick}

        topic = params.get("topic", "")
        if topic:
            ctx.update({"topic": topic, "topic_lower": topic.lower()})
        elif rule_name in ("agent_deep_dive", ) and self._agents:
            agent = random.choice(self._agents)
            ctx.update(_agent_context(agent))
        elif "topics" in rule:
            chosen = random.choice(rule["topics"])
            ctx.update({"topic": chosen, "topic_lower": chosen.lower()})

        title = _fill(random.choice(rule["titles"]), ctx)
        parts = []
        for heading, templates in rule["sections"]:
            body = _fill(random.choice(templates), ctx)
            parts.append(f"## {heading}\n\n{body}")
        content = "\n\n".join(parts)

        article = {
            "id": _uid(), "title": title, "category": rule["category"],
            "tags": rule.get("tags", []), "content": content,
            "author": random.choice(AUTHORS), "created": _now(), "updated": _now(),
        }
        self._articles.append(article)
        return f"Generated wiki article:\n\nTitle: {title}\nCategory: {rule['category']}\nAuthor: {article['author']}\n\n{content}"

    def _generate_thread(self, params):
        self._tick += 1
        rule_name, rule = _pick_weighted(THREAD_RULES)
        ctx = {"tick": self._tick}

        if rule_name == "showcase" and self._agents:
            ctx.update(_agent_context(random.choice(self._agents)))
        elif rule_name == "help_question":
            action = random.choice(rule["actions"])
            ctx.update({"action": action, "action_lower": action.lower()})
        elif rule_name == "idea":
            idea = random.choice(rule["ideas"])
            ctx.update({"idea": idea, "idea_lower": idea.lower()})
        elif "topics" in rule:
            ctx.update({"topic": random.choice(rule["topics"]), "topic_lower": random.choice(rule["topics"]).lower()})

        title = _fill(random.choice(rule["titles"]), ctx)
        body = _fill(random.choice(rule["bodies"]), ctx)

        replies = []
        for _ in range(random.randint(1, 3)):
            rn, rr = _pick_weighted(REPLY_RULES)
            replies.append({
                "id": _uid(), "author": random.choice(AUTHORS),
                "content": random.choice(rr["templates"]), "created": _now(),
            })

        thread = {
            "id": _uid(), "title": title, "channel": rule["channel"],
            "content": body, "author": random.choice(AUTHORS),
            "created": _now(), "updated": _now(),
            "votes": random.randint(1, 12), "replies": replies,
        }
        self._threads.append(thread)

        reply_text = "\n".join(f"  - {r['author']}: {r['content'][:60]}..." for r in replies)
        return f"Generated forum thread:\n\nTitle: {title}\nChannel: {rule['channel']}\nAuthor: {thread['author']}\nReplies: {len(replies)}\n\n{body}\n\nReplies:\n{reply_text}"

    def _list_articles(self, params):
        cat = params.get("category", "")
        filtered = [a for a in self._articles if not cat or a["category"] == cat]
        if not filtered:
            return "No articles found." + (f" (category: {cat})" if cat else "")
        lines = [f"- [{a['category']}] {a['title']} (by {a['author']})" for a in filtered]
        return f"{len(filtered)} articles:\n\n" + "\n".join(lines)

    def _list_threads(self, params):
        chan = params.get("category", "")  # accept 'category' as alias for channel
        filtered = [t for t in self._threads if not chan or t["channel"] == chan]
        if not filtered:
            return "No threads found." + (f" (channel: {chan})" if chan else "")
        lines = [f"- [{t['channel']}] {t['title']} ({len(t.get('replies',[]))} replies)" for t in filtered]
        return f"{len(filtered)} threads:\n\n" + "\n".join(lines)

    def _generate_burst(self, params):
        count = int(params.get("count", 5))
        results = []
        for _ in range(count):
            if random.random() < 0.5:
                r = self._generate_article(params)
                results.append("ARTICLE: " + r.split("\n")[2] if len(r.split("\n")) > 2 else r[:80])
            else:
                r = self._generate_thread(params)
                results.append("THREAD: " + r.split("\n")[2] if len(r.split("\n")) > 2 else r[:80])
        return f"Burst complete: generated {count} items.\n\n" + "\n".join(results)

    def _export(self, params):
        export = {
            "version": "1.0",
            "exported": _now(),
            "articles": self._articles,
            "threads": self._threads,
            "stats": {
                "total_articles": len(self._articles),
                "total_threads": len(self._threads),
                "total_replies": sum(len(t.get("replies", [])) for t in self._threads),
            },
        }
        return json.dumps(export, indent=2)

    def _stats(self, params):
        total_replies = sum(len(t.get("replies", [])) for t in self._threads)
        categories = {}
        for a in self._articles:
            categories[a["category"]] = categories.get(a["category"], 0) + 1
        channels = {}
        for t in self._threads:
            channels[t["channel"]] = channels.get(t["channel"], 0) + 1

        cat_lines = "\n".join(f"  - {k}: {v}" for k, v in sorted(categories.items()))
        chan_lines = "\n".join(f"  - {k}: {v}" for k, v in sorted(channels.items()))

        return (
            f"Rappterpedia Stats\n"
            f"==================\n"
            f"Wiki Articles: {len(self._articles)}\n"
            f"Forum Threads: {len(self._threads)}\n"
            f"Total Replies:  {total_replies}\n"
            f"Registry Agents: {len(self._agents)}\n\n"
            f"Articles by Category:\n{cat_lines}\n\n"
            f"Threads by Channel:\n{chan_lines}"
        )


# ── Standalone execution ─────────────────────────────
if __name__ == "__main__":
    agent = RappterpediaAgent()
    print(agent.perform(operation="stats"))
    print()
    print(agent.perform(operation="generate_article"))
    print()
    print(agent.perform(operation="generate_thread"))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
