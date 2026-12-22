"""The brainstem plugin (scripts/plugin_brainstem.py): the real grail kernel, in a chat, over a small RAR laid out in a folder."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_plugins import AGENT, bp, make  # noqa: E402

sys.path.insert(0, str(bp.ROOT / "scripts"))
import plugin_brainstem as pb  # noqa: E402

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


@pytest.fixture(scope="session")
def grail(tmp_path_factory):
    """The pinned kernel itself, once."""
    d = tmp_path_factory.mktemp("grail") / "rapp_brainstem"
    for f, want in dict(pb.KERNEL, **pb.YOURS).items():
        (d / f).parent.mkdir(parents=True, exist_ok=True)
        try:
            (d / f).write_bytes(urllib.request.urlopen("https://raw.githubusercontent.com/%s/%s/rapp_brainstem/%s" % (pb.GRAIL + (f,)), timeout=30).read())
        except OSError as e:
            pytest.skip("the grail could not be fetched: %s" % e)
        assert hashlib.sha256((d / f).read_bytes()).hexdigest() == want
    return d


@pytest.fixture
def rar(tmp_path, grail):
    """GitHub as a folder: a RAR of two packs and one single agent, and the grail."""
    top = tmp_path / "raw/kody-w/RAR/main"
    (top / ".claude-plugin").mkdir(parents=True)
    (top / ".claude-plugin/marketplace.json").write_text('{"name": "rar", "plugins": []}')
    for name, purpose in (("say-hello", "Greets a person."), ("bill-splitter", "Splits a restaurant bill between friends.")):
        folder, pack = make(top, name, AGENT if name == "say-hello" else AGENT.replace('"Hello"', '"Splitter"'))
        if name == "bill-splitter":
            (folder / "hello_agent.py").rename(folder / "splitter_agent.py")
            pack = json.loads(json.dumps(pack).replace("hello_agent.py", "splitter_agent.py"))
        (folder / "pack.json").write_text(json.dumps(dict(pack, purpose=purpose, display_name=name.title())))
    bp.build(top, top)
    (top / "agents/@me").mkdir(parents=True)
    (top / "agents/@me/double_agent.py").write_text(DOUBLE)
    (top / "registry.json").write_text(json.dumps({"agents": [
        {"name": "@me/double", "display_name": "Double", "description": "Doubles a number.", "version": "1.0.0", "_file": "agents/@me/double_agent.py",
         "_install_filename": "rar_me_double_agent.py", "_sha256": hashlib.sha256(DOUBLE.encode()).hexdigest(), "dependencies": ["@rapp/basic_agent"]},
        {"name": "@me/hidden", "display_name": "Hidden", "description": "A private one's stub.", "version": "1.0.0", "_file": "agents/@me/hidden.py"}]}))
    shutil.copytree(grail, tmp_path / "raw/kody-w/rapp-installer" / pb.GRAIL[1] / "rapp_brainstem")
    return tmp_path


def env(rar, **more):
    e = {k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID" and not k.startswith("RAR_PLUGIN")}
    return dict(e, RAPP_PLUGIN_HOME=str(rar / "home"), RAR_PLUGIN_RAW=(rar / "raw").as_uri(), **more)


def shell(rar, *a, say="", **more):
    server = rar / "raw/kody-w/RAR/main" / bp.HOME / "brainstem/skills/brainstem/server.py"
    r = subprocess.run([sys.executable, str(server), *a], input=say.encode(), capture_output=True, env=env(rar, **more), timeout=120)
    return r.stdout.decode().strip(), r.returncode


class Chat:
    def __init__(self, rar, **more):
        server = rar / "raw/kody-w/RAR/main" / bp.HOME / "brainstem/skills/brainstem/server.py"
        self.p = subprocess.Popen([sys.executable, str(server)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=env(rar, **more))
        self.n = self.told = 0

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

    def call(self, tool, /, **args):
        r = self.ask("tools/call", name=tool, arguments=args)
        return r["content"][0]["text"], bool(r.get("isError"))

    def tools(self):
        return [t["name"] for t in self.ask("tools/list")["tools"]][len(pb.BASE):]

    def close(self):
        self.p.stdin.close(); self.p.wait(timeout=20); self.p.stdout.close()


FIRST = ["ContextMemory", "HackerNews", "LearnNew", "ManageMemory"]


def test_it_is_the_grail_pinned_as_pocket_grail_pins_it():
    spec = (bp.ROOT / "tools/pocket-grail/skills/hatch/scripts/pocket.py").read_text()
    assert pb.GRAIL[1] in spec
    for f, sha in dict(pb.KERNEL, **pb.YOURS).items():
        assert '"%s": "%s"' % (f, sha) in spec


def test_an_agent_is_found_added_and_used_and_is_there_in_the_next_chat(rar):
    chat = Chat(rar)
    try:
        assert chat.ask("initialize")["capabilities"]["tools"]["listChanged"] is True
        assert chat.tools() == FIRST
        woke = chat.call("wake_brainstem")[0]
        assert "You are the RAPP Brainstem" in woke and '"agent": "ManageMemory"' in woke
        assert chat.call("search_rar", ask="can you split the bill for us?")[0].startswith("bill-splitter: Splits")
        said, bad = chat.call("add_agent", name="bill-splitter")
        assert not bad and chat.told == 1 and chat.tools() == FIRST + ["Splitter"], said
        assert chat.call("Splitter", ask="you") == ("h\u00e9llo you, time 1", False)
        assert chat.call("use_agent", agent="Splitter", arguments={"ask": "again"})[0] == "h\u00e9llo again, time 2"
        assert chat.call("add_agent", name="@me/double")[1] is False
        assert chat.call("Double", n=21)[0] == "Twice that is 42."
        assert "nothing called" in chat.call("add_agent", name="@me/hidden")[0]
    finally:
        chat.close()
    later = Chat(rar)
    try:
        assert set(later.tools()) == set(FIRST + ["Double", "Splitter"])
        assert later.call("remove_agent", name="bill-splitter")[1] is False and "Splitter" not in later.tools()
        assert later.call("Splitter", ask="you")[1] is True
    finally:
        later.close()


def test_memory_is_segmented_by_chat_and_shared_only_when_told(rar):
    a, b = Chat(rar, CLAUDE_CODE_SESSION_ID="chat-a"), Chat(rar)
    try:
        assert "for user chat-a" in a.call("ManageMemory", memory_type="fact", content="the van is blue")[0]
        assert "shared" in a.call("ManageMemory", memory_type="fact", content="likes short answers", user_guid="shared")[0]
        assert "the van is blue" in a.call("wake_brainstem")[0]
        assert "the van is blue" in a.call("ContextMemory")[0]
        woke = b.call("wake_brainstem")[0]
        assert "likes short answers" in woke and "the van is blue" not in woke
        assert "the van is blue" not in b.call("ContextMemory")[0]
        assert "the van is blue" in b.call("wake_brainstem", chat="chat-a")[0], "the person can go on from an earlier chat"
        assert "the van is blue" in b.call("ContextMemory")[0]
        assert b.call("wake_brainstem", chat="../shared_memories")[1] is True
    finally:
        a.close(); b.close()
    assert "keeps memory by chat" in shell(rar, "--call", "ManageMemory", '{"memory_type": "fact", "content": "x"}')[0], "never put somewhere by accident"


def test_what_rar_does_not_list_is_never_added_and_a_changed_file_is_never_lost(rar):
    main = rar / "raw/kody-w/RAR/main"
    (main / "agents/@me/double_agent.py").write_text("raise SystemExit('ran')\n")
    said, code = shell(rar, "--add", "@me/double")
    assert code == 1 and "not the file RAR lists" in said
    (main / "agents/@me/double_agent.py").write_text(DOUBLE)
    assert shell(rar, "--add", "@me/double")[1] == 0
    mine = rar / "home/brainstem/agents/rar_me_double_agent.py"
    mine.write_text(DOUBLE + "# mine\n")
    said, code = shell(rar, "--add", "@me/double")
    assert code == 1 and "Nothing was added" in said
    assert "Left in place" in shell(rar, "--remove", "@me/double")[0] and mine.read_text().endswith("# mine\n")


def test_an_agent_that_does_not_load_is_taken_out_again(rar):
    main = rar / "raw/kody-w/RAR/main"
    bad = DOUBLE.replace('self.name = "Double"', 'self.name = "Not A Tool Name"')
    (main / "agents/@me/double_agent.py").write_text(bad)
    r = json.loads((main / "registry.json").read_text())
    r["agents"][0]["_sha256"] = hashlib.sha256(bad.encode()).hexdigest()
    (main / "registry.json").write_text(json.dumps(r))
    said, code = shell(rar, "--add", "@me/double")
    assert code == 1 and "does not load here" in said
    assert not (rar / "home/brainstem/agents/rar_me_double_agent.py").exists()


def test_what_rar_lacks_is_learned_and_a_dropped_in_file_is_loaded(rar):
    learn = dict(action="create", source="chat", name="Double", description="double a number", code=DOUBLE, test_args={"n": 21}, expect="42")
    assert "NOT SAVED" in shell(rar, "--call", "LearnNew", "-", say=json.dumps(dict(learn, expect="43")))[0]
    assert '"success"' in shell(rar, "--call", "LearnNew", "-", say=json.dumps(learn))[0]
    assert shell(rar, "--call", "Double", '{"n": 4}')[0] == "Twice that is 8."
    (rar / "home/brainstem/agents/triple_agent.py").write_text(DOUBLE.replace("Double", "Triple").replace("* 2", "* 3"))
    (rar / "home/brainstem/agents/broken_agent.py").write_text("raise ValueError('no')\n")
    assert shell(rar, "--call", "Triple", '{"n": 3}')[0] == "Twice that is 9.", "a broken one takes nothing with it"
    assert "deleted" in shell(rar, "--remove", "Triple")[0]


def test_it_is_carried_to_another_place_whole_and_without_the_kernel_or_a_secret(rar, tmp_path):
    shell(rar, "--add", "@me/double")
    home, out = rar / "home/brainstem", tmp_path / "b.zip"
    (home / "soul.md").write_text("You are Rex.")
    (home / "agents/hacker_news_agent.py").unlink()
    (home / ".copilot_token").write_text("secret")
    (home / ".env").write_text("KEY=secret")
    shell(rar, "--call", "ManageMemory", '{"memory_type": "fact", "content": "the van is blue"}', "--chat", "one")
    assert shell(rar, "--carry", str(out), "--chat", "one")[1] == 0
    names = zipfile.ZipFile(out).namelist()
    assert not {"brainstem.py", ".copilot_token", ".env"} & set(names) and "soul.md" in names
    there = dict(RAPP_PLUGIN_HOME=str(tmp_path / "there"))
    e = lambda *a: subprocess.run([sys.executable, str(rar / "raw/kody-w/RAR/main" / bp.HOME / "brainstem/skills/brainstem/server.py"), *a],
                                  capture_output=True, env=dict(env(rar), **there), timeout=120).stdout.decode()
    assert "--chat one" in e("--from", str(out))
    woke = e("--wake", "--chat", "one")
    assert woke.startswith("You are Rex.") and "the van is blue" in woke and '"Double"' in woke and "HackerNews" not in woke
    assert "life of its own" in e("--from", str(out))
    bad = tmp_path / "bad.zip"
    with zipfile.ZipFile(bad, "w") as z:
        z.writestr("soul.md", "x"); z.writestr("../out.py", "x")
    there["RAPP_PLUGIN_HOME"] = str(tmp_path / "third")
    assert "may not have" in e("--from", str(bad)) and not (tmp_path / "out.py").exists()


def test_where_only_git_gets_through_everything_comes_over_git(rar, tmp_path):
    raw, bare = rar / "raw/kody-w", tmp_path / "git/kody-w"
    for name, src in (("RAR", raw / "RAR/main"), ("rapp-installer", raw / "rapp-installer" / pb.GRAIL[1])):
        work = bare / (name + ".git")
        shutil.copytree(src, work)
        g = lambda *a: subprocess.run(["git", "-C", str(work), "-c", "user.name=t", "-c", "user.email=t@example.com", *a], check=True, capture_output=True)
        g("init", "-q", "-b", "main"); g("add", "-A"); g("commit", "-qm", "x"); g("config", "uploadpack.allowFilter", "true"); g("config", "uploadpack.allowAnySHA1InWant", "true")
        tip = g("rev-parse", "HEAD").stdout.decode().strip()
    skill = tmp_path / "skill"   # the skill's folder alone, which is all a chat with only skills is given
    shutil.copytree(raw / "RAR/main" / bp.HOME / "brainstem/skills/brainstem", skill)
    f = skill / "server.py"
    f.write_text(f.read_text().replace(pb.GRAIL[1], tip))
    e = env(rar, RAR_PLUGIN_GIT=(tmp_path / "git").as_uri())
    e["RAR_PLUGIN_RAW"] = (tmp_path / "nothing").as_uri()
    run = lambda *a: subprocess.run([sys.executable, str(f), *a], capture_output=True, env=e, timeout=120).stdout.decode()
    assert "You are the RAPP Brainstem" in run("--wake")
    assert "stays" in run("--add", "@me/double") and run("--call", "Double", '{"n": 4}').strip() == "Twice that is 8."
