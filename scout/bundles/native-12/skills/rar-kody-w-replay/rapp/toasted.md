---
name: "rar-kody-w-replay"
description: "Make a shared chat file run on this Brainstem: 'load' fetches the exact agent versions the file points to (checked by fingerprint) so they are usable from the next message; 'unload' removes them again; 'status' lists them."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/replay_agent", "rar_sha256": "337b4b6d960fbe4a96a89547311f090d1b621befec25974c588779075654d974", "source_kind": "rar-agent", "source_commit": "58a7c49b68d8b93db5f30657f0a6a5afdcc087c3", "version": "0.1.0", "author": "kody-w", "tags": ["replay", "chat-file", "pointer", "hotload", "share"]}
---

Replay: make a shared chat file run here. A room or chat file carries pointers (catalog guid + fingerprint per agent
file) instead of copies of agents. Dropped into any Brainstem's agents/ folder, this one file fetches each pointed version
from the catalog, checks its fingerprint, and hot loads it; 'unload' removes exactly what it loaded. The kernel is untouched.
Lessons paid by others: npm/PyPI lockfiles (install by exact hash, never 'latest'); Docker pulls by digest; and the xz
backdoor (2024): never run a fetched file whose fingerprint was not checked first.
Catalogs, tried in order: REPLAY_CATALOG (this device's, a folder or https base; layout <guid>/<first 8 of sha256>.py), then the
public RAR version store (REPLAY_PUBLIC; layout versions/@publisher/<slug>/<first 12 of sha256>.py).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "load",
        "unload",
        "status"
      ],
      "type": "string"
    },
    "file": {
      "description": "For load: full path of the chat or room file.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `replay_agent.py` and embedded as the fenced Python below (sha256 337b4b6d960fbe4a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `replay_agent.py` first:

```bash
python3 replay_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 replay_agent.py   # or on stdin
python3 replay_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/replay_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/replay_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/replay_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Replay: make a shared chat file run here. A room or chat file carries pointers (catalog guid + fingerprint per agent
file) instead of copies of agents. Dropped into any Brainstem's agents/ folder, this one file fetches each pointed version
from the catalog, checks its fingerprint, and hot loads it; 'unload' removes exactly what it loaded. The kernel is untouched.
Lessons paid by others: npm/PyPI lockfiles (install by exact hash, never 'latest'); Docker pulls by digest; and the xz
backdoor (2024): never run a fetched file whose fingerprint was not checked first.
Catalogs, tried in order: REPLAY_CATALOG (this device's, a folder or https base; layout <guid>/<first 8 of sha256>.py), then the
public RAR version store (REPLAY_PUBLIC; layout versions/@publisher/<slug>/<first 12 of sha256>.py)."""
import hashlib, json, os, urllib.request
try:
    from agents.basic_agent import BasicAgent
except Exception:  # standalone use and tests
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name, self.metadata = name, metadata or {}

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/replay_agent",
    "version": "0.1.0",
    "display_name": "Replay",
    "description": "Make a shared chat file run on this Brainstem: loads the exact agent versions the file points to, checked by fingerprint, and unloads them again.",
    "author": "kody-w",
    "tags": ["replay", "chat-file", "pointer", "hotload", "share"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": "Use Replay to load the chat file ~/Downloads/room.json",
}
HERE = os.path.dirname(os.path.abspath(__file__)); LEDGER = os.path.join(HERE, ".replay.json")
CATALOG = os.environ.get("REPLAY_CATALOG", os.path.expanduser("~/.openrappter/rar/by-guid"))


PUBLIC = os.environ.get("REPLAY_PUBLIC", "https://raw.githubusercontent.com/kody-w/RAR/main")   # RAR's append-only version store


def _get(where):
    web = where.startswith("https://") or where.startswith("http://127.0.0.1")   # plain http only for a test server on this Mac
    return urllib.request.urlopen(where, timeout=30).read() if web else open(where, "rb").read()


def _fetch(ref):
    """The bytes a pointer names. Tried in order: this device's catalog (by guid), then the public RAR version store (by
    publisher/slug). Where the bytes come from is not trusted; only the fingerprint is (content addressing, as in Git)."""
    guid, sha, stem = ref.get("guid", ""), ref["sha256"], os.path.basename(ref["file"])[:-3]
    if not (sha.isalnum() and len(sha) == 64 and guid.replace("-", "").isalnum() and stem.replace("_", "").isalnum()):
        raise ValueError("bad pointer")
    tries = [f"{CATALOG.rstrip('/')}/{guid}/{sha[:8]}.py"]
    pub = ref.get("rar", "@kody-w/" + stem)   # "@publisher/slug"; the slug defaults to the file's own name
    if pub.startswith("@") and pub.replace("@", "").replace("/", "").replace("_", "").replace("-", "").isalnum():
        tries.append(f"{PUBLIC}/versions/{pub.split('/')[0]}/{stem}/{sha[:12]}.py")
    for where in tries:
        try: data = _get(where)
        except Exception: continue
        if hashlib.sha256(data).hexdigest() == sha: return data, where
        raise ValueError("fingerprint does not match the pointer")
    raise ValueError("this version is in neither this device's catalog nor the public one")


class ReplayAgent(BasicAgent):
    def __init__(self):
        self.name = "Replay"
        self.metadata = {"name": self.name,
            "description": "Make a shared chat file run on this Brainstem: 'load' fetches the exact agent versions the file points to "
                           "(checked by fingerprint) so they are usable from the next message; 'unload' removes them again; 'status' lists them.",
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ["load", "unload", "status"]},
                "file": {"type": "string", "description": "For load: full path of the chat or room file."}},
                "required": ["action"]}}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, action="status", file="", **kw):
        led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
        if action == "status":
            return json.dumps({"loaded_by_replay": sorted(led)})
        if action == "unload":
            gone = []
            for f, sha in list(led.items()):
                p = os.path.join(HERE, f)
                if os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == sha:
                    os.remove(p); gone.append(f)
                led.pop(f)   # a file the owner changed since is theirs now: left in place
            json.dump(led, open(LEDGER, "w"))
            return json.dumps({"unloaded": gone})
        try:
            d = json.load(open(os.path.expanduser(file)))
        except Exception as e:
            return json.dumps({"loaded": [], "why": f"could not read the chat file: {e}"})
        refs = {}
        for t in d.get("turns", []):
            for r in t.get("pointer") or []:
                refs[r["file"]] = r
        if not refs:
            return json.dumps({"loaded": [], "why": "this chat file carries no pointers (saved before pointers existed)"})
        loaded, kept, refused = [], [], []
        for f, r in sorted(refs.items()):
            p = os.path.join(HERE, os.path.basename(f))
            try:
                data, came = _fetch(r)
            except Exception as e:
                refused.append(f"{f}: {e}"); continue
            if os.path.exists(p) and f not in led:
                same = hashlib.sha256(open(p, "rb").read()).hexdigest() == r["sha256"]
                kept.append(f + (" (already the same version)" if same else " (yours differs; kept yours)")); continue
            open(p, "wb").write(data); led[f] = r["sha256"]; loaded.append(f"{f}@{r['sha256'][:8]}" + (" (public catalog)" if came.startswith("https://") else ""))
        json.dump(led, open(LEDGER, "w"))
        return json.dumps({"loaded": loaded, "kept_owner_files": kept, "refused": refused,
                           "note": "loaded agents are usable from the next message; say 'unload' to remove them"})


if __name__ == "__main__":
    print(ReplayAgent().perform(action="status"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
