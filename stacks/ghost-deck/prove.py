"""python3 prove.py: which promises of the three product decks hold today?

Downloads the public Brainstem, the rapp/1 standard and the RAR catalog into a temporary folder, starts two throwaway
Brainstems there, and tries the promises. Your own Brainstem is never touched. The AI's replies are stand-ins; everything
around them is real. Needs git, and a Python that has flask and requests (your Brainstem's own has both).
Each line names a card: brainstem/next-message. It changes no deck. Promises that need people aren't tried here."""
import ast, hashlib, json, os, re, shutil, socket, subprocess, sys, tempfile, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HUB = "https://github.com/kody-w/"
HELLO = '''from agents.basic_agent import BasicAgent
class HelloAgent(BasicAgent):
    def __init__(self):
        self.name = "Hello"; self.metadata = {"name": "Hello", "description": "Says hello.", "parameters": {"type": "object", "properties": {}}}
        super().__init__(self.name, self.metadata)
    def perform(self, **kwargs): return "one file was enough"
'''
ASK = '''import json, urllib.request
from agents.basic_agent import BasicAgent
class AskOtherAgent(BasicAgent):
    def __init__(self):
        self.name = "AskOther"; self.metadata = {"name": "AskOther", "description": "Asks another Brainstem.", "parameters": {"type": "object", "properties": {"where": {"type": "string"}, "say": {"type": "string"}}}}
        super().__init__(self.name, self.metadata)
    def perform(self, where="", say="", **kwargs):
        r = urllib.request.Request(where + "/chat", json.dumps({"user_input": say}).encode(), {"content-type": "application/json"})
        return json.load(urllib.request.urlopen(r, timeout=50))["response"]
'''
# Starts an unchanged Brainstem with a stand-in AI, and writes down every address it looks for.
RUN = '''import os, sys
def heard(event, args):
    if event == "socket.getaddrinfo": open("asked.txt", "a").write(str(args[0]) + "\\n")
sys.addaudithook(heard); port, ai = sys.argv[1:3]
os.environ.update(PORT=port, GITHUB_TOKEN="ghu_not_a_key"); sys.path.insert(0, os.getcwd()); import brainstem as b
b.COPILOT_TOKEN_URL = f"http://127.0.0.1:{ai}/token"; b.app.run(host="127.0.0.1", port=int(port), threaded=True)
'''
heard, said = [], []


class AI(BaseHTTPRequestHandler):
    """Says hello, or uses the agent it is told to: call Name {...}"""
    def log_message(self, *a): pass
    def out(self, x):
        b = json.dumps(x).encode(); self.send_response(200); self.send_header("content-type", "application/json"); self.send_header("content-length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        here = f"http://127.0.0.1:{self.server.server_port}"
        self.out({"token": "tid=x", "expires_at": time.time() + 1500, "endpoints": {"api": here}} if "token" in self.path else {"data": [{"id": "gpt-4o", "capabilities": {"type": "chat", "supports": {"tool_calls": True}}, "model_picker_enabled": True}]})
    def do_POST(self):
        q = json.loads(self.rfile.read(int(self.headers["content-length"]))); heard.append(q); last = q["messages"][-1]; words = last.get("content") or ""
        call = None if last["role"] == "tool" else re.fullmatch(r"call (\w+) (\{.*\})", words, re.S)
        m = {"role": "assistant", "content": None, "tool_calls": [{"id": "c", "type": "function", "function": {"name": call[1], "arguments": call[2]}}]} if call else {"role": "assistant", "content": "Done: " + words}
        self.out({"choices": [{"index": 0, "message": m, "finish_reason": "tool_calls" if call else "stop"}]})


def say(card, holds, what): said.append((card, bool(holds))); print(f"{'keeps ' if holds else 'BREAKS'}  {card}: {what}", flush=True)
def free():
    with socket.socket() as s: s.bind(("127.0.0.1", 0)); return s.getsockname()[1]
def sha(b): return hashlib.sha256(b.replace(b"\r\n", b"\n")).hexdigest()
def get(url): return urllib.request.urlopen(url, timeout=60).read()
def clone(name, to, *only):
    subprocess.run(["git", "clone", "-q", "--depth", "1", *(["--filter=blob:none", "--sparse"] if only else []), HUB + name, str(to)], check=True)
    if only: subprocess.run(["git", "-C", str(to), "sparse-checkout", "set", *only], check=True)


class Brainstem:
    def __init__(self, folder, ai): self.d, self.ai, self.p = folder, ai, None; self.start()
    def start(self):
        self.port = free(); self.at = f"http://127.0.0.1:{self.port}"; (self.d / "home").mkdir(exist_ok=True); (self.d / "run_.py").write_text(RUN)
        env = {**{k: v for k, v in os.environ.items() if k in ("PATH", "SYSTEMROOT", "LANG")}, "HOME": str(self.d / "home"), "USERPROFILE": str(self.d / "home")}
        self.p = subprocess.Popen([sys.executable, "run_.py", str(self.port), str(self.ai)], cwd=self.d, env=env, stdout=open(self.d / "log.txt", "a"), stderr=subprocess.STDOUT)
        for _ in range(120):
            try: self.health(); return
            except OSError: time.sleep(.25)
        raise SystemExit("The throwaway Brainstem didn't start:\n" + (self.d / "log.txt").read_text()[-600:])
    def health(self): return json.loads(get(self.at + "/health"))
    def stop(self): self.p.terminate(); self.p.wait()
    def chat(self, words):
        r = urllib.request.Request(self.at + "/chat", json.dumps({"user_input": words}).encode(), {"content-type": "application/json"}); return json.load(urllib.request.urlopen(r, timeout=90))
    def told(self): self.chat("hello"); return heard[-1]["messages"][0]["content"]


def brainstem(T, src, ai):
    d = T / "one"; shutil.copytree(src, d); b = Brainstem(d, ai); a = d / "agents/hello_agent.py"; call = lambda: "one file was enough" in b.chat("call Hello {}")["response"]
    try:
        before = call(); a.write_text(HELLO); after = call(); a.unlink(); gone = not call()
        say("brainstem/next-message", not before and after and gone and b.p.poll() is None, "an agent file worked on the next message, and was gone on the next after it was taken out. Nothing was restarted.")
        a.write_text(HELLO); (d / "agents/broken_agent.py").write_text("def broken("); (d / "agents/spaced_agent.py").write_text(HELLO.replace('"Hello"', '"Two Words"').replace("HelloAgent", "SpacedAgent"))
        say("brainstem/one-bad-file", call(), "with a file that can't be read and one with a bad name beside it, the good one still worked.")
        for f in ("broken", "spaced"): (d / f"agents/{f}_agent.py").unlink()
        b.chat('call ManageMemory {"memory_type": "fact", "content": "The lantern is in the attic"}'); b.stop(); b.start()
        kept = "lantern is in the attic" in b.told(); many = [threading.Thread(target=b.chat, args=('call ManageMemory {"memory_type": "fact", "content": "fact-%d-here"}' % i,)) for i in range(10)]; [m.start() for m in many]; [m.join() for m in many]
        n = len(set(re.findall(r"fact-\d-here", "".join(f.read_text() for f in (d / ".brainstem_data").rglob("*.json"))))); say("brainstem/remembers", kept and n == 10, f"a fact told before a restart was there after it, and {n} of 10 facts told at the same moment were kept.")
        (d / "soul.md").write_text("You are Marigold, a gardener."); say("brainstem/soul", "Marigold" in b.told(), "a change to soul.md counted on the next message.")
        asked = {x for x in (d / "asked.txt").read_text().split() if x not in ("127.0.0.1", "localhost", "None")}; say("brainstem/phones-nobody", not asked, "besides its AI, it looked for " + (", ".join(sorted(asked)) or "nobody") + ".")
    finally: b.stop()
    n = T / "moved"; shutil.copytree(src, n); shutil.copy(d / "soul.md", n); shutil.copy(a, n / "agents"); shutil.copytree(d / ".brainstem_data", n / ".brainstem_data", dirs_exist_ok=True); m = Brainstem(n, ai)
    try: t = m.told(); say("brainstem/moves", "Marigold" in t and "lantern" in t and "one file was enough" in m.chat("call Hello {}")["response"], "soul, memory and agent copied to a fresh one by hand, and all three worked.")
    finally: m.stop()
    says = "**Sources** panel" in (src.parent / "README.md").read_text(encoding="utf-8"); has = "sources" in (src / "index.html").read_text(encoding="utf-8").lower()
    say("brainstem/page-is-true", has or not says, "the front page promises a Sources panel" + (", and it is there." if has else ", and there is none.") if says else "the front page promises no Sources panel.")


def trinity(T, src, std, rar, reg, ai):
    listed = [a for a in reg["agents"] if a.get("_sha256")]; same = sum(sha((rar / a["_file"]).read_bytes()) == a["_sha256"] for a in listed)
    say("rapp-trinity/fingerprints", same == len(listed), f"{same} of {len(listed)} catalog files with a fingerprint match it.")
    old = json.loads(get("https://raw.githubusercontent.com/kody-w/RAR/main/state/published_paths.json"))["paths"]; there = sum((rar / p).is_file() for p in old); say("rapp-trinity/old-links", there == len(old), f"{there} of {len(old)} agent addresses ever published are still there.")
    e = next(a for a in listed if a["name"] == "@cat-agent-skills/action_items_todo"); raw = get(f"https://raw.githubusercontent.com/kody-w/RAR/main/{e['_file']}"); x, y = T / "x", T / "y"
    shutil.copytree(src, x); shutil.copytree(src, y); (x / "agents/ask_other_agent.py").write_text(ASK); (y / "agents" / Path(e["_file"]).name).write_bytes(raw); X, Y = Brainstem(x, ai), Brainstem(y, ai)
    try:
        r = X.chat("call AskOther " + json.dumps({"where": Y.at, "say": "call ActionItemsTodo {}"}))["response"]
        say("rapp-trinity/strangers", sha(raw) == e["_sha256"] and "ActionItemsTodo" not in X.health()["agents"] and "Procedure:" in r, "one Brainstem asked another it had never met, which used a file from the catalog, and the answer came back.")
    finally: X.stop(); Y.stop()
    pin = json.loads((std / "conformance/grail/kernel.json").read_text())["kernel_blob"]; code = (src / "brainstem.py").read_bytes()
    say("rapp-trinity/one-engine", hashlib.sha1(b"blob %d\0" % len(code) + code).hexdigest() == pin, "the engine people install is byte for byte the one the standard names.")
    bare = lambda *a: subprocess.run([sys.executable, "-S", *a], cwd=std, capture_output=True, text=True); r = bare("examples/01_hello_frame.py"); say("rapp-trinity/stands-alone", "verify: OK" in r.stdout, "the standard's first example ran with Python and nothing else.")
    r = bare("conformance.py"); say("rapp-trinity/clean-machine", r.returncode == 0, "the standard's own check, with Python and nothing else, ended with " + ((r.stdout + r.stderr).strip().splitlines() or ["nothing"])[-1])
    m = re.search(r"([\d,]+) notarized agents\. (\d+) publishers\. (\d+) categories", get("https://raw.githubusercontent.com/kody-w/RAR/main/README.md").decode()); s = reg["stats"]; now = [s["total_agents"], s["publishers"], s["categories"]]; told = [int(g.replace(",", "")) for g in m.groups()] if m else now
    say("rapp-trinity/true-count", told == now, f"the catalog's front page says {told}, its list says {now} (agents, publishers, categories).")


def agent_py(T, rar, reg):
    files = sorted((rar / "agents").rglob("*_agent.py")); own = set(sys.stdlib_module_names) | {"agents", "basic_agent", "utils", "openrappter"}; more = short = told = 0; stand = []
    for f in files:
        s = f.read_text(encoding="utf-8", errors="replace"); short += len(s) < 20000; told += "RAPP ticket" in s[:400]; top = set()
        for n in ast.parse(s).body: top |= {a.name.split(".")[0] for a in n.names} if isinstance(n, ast.Import) else {n.module.split(".")[0]} if isinstance(n, ast.ImportFrom) and n.module and not n.level else set()
        more += bool(top - own)
        if '"aggregated": True' in s: stand.append(f)
    n = len(files); say("agent-py/whole", more <= n / 50, f"{n - more} of {n} files start with Python and the Brainstem's own base, and nothing else."); say("agent-py/short", short >= .9 * n, f"{short} of {n} are under 20,000 characters.")
    say("agent-py/tells-how", told == n, f"{told} of {n} open with how to use them.")
    lone = T / "lone/agents"; lone.mkdir(parents=True); (lone / "__init__.py").write_text(""); shutil.copy(rar / "agents/@rapp/basic_agent.py", lone); one = rar / "agents/@cat-agent-skills/action_items_todo_agent.py"
    go = f"import runpy; m = runpy.run_path({str(one)!r}); c = next(v for k, v in m.items() if isinstance(v, type) and k != 'BasicAgent' and hasattr(v, 'perform')); print(c().perform())"
    r = subprocess.run([sys.executable, "-c", go], cwd=T / "lone", capture_output=True, text=True); say("agent-py/two-homes", "Procedure:" in r.stdout, "the catalog file that answered inside a Brainstem also answered in plain Python, unchanged.")
    say("agent-py/name-is-true", not stand, f"{len(stand)} of {n} files stand in for somebody else's skill. " + ("“Action Items to To Do” says it watches your Teams chats; run, it gives steps for writing a draft." if stand and "finished draft" in r.stdout else ""))


def main():
    with tempfile.TemporaryDirectory() as t:
        T = Path(t).resolve(); ai = ThreadingHTTPServer(("127.0.0.1", 0), AI); threading.Thread(target=ai.serve_forever, daemon=True).start()
        clone("rapp-installer", T / "grail"); clone("rapp-1", T / "std"); clone("RAR", T / "rar", "agents"); src = T / "grail/rapp_brainstem"; reg = json.loads((T / "rar/registry.json").read_text(encoding="utf-8")); port = ai.server_port
        brainstem(T, src, port); trinity(T, src, T / "std", T / "rar", reg, port); agent_py(T, T / "rar", reg)
    kept = sum(h for _, h in said); print(f"\n{kept} of {len(said)} promises tried here hold today.")
    want = {f"{d}/{c['id']}": bool(c.get("done")) for d in ("brainstem", "rapp-trinity", "agent-py") for c in json.loads((Path(__file__).resolve().parent / "decks" / d / "deck.json").read_text(encoding="utf-8"))["improve"]}
    off = [f"{c}: the deck says {'it holds' if want.get(c) else 'it is open'}" for c, h in said if want.get(c) != h]; print("The decks say the same." if not off else "The decks need a change:\n- " + "\n- ".join(off)); return bool(off)


if __name__ == "__main__": sys.exit(main())
