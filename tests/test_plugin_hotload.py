"""The hotload plugin (scripts/plugin_hotload.py): any pack, into a running chat, from a RAR laid out in a folder."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_plugins import AGENT, bp, make  # noqa: E402

SLOW = AGENT.replace('if ask == "break":', 'if ask == "die":\n            import os; os._exit(3)\n        if ask == "break":')


@pytest.fixture
def rar(tmp_path):
    """A small RAR: two packs that both call their tool Hello, and the base plugin beside them."""
    (tmp_path / ".claude-plugin").mkdir()
    (tmp_path / ".claude-plugin/marketplace.json").write_text('{"name": "rar", "plugins": []}')
    for name, purpose in (("say-hello", "Greets a person."), ("bill-splitter", "Splits a restaurant bill between friends.")):
        folder, pack = make(tmp_path, name, SLOW)
        (folder / "pack.json").write_text(json.dumps(dict(pack, purpose=purpose, display_name=name.replace("-", " ").title())))
    folder, pack = make(tmp_path, "needs-more", "import requests\n" + AGENT)
    (folder / "pack.json").write_text(json.dumps(pack))
    bp.build(tmp_path, tmp_path / "out")
    return tmp_path


class Chat:
    def __init__(self, rar):
        self.p = subprocess.Popen([sys.executable, str(rar / "out" / bp.HOME / "hotload/skills/hotload/server.py")], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  env=dict(os.environ, RAPP_PLUGIN_HOME=str(rar / "home"), RAR_HOTLOAD_FROM=(rar / "out" / bp.HOME).as_uri()))
        self.n, self.told = 0, 0

    def ask(self, method, **params):
        self.n += 1
        self.p.stdin.write((json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}) + "\n").encode())
        self.p.stdin.flush()
        while True:
            m = json.loads(self.p.stdout.readline())
            if m.get("method") == "notifications/tools/list_changed":
                self.told += 1
            elif m.get("id") == self.n:
                return m["result"]

    def call(self, name, /, **args):
        r = self.ask("tools/call", name=name, arguments=args)
        return r["content"][0]["text"], bool(r.get("isError"))

    def tools(self):
        return [t["name"] for t in self.ask("tools/list")["tools"]][6:]


@pytest.fixture
def chat(rar):
    c = Chat(rar)
    assert c.ask("initialize")["capabilities"]["tools"]["listChanged"] is True
    yield c
    c.p.stdin.close()
    c.p.wait(timeout=20)
    c.p.stdout.close()


def test_a_pack_is_found_loaded_and_used_in_one_chat(rar, chat):
    assert chat.tools() == []
    assert chat.call("find_pack", ask="can you split the bill for us?")[0].startswith("bill-splitter: Splits")
    assert not (rar / "home").exists(), "finding downloads and runs nothing"
    said, bad = chat.call("load_pack", pack="bill-splitter")
    assert not bad and '"tool": "Hello"' in said and chat.told == 1
    assert chat.tools() == ["Hello"]
    assert chat.call("Hello", ask="you") == ("h\u00e9llo you, time 1", False)
    assert chat.call("use_pack_tool", pack="bill-splitter", tool="Hello", arguments={"ask": "again"}) == ("h\u00e9llo again, time 2", False)
    assert "already loaded" in chat.call("load_pack", pack="bill-splitter")[0] and chat.told == 1
    assert chat.call("unload_pack", pack="bill-splitter")[1] is False
    assert chat.tools() == [] and chat.told == 2
    assert chat.call("Hello", ask="you")[1] is True
    chat.call("load_pack", pack="bill-splitter")
    assert chat.call("Hello", ask="back")[0].endswith("time 3"), "what it remembers stays"


def test_two_packs_with_one_tool_name_both_work_and_one_that_dies_takes_nothing_with_it(chat):
    chat.call("load_pack", pack="bill-splitter")
    chat.call("load_pack", pack="say-hello")
    assert chat.tools() == ["Hello", "say-hello_Hello"]
    said, bad = chat.call("say-hello_Hello", ask="die")
    assert bad and "has stopped" in said
    assert chat.tools() == ["Hello"]
    assert chat.call("Hello", ask="still")[1] is False
    assert chat.call("load_pack", pack="say-hello")[1] is False, "it can be loaded again"


def test_what_rar_does_not_list_never_runs(rar, chat):
    folder = rar / "out" / bp.HOME / "bill-splitter"
    (folder / "hello_agent.py").write_text("raise SystemExit('ran')\n")
    said, bad = chat.call("load_pack", pack="bill-splitter")
    assert bad and "not the file RAR lists" in said
    (folder / "rar.json").write_text((folder / "rar.json").read_text() + " ")
    said, bad = chat.call("load_pack", pack="bill-splitter")
    assert bad and "being updated" in said
    assert chat.tools() == [] and not (rar / "home").exists()
    assert "needs requests" in chat.call("load_pack", pack="needs-more")[0]
    assert chat.call("load_pack", pack="../../etc")[1] is True


def test_an_update_in_rar_is_loaded_over_the_old_one(rar):
    import importlib
    os.environ["RAR_HOTLOAD_FROM"], os.environ["RAPP_PLUGIN_HOME"] = (rar / "out" / bp.HOME).as_uri(), str(rar / "home")
    sys.path.insert(0, str(rar / "out" / bp.HOME / "hotload/skills/hotload"))
    try:
        sys.modules.pop("server", None)
        server = importlib.import_module("server")
        host = server.Host()
        assert "1.2.0 is loaded" in host.load_pack("say-hello")
        p = rar / "stacks/say-hello/pack.json"
        p.write_text(p.read_text().replace("1.2.0", "1.3.0"))
        import shutil
        shutil.rmtree(rar / "out"); bp.build(rar, rar / "out")
        server._index[0] = 0
        assert "1.3.0 is loaded" in host.load_pack("say-hello")
        host.close()
    finally:
        sys.path.pop(0); sys.modules.pop("server", None)
        del os.environ["RAR_HOTLOAD_FROM"], os.environ["RAPP_PLUGIN_HOME"]


def test_the_same_from_a_shell(rar):
    env = dict(os.environ, RAPP_PLUGIN_HOME=str(rar / "home"), RAR_HOTLOAD_FROM=(rar / "out" / bp.HOME).as_uri())
    run = lambda *a: subprocess.run([sys.executable, str(rar / "out" / bp.HOME / "hotload/skills/hotload/server.py"), *a], capture_output=True, env=env, timeout=60)
    assert run("--find", "split a bill").stdout.decode().startswith("bill-splitter")
    assert run("--call", "say-hello", "Hello", '{"ask": "you"}').stdout.decode() == "h\u00e9llo you, time 1\n"
    assert run("--call", "say-hello", "Nope").returncode == 1


def test_where_only_git_gets_through_the_same_packs_come_over_git(rar, tmp_path):
    """And from the skill's folder alone, which is all a chat with only skills is given."""
    import shutil
    repo, skill = tmp_path / "repo", tmp_path / "hotload"
    shutil.copytree(rar / "out" / bp.HOME, repo / "tools/plugins")
    shutil.copytree(rar / "out" / bp.HOME / "hotload/skills/hotload", skill)
    git = lambda *a: subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.com", *a], check=True, capture_output=True)
    git("init", "-q"); git("add", "-A"); git("commit", "-qm", "rar")
    env = dict(os.environ, RAPP_PLUGIN_HOME=str(rar / "home"), RAR_HOTLOAD_FROM=(tmp_path / "nothing").as_uri(), RAR_HOTLOAD_GIT=repo.as_uri())
    run = lambda *a: subprocess.run([sys.executable, str(skill / "server.py"), *a], capture_output=True, env=env, timeout=120)
    assert run("--find", "split a bill").stdout.decode().startswith("bill-splitter")
    assert run("--call", "say-hello", "Hello", '{"ask": "you"}').stdout.decode() == "h\u00e9llo you, time 1\n"
    (repo / "tools/plugins/bill-splitter/hello_agent.py").write_text("raise SystemExit('ran')\n")
    git("commit", "-qam", "tampered")
    r = run("--call", "bill-splitter", "Hello", '{"ask": "you"}')
    assert r.returncode == 1 and "not the file RAR lists" in r.stdout.decode()


DOUBLE = '''try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


class DoubleAgent(BasicAgent):
    def __init__(self):
        self.name = "Double"
        self.metadata = {"name": self.name, "description": "Doubles a number.",
                         "parameters": {"type": "object", "properties": {"n": {"type": "number"}}, "required": ["n"]}}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        return "Twice that is %s." % (kwargs["n"] * 2)
'''
LEARN = dict(name="Double", description="double a number", code=DOUBLE, test_args={"n": 21}, expect="42")


def test_what_rar_lacks_is_learned_used_at_once_and_there_in_the_next_chat(rar, chat):
    said, bad = chat.call("learn_new", **dict(LEARN, expect="43"))
    assert bad and "NOT SAVED" in said and chat.tools() == [], "a wrong answer is never kept"
    said, bad = chat.call("learn_new", **LEARN)
    assert not bad and "Twice that is 42." in said, said
    assert chat.tools() == ["Double"] and chat.told >= 1
    assert chat.call("Double", n=4) == ("Twice that is 8.", False)
    assert "already a tool" in chat.call("learn_new", **LEARN)[0]
    chat.call("load_pack", pack="say-hello")
    assert chat.tools() == ["Double", "Hello"], "beside a pack from RAR"
    later = Chat(rar)
    assert later.tools() == ["Double"] and later.call("use_pack_tool", pack="learned", tool="Double", arguments={"n": 5})[0] == "Twice that is 10."
    assert later.call("forget_learned", name="Doub")[1] is True, "only by its exact name"
    assert later.call("forget_learned", name="LearnNew")[1] is True
    assert later.call("forget_learned", name="Double")[1] is False and later.tools() == []
    later.p.stdin.close(); later.p.wait(timeout=20); later.p.stdout.close()


def test_rar_is_looked_at_before_anything_is_learned(chat):
    said, bad = chat.call("learn_new", **dict(LEARN, description="split a restaurant bill"))
    assert bad and "bill-splitter" in said and chat.tools() == []
    assert chat.call("learn_new", **dict(LEARN, description="split a restaurant bill", anyway=True))[1] is False


def test_an_agent_file_a_person_drops_in_is_loaded_at_the_next_call(rar, chat):
    folder = rar / "home/learned/agents"
    folder.mkdir(parents=True)
    (folder / "double_agent.py").write_text(DOUBLE)
    chat.call("find_pack", ask="anything")
    assert chat.told == 1 and chat.tools() == ["Double"]
    (folder / "double_agent.py").write_text(DOUBLE.replace("Twice", "Two times"))
    assert chat.call("Double", n=1)[0] == "Two times that is 2."
    (folder / "broken_agent.py").write_text("raise ValueError('no')\n")
    assert chat.call("Double", n=1)[1] is False, "a broken one takes nothing with it"


def test_learn_new_is_rars_own_file_and_its_shape_is_told(chat):
    import build_plugins
    out = build_plugins.ROOT
    tool = next(t for t in chat.ask("tools/list")["tools"] if t["name"] == "learn_new")
    assert "class {Name}Agent(BasicAgent)" in tool["inputSchema"]["properties"]["code"]["description"]
    listed = next(a for a in json.loads((out / "registry.json").read_text())["agents"] if a["name"] == "@rapp/learn_new")
    import hashlib
    assert hashlib.sha256((out / listed["_file"]).read_bytes()).hexdigest() == listed["_sha256"]
