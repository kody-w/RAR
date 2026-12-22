"""RAR packs as plugins (scripts/build_plugins.py): a projection, byte for byte, that a real host can load."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_plugins as bp  # noqa: E402

AGENT = '''"""Says hello."""
import json
import os
import subprocess
from pathlib import Path
from agents.basic_agent import BasicAgent


class Hello(BasicAgent):
    def __init__(self):
        self.name = "Hello"
        self.metadata = {"name": self.name, "description": "Says hello.", "parameters": {"type": "object", "properties": {"ask": {"type": "string"}}}}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, ask="", **kwargs):
        print("noise on stdout")
        subprocess.run([__import__("sys").executable, "-c", "print('more noise')"])
        if ask == "break":
            raise ValueError("broken")
        f = Path(__file__).resolve().parent.parent / ".brainstem_data" / "n.json"
        f.parent.mkdir(exist_ok=True)
        n = (json.loads(f.read_text()) if f.is_file() else 0) + 1
        f.write_text(json.dumps(n))
        return "h\\u00e9llo %s, time %d" % (ask, n)
'''


def make(tmp_path, name="say-hello", source=AGENT, **install):
    folder = tmp_path / "stacks" / name
    folder.mkdir(parents=True)
    (folder / "hello_agent.py").write_text(source, encoding="utf-8")
    pack = {"name": name, "version": "1.2.0", "display_name": "Say Hello", "purpose": "Says hello.",
            "install": dict({"type": "agent_pack", "agents": ["hello_agent.py"], "destination": "agents/"}, **install),
            "files": {"hello_agent.py": {"sha256": hashlib.sha256((folder / "hello_agent.py").read_bytes()).hexdigest()}}}
    return folder, pack


def talk(plugin, home, *messages):
    env = dict(os.environ, RAPP_PLUGIN_HOME=str(home))
    p = subprocess.run([sys.executable, str(plugin / "server.py")], input="".join(json.dumps(m) + "\n" for m in messages).encode(),
                       capture_output=True, env=env, timeout=60)
    return [json.loads(line) for line in p.stdout.decode("utf-8").splitlines()], p


def tool(ask, n=1):
    return {"jsonrpc": "2.0", "id": n, "method": "tools/call", "params": {"name": "Hello", "arguments": {"ask": ask}}}


def test_a_pack_is_served_as_tools_and_remembers_across_updates(tmp_path):
    folder, pack = make(tmp_path)
    agents, why = bp.usable(folder, pack)
    assert why is None
    bp.write_plugin(folder, pack, agents, tmp_path / "out")
    replies, _ = talk(tmp_path / "out", tmp_path / "home",
                      {"jsonrpc": "2.0", "id": 0, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
                      {"jsonrpc": "2.0", "method": "notifications/initialized"},
                      {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}, tool("you", 2), tool("break", 3), {"jsonrpc": "2.0", "id": 4, "method": "nope"})
    assert [r["id"] for r in replies] == [0, 1, 2, 3, 4]              # what an agent prints never lands in the protocol
    assert replies[0]["result"]["serverInfo"] == {"name": "say-hello", "version": "1.2.0"}
    assert [t["name"] for t in replies[1]["result"]["tools"]] == ["Hello"]
    assert replies[2]["result"]["content"][0]["text"] == "h\u00e9llo you, time 1"
    assert replies[3]["result"]["isError"] is True and "broken" in replies[3]["result"]["content"][0]["text"]
    assert replies[4]["error"]["code"] == -32601
    bp.write_plugin(folder, dict(pack, version="1.3.0"), agents, tmp_path / "newer")   # an update, laid somewhere else by its host
    replies, _ = talk(tmp_path / "newer", tmp_path / "home", tool("again"))
    assert replies[0]["result"]["content"][0]["text"].endswith("time 2")


def test_a_file_that_is_not_the_one_rar_lists_never_runs(tmp_path):
    folder, pack = make(tmp_path)
    bp.write_plugin(folder, pack, ["hello_agent.py"], tmp_path / "out")
    (tmp_path / "out/hello_agent.py").write_text("raise SystemExit('ran')\n")
    replies, p = talk(tmp_path / "out", tmp_path / "home", tool("you"))
    assert replies == [] and p.returncode != 0 and b"not the file RAR lists" in p.stderr
    assert not list((tmp_path / "home").rglob("hello_agent.py"))


def test_a_pack_that_cannot_stand_alone_is_left_out_with_the_reason(tmp_path):
    folder, pack = make(tmp_path / "a", source="import requests\n" + AGENT)
    assert bp.usable(folder, pack) == (None, "hello_agent.py needs requests")
    folder, pack = make(tmp_path / "b", source="try:\n    import requests\nexcept ImportError:\n    requests = None\n" + AGENT)
    assert bp.usable(folder, pack)[1] is None                           # it says itself what it does without it
    folder, pack = make(tmp_path / "c")
    pack["files"]["hello_agent.py"]["sha256"] = "0" * 64
    assert "is not the file" in bp.usable(folder, pack)[1]
    assert bp.usable(folder, dict(pack, status="retired"))[1] == "retired"


def test_names_are_never_a_vendors_and_fit_every_host():
    assert bp.plugin_name("claude-to-cowork") == "rar-claude-to-cowork" and bp.plugin_name("pocket-herd") == "pocket-herd"
    assert bp.server_key("browser") == "rar-browser"
    long = "wish-" + "-".join(["wondrous"] * 6)
    assert bp.server_key(long).startswith("rar-") and len(bp.server_key(long)) <= 28 and bp.server_key(long) != bp.server_key(long + "-x")


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """RAR's plugins as this tree would build them: a pull request changes a pack, and main rebuilds tools/plugins/ after."""
    out = tmp_path_factory.mktemp("built")
    bp.build(ROOT, out)
    return out


def test_every_plugin_is_its_pack_byte_for_byte(built):
    paths = sorted((built / bp.HOME).glob("*/rar.json"))
    assert len(paths) >= 40
    for path in paths:
        same_bytes(path)


def same_bytes(path):
    plugin, card = path.parent, json.loads(path.read_text())
    folder = ROOT / "stacks" / card["source"].rsplit("/", 1)[1]
    pack = json.loads((folder / "pack.json").read_text())
    for f in [x["file"] for x in card["also"].values()] + list(card["agents"]):
        want = (pack["files"].get(f) or pack["files"][Path(f).name])["sha256"]
        assert hashlib.sha256((plugin / f).read_bytes()).hexdigest() == want, f
    manifest, mcp = json.loads((plugin / "plugin.json").read_text()), json.loads((plugin / "mcp.json").read_text())
    assert set(manifest) <= {"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"}
    assert manifest["name"] == plugin.name and mcp["$schema"].split("/")[-2] == manifest["$schema"].split("/")[-2]
    assert all(k.startswith("rar-") and len(k) <= 28 for k in mcp["mcpServers"])
    assert (plugin / "skills" / card["name"] / "SKILL.md").read_text().startswith("---\nname: %s\n" % card["name"])
    assert (plugin / "server.py").read_bytes() == (ROOT / "scripts/plugin_server.py").read_bytes()


def test_the_marketplaces_name_every_plugin_and_keep_rapp_first(built):
    market = json.loads((built / ".claude-plugin/marketplace.json").read_text())
    index = json.loads((built / bp.HOME / "index.json").read_text())
    assert (market["name"], market["plugins"][0]["name"], market["plugins"][0]["source"]) == ("rar", "rapp", "./scout/starter")
    before = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"]
    ours = [p for p in market["plugins"] if p["source"].startswith("./" + bp.HOME + "/")]
    everything = list(ours)
    assert ours.pop(0)["name"] == bp.BASE
    assert [p for p in market["plugins"] if p not in everything] == [p for p in before if not p["source"].startswith("./" + bp.HOME + "/")]   # others' rows stand
    assert [p["name"] for p in ours] == [bp.plugin_name(n) for n in index["plugins"]] or [p["name"] for p in ours] == list(index["plugins"])
    assert len({p["name"] for p in market["plugins"]}) == len(market["plugins"])
    for p in everything:
        assert (built / p["source"] / ".claude-plugin/plugin.json").is_file()
