---
name: "rar-kody-w-copilot-studio-probe"
description: "Send a message to a DEPLOYED Microsoft Copilot Studio agent over Direct Line and return its reply. Use to test whether a published agent routes and answers correctly (e.g. 'what are the top Hacker News stories?'). Requires COPILOT_DIRECTLINE_TOKEN_ENDPOINT or COPILOT_DIRECTLINE_SECRET."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/copilot_studio_probe_agent", "rar_sha256": "6d84b5cefb5d1a032b208555020f96756bba3c6c0790b1d8544abafc868e1a99", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["copilot-studio", "direct-line", "probe", "testing", "integration", "m365"]}
---

Copilot Studio Probe — drive a DEPLOYED Microsoft Copilot Studio agent over
Direct Line, turning the brainstem into a test client for any published agent.

Given a question, it opens a Direct Line conversation with the deployed agent,
sends the message, waits for the bot to finish replying, and returns the text.
Use it to verify that a deployed agent routes and answers correctly — the runtime
"probe / verify" leg that complements the RAPP -> Copilot Studio forge and deploy
agents (forge -> deploy -> probe).

Connection (no server-side secret needed for a "No authentication" agent):
  set COPILOT_DIRECTLINE_TOKEN_ENDPOINT to the agent's
  Channels > Mobile app > Token Endpoint URL  (or pass token_endpoint=...).
  Alternatively set COPILOT_DIRECTLINE_SECRET (Azure Bot > Direct Line, or the
  Copilot Studio "Web channel security" secret) or pass secret=...
No credentials are stored in this file — everything is read from the environment
or passed at call time.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "query": {
      "description": "The message to send to the deployed Copilot Studio agent.",
      "type": "string"
    },
    "quiet_seconds": {
      "description": "Stop waiting after the bot is silent this long (default 5).",
      "type": "number"
    },
    "secret": {
      "description": "Direct Line secret (else env COPILOT_DIRECTLINE_SECRET).",
      "type": "string"
    },
    "token_endpoint": {
      "description": "Direct Line token endpoint URL (else env COPILOT_DIRECTLINE_TOKEN_ENDPOINT).",
      "type": "string"
    }
  },
  "required": [
    "query"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_probe_agent.py` and embedded as the fenced Python below (sha256 6d84b5cefb5d1a03…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_probe_agent.py` first:

```bash
python3 copilot_studio_probe_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_probe_agent.py   # or on stdin
python3 copilot_studio_probe_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/copilot_studio_probe_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_probe_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/copilot_studio_probe_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Copilot Studio Probe — drive a DEPLOYED Microsoft Copilot Studio agent over
Direct Line, turning the brainstem into a test client for any published agent.

Given a question, it opens a Direct Line conversation with the deployed agent,
sends the message, waits for the bot to finish replying, and returns the text.
Use it to verify that a deployed agent routes and answers correctly — the runtime
"probe / verify" leg that complements the RAPP -> Copilot Studio forge and deploy
agents (forge -> deploy -> probe).

Connection (no server-side secret needed for a "No authentication" agent):
  set COPILOT_DIRECTLINE_TOKEN_ENDPOINT to the agent's
  Channels > Mobile app > Token Endpoint URL  (or pass token_endpoint=...).
  Alternatively set COPILOT_DIRECTLINE_SECRET (Azure Bot > Direct Line, or the
  Copilot Studio "Web channel security" secret) or pass secret=...
No credentials are stored in this file — everything is read from the environment
or passed at call time.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/copilot_studio_probe_agent",
    "version": "1.0.1",
    "display_name": "CopilotStudioProbe",
    "description": "Sends a message to a deployed Copilot Studio agent over Direct Line and returns the bot's reply for runtime verification.",
    "author": "kody-w",
    "tags": ["copilot-studio", "direct-line", "probe", "testing", "integration", "m365"],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": ["COPILOT_DIRECTLINE_TOKEN_ENDPOINT", "COPILOT_DIRECTLINE_SECRET"],
    "dependencies": ["@rapp/basic_agent"],
}

import json
import os
import time
import urllib.error
import urllib.request

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:  # pragma: no cover
        class BasicAgent:  # type: ignore
            def __init__(self, name, metadata):
                self.name = name
                self.metadata = metadata

DL_BASE = "https://directline.botframework.com/v3/directline"


def _http(method, url, token=None, body=None, timeout=40):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode("utf-8", "replace")
            return r.status, (json.loads(raw) if raw.strip() else {})
    except urllib.error.HTTPError as e:
        return e.code, {"_error": e.read().decode("utf-8", "replace")[:300]}
    except Exception as e:  # noqa: BLE001
        return 0, {"_error": str(e)}


class CopilotStudioProbeAgent(BasicAgent):
    def __init__(self):
        self.name = "CopilotStudioProbe"
        self.metadata = {
            "name": self.name,
            "description": (
                "Send a message to a DEPLOYED Microsoft Copilot Studio agent over Direct "
                "Line and return its reply. Use to test whether a published agent routes "
                "and answers correctly (e.g. 'what are the top Hacker News stories?'). "
                "Requires COPILOT_DIRECTLINE_TOKEN_ENDPOINT or COPILOT_DIRECTLINE_SECRET."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "The message to send to the deployed Copilot Studio agent."},
                    "token_endpoint": {"type": "string", "description": "Direct Line token endpoint URL (else env COPILOT_DIRECTLINE_TOKEN_ENDPOINT)."},
                    "secret": {"type": "string", "description": "Direct Line secret (else env COPILOT_DIRECTLINE_SECRET)."},
                    "quiet_seconds": {"type": "number", "description": "Stop waiting after the bot is silent this long (default 5)."},
                },
                "required": ["query"],
            },
        }
        super().__init__(self.name, self.metadata)

    def _get_token(self, token_endpoint, secret):
        if token_endpoint:
            code, r = _http("GET", token_endpoint)
            if code == 200 and r.get("token"):
                return r["token"], None
            return None, "token endpoint HTTP %s: %s" % (code, r.get("_error") or r)
        if secret:
            code, r = _http("POST", DL_BASE + "/tokens/generate", token=secret)
            if code == 200 and r.get("token"):
                return r["token"], None
            return None, "token generate HTTP %s: %s" % (code, r.get("_error") or r)
        return None, ("no connection: set COPILOT_DIRECTLINE_TOKEN_ENDPOINT (or pass "
                      "token_endpoint=), or COPILOT_DIRECTLINE_SECRET (or secret=).")

    def perform(self, **kwargs):
        query = (kwargs.get("query") or "").strip()
        if not query:
            return "CopilotStudioProbe: provide a `query` to send to the deployed agent."
        token_endpoint = kwargs.get("token_endpoint") or os.environ.get("COPILOT_DIRECTLINE_TOKEN_ENDPOINT")
        secret = kwargs.get("secret") or os.environ.get("COPILOT_DIRECTLINE_SECRET")
        quiet = float(kwargs.get("quiet_seconds", 5) or 5)

        token, err = self._get_token(token_endpoint, secret)
        if err:
            return "CopilotStudioProbe: " + err

        code, r = _http("POST", DL_BASE + "/conversations", token=token)
        if code not in (200, 201) or not r.get("conversationId"):
            return "CopilotStudioProbe: start conversation failed (HTTP %s): %s" % (code, r.get("_error") or r)
        conv = r["conversationId"]

        _http("POST", "%s/conversations/%s/activities" % (DL_BASE, conv), token=token,
              body={"type": "message", "from": {"id": "brainstem-probe"}, "text": query, "textFormat": "plain"})

        replies, watermark, deadline, last = [], None, time.time() + 45, time.time()
        while time.time() < deadline:
            url = "%s/conversations/%s/activities" % (DL_BASE, conv)
            if watermark is not None:
                url += "?watermark=%s" % watermark
            code, r = _http("GET", url, token=token)
            if code == 200:
                watermark = r.get("watermark", watermark)
                for a in r.get("activities", []):
                    if a.get("type") == "message" and (a.get("from") or {}).get("role") == "bot":
                        t = (a.get("text") or "").strip()
                        if t:
                            replies.append(t)
                            last = time.time()
            if replies and (time.time() - last) >= quiet:
                break
            time.sleep(1.5)

        if not replies:
            return "CopilotStudioProbe: sent '%s' but the agent returned no reply within the timeout." % query
        return "Deployed Copilot Studio agent replied:\n\n" + "\n\n".join(replies)


if __name__ == "__main__":
    import sys
    a = CopilotStudioProbeAgent()
    print(a.perform(query=(sys.argv[1] if len(sys.argv) > 1 else "what are the top Hacker News stories?")))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
