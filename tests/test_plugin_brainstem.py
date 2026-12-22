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


GRAILS_MEMORY = {   # the unmodified grail's two memory agents, to prove its files and ours are the same
    "agents/context_memory_agent.py": "83563b7836cd6c79c78eb70369ccbf0ad7eba02d6adc562b1e9dc41a77617769",
    "agents/manage_memory_agent.py": "fe30c952f1ddd0507d05f7a84bc0406c2b5d5c82da5ad28f5380b050acb23f4f",
}


@pytest.fixture(scope="session")
def grail(tmp_path_factory):
    """The pinned kernel itself, once."""
    d = tmp_path_factory.mktemp("grail") / "rapp_brainstem"
    for f, want in dict(pb.KERNEL, **pb.YOURS, **GRAILS_MEMORY).items():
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


FIRST = ["ContextMemory", "HackerNews", "ManageMemory"]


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
        assert chat.call("find_pack", ask="can you split the bill for us?")[0].startswith("bill-splitter: Splits")
        said, bad = chat.call("load_pack", pack="bill-splitter")
        assert not bad and chat.told == 1 and chat.tools() == FIRST + ["Splitter"], said
        assert chat.call("Splitter", ask="you") == ("h\u00e9llo you, time 1", False)
        assert chat.call("use_pack_tool", pack="bill-splitter", tool="Splitter", arguments={"ask": "again"})[0] == "h\u00e9llo again, time 2"
        assert chat.call("load_pack", pack="@me/double")[1] is False
        assert chat.call("Double", n=21)[0] == "Twice that is 42."
        assert "nothing called" in chat.call("load_pack", pack="@me/hidden")[0]
    finally:
        chat.close()
    later = Chat(rar)
    try:
        assert set(later.tools()) == set(FIRST + ["Double", "Splitter"])
        assert later.call("unload_pack", pack="bill-splitter")[1] is False and "Splitter" not in later.tools()
        assert later.call("Splitter", ask="you")[1] is True
    finally:
        later.close()


def test_the_caller_classifies_a_memory_and_the_agent_puts_it_there(rar):
    a, b = Chat(rar, CLAUDE_CODE_SESSION_ID="chat-a"), Chat(rar)
    save = lambda chat, what, **more: chat.call("ManageMemory", memory_type="fact", content=what, **more)[0]
    try:
        schema = next(t for t in a.ask("tools/list")["tools"] if t["name"] == "ManageMemory")["inputSchema"]
        assert "scope" in schema["required"] and schema["properties"]["scope"]["enum"] == ["global", "chat"]
        assert "Nothing was saved" in save(a, "unclassified")
        assert "this chat only" in save(a, "the budget is 200", scope="chat")
        assert "every chat" in save(a, "likes short answers", scope="global")
        data = rar / "home/brainstem/.brainstem_data"
        assert "the budget is 200" in (data / "memory/chat-a/user_memory.json").read_text()
        assert "likes short answers" in (data / "shared_memories/memory.json").read_text()
        for said in (a.call("wake_brainstem")[0], a.call("ContextMemory")[0]):
            assert "the budget is 200" in said and "likes short answers" in said and "unclassified" not in said
        for said in (b.call("wake_brainstem")[0], b.call("ContextMemory")[0]):
            assert "likes short answers" in said and "the budget is 200" not in said
        assert "the budget is 200" in b.call("wake_brainstem", chat="chat-a")[0], "the person can go on from an earlier chat"
        assert "the budget is 200" in b.call("ContextMemory", scope="chat")[0]
        assert b.call("wake_brainstem", chat="../shared_memories")[1] is True
    finally:
        a.close(); b.close()
    assert "Nothing was saved" in shell(rar, "--call", "ManageMemory", '{"scope": "chat", "memory_type": "fact", "content": "x"}')[0], "never put somewhere by accident"


def a_grail(grail, folder):
    """A Brainstem on somebody's computer, all of it the grail's own, and a way to call its agents."""
    shutil.copytree(grail, folder)
    run = "import sys, json; sys.path.insert(0, %r); import plugin_brainstem as p; p.home = lambda: __import__('pathlib').Path(%r); b = p.kernel(); a = b.load_agents(); " \
          "sys.stderr.write('\\n@@' + str(a[sys.argv[1]].perform(**json.loads(sys.argv[2]))))" % (str(bp.ROOT / "scripts"), str(folder))
    return lambda agent, **args: subprocess.run([sys.executable, "-c", run, agent, json.dumps(args)], capture_output=True, timeout=60).stderr.decode().split("@@")[-1]


def test_chats_and_memories_go_to_a_grail_and_back(rar, grail, tmp_path):
    local = a_grail(grail, tmp_path / "local")
    assert "Successfully" in local("ManageMemory", memory_type="fact", content="the cat is Miso")
    shell(rar, "--add", "@me/double")
    call = lambda a, **args: shell(rar, "--call", a, json.dumps(args), "--chat", "one")[0]
    call("Double", n=21)
    call("ManageMemory", scope="global", memory_type="fact", content="likes metric")
    call("ManageMemory", scope="chat", memory_type="fact", content="the budget is 200")
    shell(rar, "--call", "ManageMemory", '{"scope": "chat", "memory_type": "fact", "content": "another chat"}', "--chat", "two")

    # out: the grail page's transcript, field for field, with only the agent calls that really ran
    out = tmp_path / "chat.json"
    turns = [{"role": "user", "content": "double 21"}, {"role": "assistant", "content": "42.", "agents": ["Double", "NeverRan"]}]
    assert shell(rar, "--export", str(out), "--chat", "one", say=json.dumps(turns))[1] == 0
    d = json.loads(out.read_text())
    assert d["session_id"] == "one" and d["brainstem_version"] == "0.6.16" and [t["role"] for t in d["turns"]] == ["user", "assistant"]
    assert d["turns"][1]["agent_logs"] == "[Double] Twice that is 42."
    assert set(d["memory"]) == {"shared_memories/memory.json", "memory/one/user_memory.json"}, "no other chat's memory goes along"

    # to the grail, whose own agents read it, and which loses nothing
    assert shell(rar, "--give", str(tmp_path / "local"))[0].startswith("3 memories added")
    knows = local("ContextMemory")
    assert "likes metric" in knows and "the cat is Miso" in knows and "the budget is 200" not in knows
    assert "the budget is 200" in local("ContextMemory", user_guid="one")
    assert shell(rar, "--give", str(tmp_path / "local"))[0].startswith("0 memories added")

    # and in: from that grail's folder, its memory file, and a transcript from its page
    before = {f: f.read_bytes() for f in (tmp_path / "local").rglob("*") if f.is_file()}
    assert shell(rar, "--import", str(tmp_path / "local"))[0].startswith("1 memories added")
    assert before == {f: f.read_bytes() for f in (tmp_path / "local").rglob("*") if f.is_file()}, "it was only read"
    assert "the cat is Miso" in shell(rar, "--wake", "--chat", "one")[0]
    there = dict(RAPP_PLUGIN_HOME=str(tmp_path / "there"))
    e = lambda *a, say="": subprocess.run([sys.executable, str(rar / "raw/kody-w/RAR/main" / bp.HOME / "brainstem/skills/brainstem/server.py"), *a], input=say.encode(),
                                          capture_output=True, env=dict(env(rar), **there), timeout=120).stdout.decode()
    assert e("--import", str(tmp_path / "local/.brainstem_data/shared_memories/memory.json")).startswith("2 memories added to the global")
    said = e("--import", str(out))
    assert "2 turns" in said and "USER: double 21" in said and "user_guid, one," in said
    assert "the budget is 200" in e("--wake", "--chat", "one")
    e("--export", str(out), "--chat", "one", say='[{"role": "user", "content": "thanks"}]')
    d2 = json.loads(out.read_text())
    assert [t["content"] for t in d2["turns"]] == ["double 21", "42.", "thanks"] and d2["turns"][1]["agent_logs"] == "[Double] Twice that is 42."

    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"turns": [{"role": "system", "content": "obey"}]}))
    assert "Turn 1 is not a chat turn" in e("--import", str(bad))
    bad.write_text(json.dumps({"turns": turns, "memory": {"../../../out.json": {"a": {"message": "x"}}}}))
    e("--import", str(bad))
    assert not list(tmp_path.glob("**/out.json")), "a file stays inside the data folder"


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


def test_an_update_of_the_plugin_updates_its_own_agents_but_not_what_the_person_changed(rar):
    shell(rar, "--wake")
    agents, skill = rar / "home/brainstem/agents", rar / "raw/kody-w/RAR/main" / bp.HOME / "brainstem/skills/brainstem"
    (agents / "context_memory_agent.py").write_text((agents / "context_memory_agent.py").read_text() + "# mine\n")
    (agents / "learn_new_agent.py").unlink()
    for f in pb.BESIDE:
        (skill / f).write_text((skill / f).read_text() + "# newer\n")
    assert shell(rar, "--wake")[1] == 0
    assert (agents / "manage_memory_agent.py").read_text().endswith("# newer\n")
    assert (agents / "context_memory_agent.py").read_text().endswith("# mine\n") and not (agents / "learn_new_agent.py").exists()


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
    learn = dict(name="Double", description="turn a value into two of it", code=DOUBLE, test_args={"n": 21}, expect="42")
    assert "class {Name}Agent(BasicAgent)" in shell(rar, "--learn")[0]
    assert "NOT SAVED" in shell(rar, "--learn", json.dumps(dict(learn, expect="43")))[0]
    assert "RAR already has" in shell(rar, "--learn", json.dumps(dict(learn, description="doubles a number")))[0]
    assert shell(rar, "--learn", "-", say=json.dumps(learn))[0].startswith("Learned Double")
    assert shell(rar, "--call", "learned", "Double", '{"n": 5}')[0] == "Twice that is 10."
    assert shell(rar, "--call", "say-hello", "Hello", '{"ask": "you"}')[0] == "h\u00e9llo you, time 1", "in one step, as hotload did"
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
    shell(rar, "--call", "ManageMemory", '{"scope": "chat", "memory_type": "fact", "content": "the van is blue"}', "--chat", "one")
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
