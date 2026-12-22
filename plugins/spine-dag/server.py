#!/usr/bin/env python3
"""A RAR pack as a plugin, for any AI that takes plugins (Agent Plugins 1.0, Claude Code, GitHub Copilot CLI, Codex).

It serves the pack's own agent.py files, byte for byte as RAR lists them, as MCP tools over stdio. rar.json names each
file and its sha256; a file that is not the one RAR lists is not run. Standard library only.

The agents are laid in ~/.rapp/plugins/<pack>/agents/ and run from there, so what they remember
(.brainstem_data beside that folder) outlives plugin updates and is the same for every AI on this computer.

  python3 server.py                          serve MCP on stdin/stdout (what an AI's plugin host runs)
  python3 server.py --list                   its tools
  python3 server.py --call <Tool> '<json>'   one call, for an AI that has a shell and no MCP"""
import hashlib
import importlib.util
import json
import os
import re
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class BasicAgent:
    """The Brainstem's base class, as agents expect it."""
    def __init__(self, name=None, metadata=None):
        if name is not None:
            self.name = name
        if metadata is not None:
            self.metadata = metadata

    def perform(self, **kwargs):
        return "Not implemented."

    def system_context(self):
        return None


def lay():
    """The pack's agents, checked against RAR's fingerprints, in their lasting home. -> (pack, [paths])"""
    pack = json.loads((ROOT / "rar.json").read_text(encoding="utf-8"))
    base = Path(os.environ.get("RAPP_PLUGIN_HOME") or Path.home() / ".rapp" / "plugins") / pack["name"]
    home = base / "agents"
    home.mkdir(parents=True, exist_ok=True)
    want = [("agents/" + f, f, sha) for f, sha in pack["agents"].items()] + [(to, x["file"], x["sha256"]) for to, x in pack["also"].items()]
    files = [(to, (ROOT / f).read_bytes(), f, sha) for to, f, sha in want]
    for _, data, f, sha in files:   # every file is checked before any is laid
        if hashlib.sha256(data).hexdigest() != sha:
            raise RuntimeError("%s is not the file RAR lists; nothing was run" % f)
    for name, data, _, _ in files:
        to = base / name
        if not to.is_file() or to.read_bytes() != data:
            to.parent.mkdir(parents=True, exist_ok=True)
            tmp = to.with_name(".%s.%d.tmp" % (to.name, os.getpid()))
            tmp.write_bytes(data)
            os.replace(tmp, to)
    return pack, [home / f for f in sorted(pack["agents"])]


def load():
    """-> (pack, {tool name: agent}, [what did not load])"""
    pack, paths = lay()
    for full in ("basic_agent", "agents.basic_agent"):
        m = types.ModuleType(full)
        m.BasicAgent = BasicAgent
        sys.modules[full] = m
    parent = types.ModuleType("agents")
    parent.__path__ = [str(paths[0].parent)] if paths else []
    parent.basic_agent = sys.modules["agents.basic_agent"]
    sys.modules["agents"] = parent
    sys.dont_write_bytecode = True
    tools, broken = {}, []
    for path in paths:
        try:
            spec = importlib.util.spec_from_file_location("rar_" + path.stem, path)
            mod = importlib.util.module_from_spec(spec)
            sys.modules[spec.name] = mod
            spec.loader.exec_module(mod)
            for v in list(vars(mod).values()):
                if isinstance(v, type) and issubclass(v, BasicAgent) and v is not BasicAgent and v.__module__ == mod.__name__:
                    a = v()
                    if getattr(a, "name", None) and isinstance(getattr(a, "metadata", None), dict):
                        tools[re.sub(r"[^A-Za-z0-9_-]", "_", str(a.name))[:64]] = a
        except Exception as e:   # one agent that cannot run here does not take the others down
            broken.append("%s: %s: %s" % (path.name, type(e).__name__, str(e)[:160]))
    return pack, tools, broken


def listed(tools):
    out = []
    for name, a in tools.items():
        schema = a.metadata.get("parameters")
        if not isinstance(schema, dict) or schema.get("type") != "object":
            schema = {"type": "object", "properties": {}}
        out.append({"name": name, "description": str(a.metadata.get("description") or name), "inputSchema": schema})
    return out


def call(tools, name, args):
    if name not in tools:
        return {"content": [{"type": "text", "text": "No tool called %s here." % name}], "isError": True}
    try:
        out = tools[name].perform(**(args or {}))
        return {"content": [{"type": "text", "text": out if isinstance(out, str) else json.dumps(out, ensure_ascii=False, default=str)}]}
    except Exception as e:
        return {"content": [{"type": "text", "text": "%s could not do that: %s: %s" % (name, type(e).__name__, str(e)[:300])}], "isError": True}


def serve(pack, tools, out):
    for line in sys.stdin.buffer:
        try:
            m = json.loads(line)
        except ValueError:
            continue
        if not isinstance(m, dict) or "id" not in m or "method" not in m:
            continue   # a notification, or a reply to nothing we asked
        p, reply = m.get("params") or {}, {"jsonrpc": "2.0", "id": m["id"]}
        if m["method"] == "initialize":
            reply["result"] = {"protocolVersion": p.get("protocolVersion") or "2025-06-18", "capabilities": {"tools": {}},
                               "serverInfo": {"name": pack["name"], "version": pack["version"]}}
        elif m["method"] == "ping":
            reply["result"] = {}
        elif m["method"] == "tools/list":
            reply["result"] = {"tools": listed(tools)}
        elif m["method"] == "tools/call":
            reply["result"] = call(tools, p.get("name"), p.get("arguments"))
        else:
            reply["error"] = {"code": -32601, "message": "no such method"}
        out.write((json.dumps(reply, ensure_ascii=False) + "\n").encode("utf-8"))
        out.flush()


def main(argv):
    # What an agent (or a command it runs) prints must never land in the protocol: stdout is kept aside, and 1 is 2.
    out = os.fdopen(os.dup(1), "wb")
    os.dup2(2, 1)
    pack, tools, broken = load()
    for b in broken:
        print("[%s] did not load %s" % (pack["name"], b), file=sys.stderr)
    if argv[:1] == ["--list"]:
        out.write((json.dumps({"tools": listed(tools), "broken": broken}, ensure_ascii=False) + "\n").encode("utf-8"))
        return 0 if tools else 1
    if argv[:1] == ["--call"]:
        r = call(tools, argv[1], json.loads(argv[2]) if len(argv) > 2 else {})
        out.write((r["content"][0]["text"] + "\n").encode("utf-8"))
        return 1 if r.get("isError") else 0
    serve(pack, tools, out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
