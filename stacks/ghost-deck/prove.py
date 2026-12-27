"""python3 prove.py: which promises of the product decks hold today?

Downloads the public Brainstem, rapp/1, one public history and the RAR catalog into a temporary folder, and two files of
another public library's engine. It starts throwaway Brainstems there and tries the promises. Your own Brainstem is never
touched. The AI's replies are stand-ins; everything around them is real. Needs git, and a Python that has flask and requests
(your Brainstem's own has both).
Each line names a card: brainstem/next-message. It changes no deck. Promises that need people aren't tried here."""
import ast, difflib, hashlib, json, os, re, shutil, socket, subprocess, sys, tempfile, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HUB = "https://github.com/kody-w/"
OTHER = "https://raw.githubusercontent.com/microsoft/aibast-agents-library/main/rapp_brainstem/"   # another library, with an engine and a number of its own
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


def contract(std, src, what, *args):
    """rapp/1's own test of an engine, held against the public one: how many answers are the same, out of how many. It brings its own AI, its own folder and its own addresses."""
    r = subprocess.run([sys.executable, "-B", f"conformance/grail/{what}.py", *args], cwd=std, env={**os.environ, "GRAIL_DIR": str(src), "GRAIL_PYTHON": sys.executable}, capture_output=True, text=True)
    m = re.search(r"(\d+) of (\d+) (?:scenarios identical|mutants caught)", r.stdout); return (int(m[1]), int(m[2])) if m else (0, 0)


def trinity(T, src, std, reg, ai):
    e = next(a for a in reg["agents"] if a["name"] == "@cat-agent-skills/action_items_todo"); raw = get(f"https://raw.githubusercontent.com/kody-w/RAR/main/{e['_file']}"); x, y = T / "x", T / "y"
    shutil.copytree(src, x); shutil.copytree(src, y); (x / "agents/ask_other_agent.py").write_text(ASK); (y / "agents" / Path(e["_file"]).name).write_bytes(raw); X, Y = Brainstem(x, ai), Brainstem(y, ai)
    try:
        r = X.chat("call AskOther " + json.dumps({"where": Y.at, "say": "call ActionItemsTodo {}"}))["response"]
        say("rapp-trinity/strangers", sha(raw) == e["_sha256"] and "ActionItemsTodo" not in X.health()["agents"] and "Procedure:" in r, "one Brainstem asked another it had never met, which used a file from RAR, and the answer came back.")
    finally: X.stop(); Y.stop()
    other = T / "other"; shutil.copytree(src, other)
    try: [(other / f).write_bytes(get(OTHER + f)) for f in ("brainstem.py", "VERSION")]
    except OSError as why: print(f"not tried  rapp-trinity/one-engine: the other library's engine couldn't be fetched ({why}).", flush=True)
    else:
        a, b = [(d / "brainstem.py").read_text(encoding="utf-8").splitlines() for d in (src, other)]; lines = sum(l[:1] in "+-" and l[:3] not in ("+++", "---") for l in difflib.unified_diff(a, b, n=0, lineterm=""))
        same, of = contract(std, src, "run", "--candidate", f"grail:{other}"); caught, one = contract(std, src, "mutants", "--only", "session-id")   # that one forgets which chat it is in
        (other / "agents" / Path(e["_file"]).name).write_bytes(raw); o = Brainstem(other, ai)
        try: works = "Procedure:" in o.chat("call ActionItemsTodo {}")["response"]
        finally: o.stop()
        say("rapp-trinity/one-engine", 0 < of == same and works and 0 < one == caught, f"another library's engine, numbered {(other / 'VERSION').read_text().strip()} and different in {lines} lines, gave the same answer in {same} of {of} cases, and a skill from RAR {'worked' if works else 'did not work'} in it. One broken on purpose was {'refused' if caught else 'let through'}.")
    r = bare(std, "examples/01_hello_frame.py"); say("rapp-trinity/stands-alone", "verify: OK" in r.stdout, "the first example of rapp/1 ran with Python and nothing else.")


def bare(std, *a): return subprocess.run([sys.executable, "-S", "-B", *map(str, a)], cwd=std, env={**os.environ, "PYTHONIOENCODING": "utf-8"}, capture_output=True, encoding="utf-8")   # Python, and nothing that was added to it
def one_letter(x):
    """Changes one letter in the first text it finds."""
    for k, v in x.items() if isinstance(x, dict) else enumerate(x):
        m = re.search("[a-y]", v) if isinstance(v, str) else None
        if m: x[k] = v[:m.start()] + chr(ord(m[0]) + 1) + v[m.end():]; return True
        if isinstance(v, (dict, list)) and one_letter(v): return True
    return False


def rapp1(T, std):
    clone("rapp-body", T / "body"); look = lambda: bare(std, "rapp_check.py", T / "body"); L = sorted((T / "body/frames").glob("[0-9]*.json")); f = L[len(L) // 2]; before = look(); d = json.loads(f.read_text(encoding="utf-8"))
    one_letter(d["payload"]); f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8"); after = look(); no = [l for l in after.stdout.splitlines() if "✗" in l]
    fine = before.returncode == 0 and f"{len(L)} frames conform" in before.stdout; shows = after.returncode != 0 and len(no) == 1 and f"frames/{f.name}" in no[0]
    say("rapp-1/it-shows", fine and shows, f"a public history of {len(L)} records {'passed' if fine else 'did not pass'} the check. With one letter changed in one of them, the check {'refused that one and named it' if shows else 'did not name that one'}.")
    first = re.search(r"```bash\n(git clone .*?)```", (std / "README.md").read_text(encoding="utf-8"), re.S); told = bool(first) and "rapp_check.py" in first[1]; r = bare(std, "conformance.py")
    say("rapp-1/clean-machine", before.returncode == 0 and told and r.returncode == 0, f"with Python and nothing else, the check for your own files {'answered' if before.returncode == 0 else 'failed'}, and the first steps on the page {'name it' if told else 'never name it'}. The standard's own check ended with " + ((r.stdout + r.stderr).strip().splitlines() or ["nothing"])[-1])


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
        brainstem(T, src, port); trinity(T, src, T / "std", reg, port); rapp1(T, T / "std"); agent_py(T, T / "rar", reg)
    kept = sum(h for _, h in said); print(f"\n{kept} of {len(said)} promises tried here hold today.")
    here = Path(__file__).resolve().parent; want = {f"{d.name}/{c['id']}": bool(c.get("done")) for d in (here / "decks/brainstem", here / "decks/rapp-trinity", here / "decks/agent-py", here.parent / "rapp-trinity/decks/rapp-1") for c in json.loads((d / "deck.json").read_text(encoding="utf-8"))["improve"]}
    off = [f"{c}: " + ("no deck has this card" if c not in want else f"the deck says {'it holds' if want[c] else 'it is open'}") for c, h in said if want.get(c) != h]; print("The decks say the same." if not off else "The decks need a change:\n- " + "\n- ".join(off)); return bool(off)


if __name__ == "__main__": sys.exit(main())
