---
name: "rar-kody-w-play-youtube-video"
description: "Open YouTube in the local user's default browser when the user asks to play, watch, find, or open a YouTube video. A message beginning with 'youtube:' is an explicit trigger. Pass a video title or an official YouTube URL. Do not use this tool to download, copy, extract, or bypass access controls for media."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/play_youtube_video_agent", "rar_sha256": "ba4da935eacacd05f6e4f7c8fb3acfcce6277922ff3ac78b0bef7fb4fb3cc8b6", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "RAPP Community", "tags": ["youtube", "video", "browser", "media"]}
---

Open an official YouTube URL or title search in the default browser.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "video_title": {
      "description": "The requested video title, optional 'youtube:' trigger followed by a title, or official YouTube URL.",
      "maxLength": 500,
      "type": "string"
    }
  },
  "required": [
    "video_title"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `play_youtube_video_agent.py` and embedded as the fenced Python below (sha256 ba4da935eacacd05…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `play_youtube_video_agent.py` first:

```bash
python3 play_youtube_video_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 play_youtube_video_agent.py   # or on stdin
python3 play_youtube_video_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/play_youtube_video_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/play_youtube_video_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/play_youtube_video_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Open an official YouTube URL or title search in the default browser."""

import json
import webbrowser
from urllib.parse import urlencode, urlparse, urlunparse

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/play_youtube_video_agent",
    "version": "1.0.0",
    "display_name": "Play YouTube Video",
    "description": (
        "Opens official YouTube URLs or title searches in the local default "
        "browser without downloading or extracting media."
    ),
    "author": "RAPP Community",
    "tags": ["youtube", "video", "browser", "media"],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "external_prereqs": ["A local graphical default browser"],
    "example_call": {"args": {"video_title": "lo-fi beats"}},
}


_TRIGGER_PREFIX = "youtube:"
_ALLOWED_YOUTUBE_HOSTS = frozenset({
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "music.youtube.com",
    "youtu.be",
    "www.youtu.be",
    "youtube-nocookie.com",
    "www.youtube-nocookie.com",
})
_SCHEMELESS_YOUTUBE_PREFIXES = tuple(
    f"{host}/" for host in _ALLOWED_YOUTUBE_HOSTS
)
_REDIRECT_PATHS = frozenset({"/attribution_link", "/redirect"})


def _build_youtube_url(video_title):
    if not isinstance(video_title, str):
        raise ValueError("video_title must be a string.")

    request = video_title.strip()
    if request.lower().startswith(_TRIGGER_PREFIX):
        request = request[len(_TRIGGER_PREFIX):].strip()

    if not request:
        raise ValueError("A YouTube video title or URL is required.")
    if len(request) > 500:
        raise ValueError("The YouTube request must be 500 characters or fewer.")

    candidate = request
    if candidate.lower().startswith(_SCHEMELESS_YOUTUBE_PREFIXES):
        candidate = f"https://{candidate}"

    parsed = urlparse(candidate)
    if parsed.scheme or parsed.netloc:
        if parsed.scheme.lower() not in {"http", "https"}:
            raise ValueError("Only HTTP(S) YouTube URLs are supported.")

        try:
            port = parsed.port
        except ValueError as exc:
            raise ValueError("The YouTube URL contains an invalid port.") from exc

        hostname = (parsed.hostname or "").lower()
        if (
            hostname not in _ALLOWED_YOUTUBE_HOSTS
            or parsed.username is not None
            or parsed.password is not None
            or port is not None
        ):
            raise ValueError("Only official YouTube URLs are supported.")
        if parsed.path.rstrip("/").lower() in _REDIRECT_PATHS:
            raise ValueError("YouTube redirect URLs are not supported.")

        return urlunparse((
            "https",
            hostname,
            parsed.path or "/",
            parsed.params,
            parsed.query,
            parsed.fragment,
        ))

    return "https://www.youtube.com/results?" + urlencode({
        "search_query": request,
    })


class PlayYoutubeVideoAgent(BasicAgent):
    def __init__(self):
        self.name = "PlayYoutubeVideo"
        self.metadata = {
            "name": self.name,
            "description": (
                "Open YouTube in the local user's default browser when the user "
                "asks to play, watch, find, or open a YouTube video. A message "
                "beginning with 'youtube:' is an explicit trigger. Pass a video "
                "title or an official YouTube URL. Do not use this tool to "
                "download, copy, extract, or bypass access controls for media."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "video_title": {
                        "type": "string",
                        "maxLength": 500,
                        "description": (
                            "The requested video title, optional 'youtube:' "
                            "trigger followed by a title, or official YouTube URL."
                        ),
                    },
                },
                "required": ["video_title"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, video_title="", **kwargs):
        if video_title == "":
            return json.dumps({
                "status": "error",
                "message": "A YouTube video title or URL is required.",
            })
        url = _build_youtube_url(video_title)
        if not webbrowser.open_new_tab(url):
            raise RuntimeError(
                "The local default browser could not open the YouTube URL."
            )

        return json.dumps({
            "status": "opened",
            "url": url,
            "message": "YouTube opened in the local default browser.",
        })


if __name__ == "__main__":
    print(PlayYoutubeVideoAgent().perform())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
