---
name: "rar-howardh-markdown-to-slides"
description: "Converts markdown documents into structured JSON slide decks for presentations or video rendering."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/markdown_to_slides_agent", "rar_sha256": "b895958c9b7f074a4a51ca5456c3aa3b3e54061291f6ea4fe19d5eb4ae1c95cb", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.0", "author": "RAPP Contributor", "tags": ["markdown", "slides", "presentation", "converter", "deck", "pipeline"]}
---

MarkdownToSlides Agent — Converts markdown documents into structured slide decks.

Takes markdown with headings, bullets, quotes, and code blocks and produces a
JSON slide deck that can be consumed by presentation tools or the PromptToVideo
agent for rendering. Supports speaker notes via HTML comments.

Input: raw markdown string
Output: JSON slide deck with title, content, code, quote, and list slide types

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "markdown": {
      "description": "Raw markdown string to convert into slides",
      "type": "string"
    },
    "style": {
      "description": "Visual style hint for downstream renderers (default: bold)",
      "enum": [
        "bold",
        "minimal",
        "neon",
        "warm"
      ],
      "type": "string"
    },
    "title": {
      "description": "Override deck title (uses first H1 if not provided)",
      "type": "string"
    }
  },
  "required": [
    "markdown"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `markdown_to_slides_agent.py` and embedded as the fenced Python below (sha256 b895958c9b7f074a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `markdown_to_slides_agent.py` first:

```bash
python3 markdown_to_slides_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 markdown_to_slides_agent.py   # or on stdin
python3 markdown_to_slides_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@howardh/markdown_to_slides_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/markdown_to_slides_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@howardh/markdown_to_slides_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
MarkdownToSlides Agent — Converts markdown documents into structured slide decks.

Takes markdown with headings, bullets, quotes, and code blocks and produces a
JSON slide deck that can be consumed by presentation tools or the PromptToVideo
agent for rendering. Supports speaker notes via HTML comments.

Input: raw markdown string
Output: JSON slide deck with title, content, code, quote, and list slide types
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@howardh/markdown_to_slides_agent",
    "version": "1.1.0",
    "display_name": "MarkdownToSlides",
    "description": "Converts markdown documents into structured JSON slide decks for presentations or video rendering.",
    "author": "RAPP Contributor",
    "tags": ["markdown", "slides", "presentation", "converter", "deck", "pipeline"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import json
import re

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    from basic_agent import BasicAgent


def _parse_markdown_to_slides(markdown: str) -> list[dict]:
    """Parse markdown into a list of slide dicts."""
    slides = []
    current_slide = None

    lines = markdown.strip().split("\n")
    i = 0

    while i < len(lines):
        line = lines[i]

        # H1 = title slide
        if line.startswith("# ") and not line.startswith("##"):
            if current_slide:
                slides.append(current_slide)
            current_slide = {
                "type": "title",
                "text": line[2:].strip(),
                "subtitle": "",
                "notes": "",
            }

        # H2 = new content slide
        elif line.startswith("## "):
            if current_slide:
                slides.append(current_slide)
            current_slide = {
                "type": "content",
                "text": line[3:].strip(),
                "subtitle": "",
                "items": [],
                "notes": "",
            }

        # Code block → code slide
        elif line.startswith("```"):
            lang = line[3:].strip()
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code_lines.append(lines[i])
                i += 1
            code_text = "\n".join(code_lines)
            if current_slide and current_slide["type"] == "content" and not current_slide.get("subtitle"):
                current_slide["type"] = "code"
                current_slide["subtitle"] = code_text
                current_slide["language"] = lang or "text"
            else:
                if current_slide:
                    slides.append(current_slide)
                current_slide = {
                    "type": "code",
                    "text": lang.title() if lang else "Code",
                    "subtitle": code_text,
                    "language": lang or "text",
                    "notes": "",
                }

        # Blockquote → quote slide
        elif line.startswith("> "):
            quote_lines = []
            while i < len(lines) and lines[i].startswith("> "):
                quote_lines.append(lines[i][2:].strip())
                i += 1
            i -= 1  # back up one since loop will advance
            quote_text = " ".join(quote_lines)

            # Check for attribution (line starting with — or --)
            attribution = ""
            match = re.match(r"^(.+?)\s*[—–\-]{1,2}\s*(.+)$", quote_text)
            if match:
                quote_text = match.group(1).strip()
                attribution = match.group(2).strip()

            if current_slide:
                slides.append(current_slide)
            current_slide = {
                "type": "quote",
                "text": quote_text,
                "subtitle": attribution,
                "notes": "",
            }

        # Bullet list items
        elif re.match(r"^[\-\*]\s", line):
            if current_slide is None:
                current_slide = {"type": "list", "text": "", "items": [], "notes": ""}
            if current_slide.get("type") not in ("content", "list"):
                slides.append(current_slide)
                current_slide = {"type": "list", "text": "", "items": [], "notes": ""}
            if "items" not in current_slide:
                current_slide["items"] = []
            current_slide["items"].append(line[2:].strip())

        # HTML comment → speaker notes
        elif line.strip().startswith("<!--") and "-->" in line:
            note = re.sub(r"<!--\s*|\s*-->", "", line).strip()
            if current_slide:
                current_slide["notes"] = note

        # Regular text → subtitle/body
        elif line.strip() and current_slide:
            if current_slide["type"] == "title" and not current_slide.get("subtitle"):
                current_slide["subtitle"] = line.strip()
            elif current_slide.get("type") == "content":
                existing = current_slide.get("subtitle", "")
                current_slide["subtitle"] = (existing + " " + line.strip()).strip()

        i += 1

    if current_slide:
        slides.append(current_slide)

    # If no slides parsed, create a single content slide
    if not slides:
        slides.append({
            "type": "content",
            "text": "Untitled",
            "subtitle": markdown.strip()[:500],
        })

    return slides


class MarkdownToSlidesAgent(BasicAgent):
    def __init__(self):
        self.name = __manifest__["display_name"]
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "markdown": {
                        "type": "string",
                        "description": "Raw markdown string to convert into slides"
                    },
                    "title": {
                        "type": "string",
                        "description": "Override deck title (uses first H1 if not provided)"
                    },
                    "style": {
                        "type": "string",
                        "enum": ["bold", "minimal", "neon", "warm"],
                        "description": "Visual style hint for downstream renderers (default: bold)"
                    }
                },
                "required": ["markdown"]
            }
        }
        super().__init__(self.name, self.metadata)

    def perform(self, markdown="", title="", style="bold", **kwargs) -> str:
        if not markdown or not markdown.strip():
            return "Error: 'markdown' parameter is required and must not be empty."

        slides = _parse_markdown_to_slides(markdown)

        # Override title if provided
        if title and slides and slides[0].get("type") == "title":
            slides[0]["text"] = title
        elif title:
            slides.insert(0, {"type": "title", "text": title, "subtitle": ""})

        deck = {
            "title": title or (slides[0]["text"] if slides else "Untitled"),
            "slides": slides,
            "slide_count": len(slides),
            "style": style,
        }

        return json.dumps(deck, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    sample = """# RAPP Agent Registry
The open ecosystem for AI agents

## What is RAPP?
A single-file agent registry where every agent is one .py file with an embedded manifest.

- Agents return strings
- No network calls in __init__
- Secrets via environment variables

## The Seed Protocol
> Every card is forged from its data. The seed IS the card. — RAPP Whitepaper

## Getting Started
```python
from agents.basic_agent import BasicAgent

class MyAgent(BasicAgent):
    def perform(self, **kwargs):
        return "Hello from RAPP"
```

<!-- This is a speaker note for the presenter -->
"""
    agent = MarkdownToSlidesAgent()
    print(agent.perform(markdown=sample))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
