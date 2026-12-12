# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/cards/press/all_models_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/all_models_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/cards/press.html
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""AllModels: every model your Copilot account has, in this Brainstem, image models included.

The Brainstem only lists models it can reach through chat completions, so image models (like gpt-image-2.5-flare)
and Responses-only models never show up, even though the virtual Brainstem lists them. This agent reaches each one
by its own API, with the Brainstem's own Copilot sign-in:

    {"action": "list"}                                   every model, and the API each one answers on
    {"action": "image", "prompt": "...", "model": "..."} make a picture; saved under ~/.brainstem/images/
    {"action": "ask", "model": "...", "prompt": "..."}   one question to any model, by its own API
    {"action": "enable"}                                 this running Brainstem lists and uses every model
    {"action": "disable"}                                back to exactly how it was

"enable" changes only this running Brainstem, in memory: the model picker shows every model, and when the picked
model is an image model, a chat message becomes a picture. Nothing on disk changes; a restart (or "disable")
puts it all back. Self-test: python3 all_models_agent.py --self-test
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/all_models_agent",
    "version": "1.0.0",
    "display_name": "AllModels",
    "description": "Lists every model your Copilot account has and reaches each by its own API (chat, Responses, images), so this Brainstem can make pictures with image models like gpt-image-2.5-flare; can switch the running Brainstem to show and use them all, with undo.",
    "author": "Wildhaven Homes LLC (Airaptr)",
    "license": "MIT",
    "tags": ["models", "images", "copilot", "brainstem"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "list"}},
}

import base64, json, os, re, sys, time

try:
    from agents.basic_agent import BasicAgent
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        class BasicAgent:
            def __init__(self, name=None, metadata=None): self.name, self.metadata = name, metadata

IMAGES = os.path.join(os.path.expanduser("~"), ".brainstem", "images")
HEADERS = {"Content-Type": "application/json", "Accept": "application/json", "Editor-Version": "vscode/1.95.0",
           "Editor-Plugin-Version": "copilot/1.0.0", "Copilot-Integration-Id": "vscode-chat",
           "User-Agent": "GitHubCopilotChat/0.22.2024"}
_SAVED = {}   # what "enable" replaced, so "disable" can put it back


def _brainstem():
    """The running Brainstem (this agent is loaded inside it), or, from the command line, the one installed here."""
    for name in ("__main__", "brainstem"):
        m = sys.modules.get(name)
        if m is not None and hasattr(m, "get_copilot_token"):
            return m
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for root in (here, os.path.join(os.path.expanduser("~"), ".brainstem", "src", "rapp_brainstem")):
        if os.path.exists(os.path.join(root, "brainstem.py")):
            sys.path.insert(0, root)
            import brainstem
            return brainstem
    raise RuntimeError("no Brainstem here: install one (step 1 above)")


def _post(path, body, timeout=180):
    import requests
    bs = _brainstem()
    token, endpoint = bs.get_copilot_token()
    r = requests.post(endpoint.rstrip("/") + path, headers=dict(HEADERS, Authorization="Bearer " + token), json=body, timeout=(10, timeout))
    if r.status_code == 401 and hasattr(bs, "_invalidate_copilot_token"):
        bs._invalidate_copilot_token()
        token, endpoint = bs.get_copilot_token()
        r = requests.post(endpoint.rstrip("/") + path, headers=dict(HEADERS, Authorization="Bearer " + token), json=body, timeout=(10, timeout))
    if r.status_code != 200:
        raise RuntimeError(f"{path} said {r.status_code}: {r.text[:300]}")
    return r.json()


def catalog():
    """Every model the account's Copilot catalog lists, with the API it answers on: chat, responses or images."""
    import requests
    token, endpoint = _brainstem().get_copilot_token()
    r = requests.get(endpoint.rstrip("/") + "/models", headers=dict(HEADERS, Authorization="Bearer " + token), timeout=15)
    r.raise_for_status()
    raw = r.json()
    out = []
    for m in (raw if isinstance(raw, list) else raw.get("data", [])):
        mid = m.get("id") or m.get("model")
        if not mid:
            continue
        caps = m.get("capabilities") or {}
        ends = m.get("supported_endpoints")
        kind = caps.get("type", "chat")
        if kind == "embeddings":
            api = "embeddings"
        elif re.search(r"image|dall-?e", mid, re.I) or kind == "image" or (ends and any("images" in e for e in ends)):
            api = "images"
        elif ends is not None and "/chat/completions" not in ends and "/responses" in ends:
            api = "responses"
        else:
            api = "chat"
        out.append({"id": mid, "name": m.get("name", mid), "api": api, "vendor": m.get("vendor", "")})
    return out


def image(prompt, model=None, size="1024x1024"):
    """Make one picture. Returns {path, bytes, model}; the picture is saved as a PNG under ~/.brainstem/images/."""
    model = model or next((m["id"] for m in catalog() if m["api"] == "images"), None)
    if not model:
        raise RuntimeError("this Copilot account lists no image model")
    data = _post("/images/generations", {"model": model, "prompt": prompt, "size": size, "n": 1})
    item = (data.get("data") or [{}])[0]
    if item.get("b64_json"):
        png = base64.b64decode(item["b64_json"])
    elif item.get("url"):
        import requests
        png = requests.get(item["url"], timeout=60).content
    else:
        raise RuntimeError("the image model answered without a picture: " + json.dumps(data)[:300])
    os.makedirs(IMAGES, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", prompt.lower())[:40].strip("-") or "image"
    path = os.path.join(IMAGES, time.strftime("%Y%m%d-%H%M%S-") + slug + ".png")
    with open(path, "wb") as f:
        f.write(png)
    return {"path": path, "bytes": len(png), "model": model, "revised_prompt": item.get("revised_prompt")}


def ask(model, prompt):
    """One question to any chat or Responses model, by its own API. Returns the text."""
    api = next((m["api"] for m in catalog() if m["id"] == model), "chat")
    if api == "responses":
        data = _post("/responses", {"model": model, "input": prompt})
        return "".join(c.get("text", "") for o in data.get("output", []) for c in (o.get("content") or []) if isinstance(c, dict))
    if api == "images":
        return json.dumps(image(prompt, model))
    data = _post("/chat/completions", {"model": model, "messages": [{"role": "user", "content": prompt}]})
    return data["choices"][0]["message"].get("content") or ""


def _as_reply(text, model):
    return {"choices": [{"message": {"role": "assistant", "content": text}, "finish_reason": "stop"}], "model": model}


def enable():
    """Teach the running Brainstem every model: the picker lists them, and image or Responses models answer by
    their own API. In memory only."""
    bs = _brainstem()
    if _SAVED:
        return "already on"
    apis = {m["id"]: m["api"] for m in catalog() if m["api"] != "embeddings"}
    _SAVED.update(call=bs.call_copilot, stream=getattr(bs, "call_copilot_stream", None), models=list(bs.AVAILABLE_MODELS))
    have = {m["id"] for m in bs.AVAILABLE_MODELS}
    bs.AVAILABLE_MODELS = bs.AVAILABLE_MODELS + [{"id": i, "name": f"{i} ({a})", "available": True}
                                                 for i, a in sorted(apis.items()) if i not in have]
    original = _SAVED["call"]

    def call_copilot(messages, tools=None):
        api = apis.get(bs.MODEL, "chat")
        if api == "chat":
            return original(messages, tools=tools)
        last = next((m.get("content") for m in reversed(messages) if m.get("role") == "user"), "") or ""
        if isinstance(last, list):
            last = " ".join(p.get("text", "") for p in last if isinstance(p, dict))
        if api == "images":
            got = image(str(last), bs.MODEL)
            return _as_reply(f"Made a picture with {got['model']}: {got['path']} ({got['bytes']:,} bytes).", bs.MODEL), bs.MODEL
        return _as_reply(ask(bs.MODEL, str(last)), bs.MODEL), bs.MODEL

    bs.call_copilot = call_copilot
    if _SAVED["stream"] is not None:
        stream, unsupported = _SAVED["stream"], getattr(bs, "StreamingUnsupported", RuntimeError)

        def call_copilot_stream(messages, tools=None, model=None):
            if apis.get(model or bs.MODEL, "chat") != "chat":
                raise unsupported("answered without streaming")   # the Brainstem falls back to call_copilot
            yield from stream(messages, tools=tools, model=model)

        bs.call_copilot_stream = call_copilot_stream
    extra = len(bs.AVAILABLE_MODELS) - len(_SAVED["models"])
    return f"on: {len(bs.AVAILABLE_MODELS)} models in the picker ({extra} added). Pick an image model and a chat message becomes a picture."


def disable():
    bs = _brainstem()
    if not _SAVED:
        return "already off"
    bs.call_copilot, bs.AVAILABLE_MODELS = _SAVED["call"], _SAVED["models"]
    if _SAVED["stream"] is not None:
        bs.call_copilot_stream = _SAVED["stream"]
    _SAVED.clear()
    return "off: the Brainstem is exactly as it was"


class AllModelsAgent(BasicAgent):
    def __init__(self):
        self.name = "AllModels"
        self.metadata = {
            "name": self.name,
            "description": ("Every model the person's Copilot account has, including image models. Use 'image' to make a "
                            "picture from a prompt (for card art, say), 'list' to see the models, 'ask' to ask one model, "
                            "'enable' to let this Brainstem's picker use them all, 'disable' to undo."),
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ["list", "image", "ask", "enable", "disable"]},
                "prompt": {"type": "string", "description": "for image and ask"},
                "model": {"type": "string", "description": "a model id from list; image picks the first image model if left out"},
                "size": {"type": "string", "description": "image size, e.g. 1024x1024 or 1024x1536"}},
                "required": ["action"]},
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        a = kwargs.get("action", "list")
        try:
            if a == "list":
                ms = catalog()
                return json.dumps({"models": ms, "by_api": {k: sum(m["api"] == k for m in ms) for k in sorted({m["api"] for m in ms})}})
            if a == "image":
                return json.dumps(image(kwargs.get("prompt") or "", kwargs.get("model"), kwargs.get("size") or "1024x1024"))
            if a == "ask":
                return ask(kwargs["model"], kwargs.get("prompt") or "")
            if a == "enable":
                return enable()
            if a == "disable":
                return disable()
            return f"unknown action {a}"
        except Exception as e:
            return f"AllModels could not {a}: {e}"


def _self_test():
    # No network: the API sorting and the enable/disable round trip, against a stand-in Brainstem.
    import types
    global catalog, image
    fake = types.ModuleType("brainstem")
    fake.get_copilot_token = lambda: ("t", "https://api.example.githubcopilot.com")
    fake.MODEL, fake.AVAILABLE_MODELS = "gpt-image-2.5-flare", [{"id": "gpt-4o", "name": "gpt-4o", "available": True}]
    fake.call_copilot = lambda messages, tools=None: (_as_reply("chat", fake.MODEL), fake.MODEL)
    sys.modules["brainstem"] = fake
    real_catalog, real_image = catalog, image
    catalog = lambda: [{"id": "gpt-4o", "api": "chat"}, {"id": "gpt-image-2.5-flare", "api": "images"}, {"id": "gpt-5.5", "api": "responses"}]
    image = lambda prompt, model=None, size="1024x1024": {"path": "/x.png", "bytes": 3, "model": model}
    try:
        before = fake.call_copilot
        assert enable().startswith("on: 3 models")
        reply, _ = fake.call_copilot([{"role": "user", "content": "a ringed planet"}])
        assert "/x.png" in reply["choices"][0]["message"]["content"]
        fake.MODEL = "gpt-4o"
        assert fake.call_copilot([{"role": "user", "content": "hi"}])[0]["choices"][0]["message"]["content"] == "chat"
        assert disable().startswith("off") and fake.call_copilot is before and len(fake.AVAILABLE_MODELS) == 1
    finally:
        catalog, image = real_catalog, real_image
        del sys.modules["brainstem"]
    print("self-test ok")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        _self_test()
    elif len(sys.argv) > 1 and sys.argv[1] == "list":
        for m in catalog():
            print(f"{m['api']:10} {m['id']}")
    elif len(sys.argv) > 2 and sys.argv[1] == "image":
        print(json.dumps(image(" ".join(sys.argv[2:])), indent=1))
    else:
        print(__doc__)
