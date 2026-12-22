#!/usr/bin/env python3
"""Pocket grail: a throwaway Brainstem on the unchanged grail kernel, for testing agents.

    pocket.py hatch [--fresh] [--model haiku] [--port 7171]
    pocket.py add my_agent.py            (or @publisher/slug from the RAR catalog)
    pocket.py ask "what someone would say" [--chat NAME] [--new] [--json]
    pocket.py take my_agent.py FOLDER    (copy an agent out, with any state it carries)
    pocket.py export FOLDER [--chat NAME] (the chat as the grail's own transcript file, plus agents and memory)
    pocket.py import FILE [--chat NAME]   (carry on from a transcript exported by any grail Brainstem)
    pocket.py test scenarios.json [--repeat 3]
    pocket.py status | log | stop

Every kernel file is fetched from a pinned commit and checked by sha256. The brain is the
`claude` command, reached through RAR's own_ai layer, which leaves the kernel file untouched.
Everything lives in one folder (POCKET_GRAIL_HOME, default ~/.pocket-grail). A Brainstem in
~/.brainstem is never read or changed. Standard library only.
"""
import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shlex
import shutil
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

NEST = Path(os.environ.get("POCKET_GRAIL_HOME") or Path.home() / ".pocket-grail").expanduser().absolute()
RAW = "https://raw.githubusercontent.com/kody-w/"
KERNEL = RAW + "rapp-installer/542ad72fc6a0af9f83b9f7115f91ba4af804a71f/rapp_brainstem/"
RAR = RAW + "RAR/main/"
OWN_AI = RAW + "RAR/63331b4e41cfb18da1ea7bf85ea22644cf2a3963/stacks/grail-layers/own_ai.py"
FILES = {  # grail 0.6.16, the version own_ai was proven against
    "brainstem.py": "bd55a7f0bcf5efd3f7966ca39bb146da3c25fda9a0b1ce5ba587919d3c3775f4",
    "local_storage.py": "c38667c1f65a703174c1d4a8c42cbf36d499178ead41534d0086763e681b7ccb",
    "index.html": "12a0019479dfbf4fa7e23607c66c7bd3e51c6255258a318bfb3fc4ce1c24c61b",
    "soul.md": "37d8138afdecebaa0d6216eaa3278637fe4cd2df5b946f402dcff5bc0b011d96",
    "VERSION": "e94a7f87af28a51ae948939b0fc6f3d7b9853add0d06a4ffb6df7c67c68ffcc5",
    "requirements.txt": "6bc9a8d661873b4cfd6681f8c94b0a347cfcf6fb3a463b19c45bdc4a9cb165ef",
    "agents/basic_agent.py": "701488bc00d536a7b23295e7da99c62f24e9b00f233daa325886430c736b78eb",
    "agents/context_memory_agent.py": "83563b7836cd6c79c78eb70369ccbf0ad7eba02d6adc562b1e9dc41a77617769",
    "agents/hacker_news_agent.py": "314cb08b0dc1167e3fc6799160fd178c54dfb0edc13d83c656b07b56a56620e9",
    "agents/manage_memory_agent.py": "fe30c952f1ddd0507d05f7a84bc0406c2b5d5c82da5ad28f5380b050acb23f4f",
}
OWN_AI_SHA = "54d10cbef64981c4c77346ccea2bffb99f792268dcab9781b661b9bdbc4484bc"
MARK = NEST / "pocket-grail.json"
# Applies the layer, then runs the kernel exactly as `python brainstem.py` would.
START = "import runpy, sys; sys.path[:0] = [sys.argv[1], sys.argv[2]]; import own_ai; own_ai.apply(); " \
        "k = sys.argv[1] + '/brainstem.py'; sys.argv = [k]; runpy.run_path(k, run_name='__main__')"


class Stop(Exception):
    """A problem the person can act on."""


def fetch(url, sha=None):
    try:
        with urllib.request.urlopen(url, timeout=30) as reply:
            data = reply.read()
    except OSError as exc:
        raise Stop(f"Could not download {url}: {exc}") from None
    if sha and hashlib.sha256(data).hexdigest() != sha:
        raise Stop(f"{url} does not match its pinned fingerprint. Nothing was installed.")
    return data


def state():
    try:
        return json.loads(MARK.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def call(path, data=None, headers=None, timeout=330):
    port = state().get("port")
    if not port:
        raise Stop("No pocket grail here yet. Run: pocket.py hatch")
    if isinstance(data, dict):
        data, headers = json.dumps(data).encode(), {"Content-Type": "application/json"}
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(urllib.request.Request(f"http://127.0.0.1:{port}{path}", data, headers or {}), timeout=timeout) as reply:
            return json.loads(reply.read())
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        try:
            return json.loads(body)
        except ValueError:
            raise Stop(f"The Brainstem answered {exc.code}: {body[:300]}") from None
    except TimeoutError:
        raise Stop("The Brainstem did not answer in time. See: pocket.py log") from None
    except OSError as exc:
        raise Stop(f"The pocket grail is not answering ({exc}). Run: pocket.py hatch") from None


def health():
    """This nest's own /health, or None. Another Brainstem on the same port does not count."""
    try:
        seen = call("/health", timeout=20)
    except Stop:
        return None
    where = seen.get("brainstem_dir")
    return seen if where and Path(where).resolve() == (NEST / "grail").resolve() else None


def stop():
    if not health():
        return False
    pid = state()["pid"]
    os.kill(pid, signal.SIGTERM)
    for _ in range(50):
        try:
            os.waitpid(pid, os.WNOHANG)
        except (OSError, AttributeError):
            pass
        if not health():
            return True
        time.sleep(0.1)
    raise Stop(f"The pocket grail (process {pid}) did not stop.")


def free_port(wanted):
    for port in [wanted] if wanted else range(7171, 7200):
        with socket.socket() as probe:
            if os.name == "posix":
                probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                probe.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise Stop(f"Port {wanted} is in use." if wanted else "No free port between 7171 and 7199.")


def hatch(args):
    if os.name != "posix":
        raise Stop("This runs on Linux and macOS. On Windows, use WSL.")
    claude = shutil.which("claude")
    if not claude:
        raise Stop("The `claude` command is not on this machine, and it is the Brainstem's brain here. "
                   "Use a Claude Code session (cloud, terminal or desktop).")
    if NEST.exists() and any(NEST.iterdir()) and not MARK.exists():
        raise Stop(f"{NEST} already holds something else. Set POCKET_GRAIL_HOME to another folder.")
    if stop():
        print("Stopped the earlier pocket grail.")
    if args.fresh and NEST.exists():
        shutil.rmtree(NEST)
    grail, layers, home = NEST / "grail", NEST / "layers", NEST / "home"
    for folder in (grail / "agents", layers, home, NEST / "data", NEST / "chats"):
        folder.mkdir(parents=True, exist_ok=True)
    if not MARK.exists():
        MARK.write_text("{}", encoding="utf-8")
    wanted = [(grail / name, KERNEL + name, sha) for name, sha in FILES.items()]
    for path, url, sha in wanted + [(layers / "own_ai.py", OWN_AI, OWN_AI_SHA)]:
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            path.write_bytes(fetch(url, sha))
    python = NEST / "venv" / "bin" / "python"
    ready = NEST / "venv" / ".ready"
    if not ready.exists():
        for cmd in ([sys.executable, "-m", "venv", "--clear", str(NEST / "venv")],
                    [str(python), "-m", "pip", "install", "-q", "--disable-pip-version-check", "-r", str(grail / "requirements.txt")]):
            done = subprocess.run(cmd, capture_output=True, text=True)
            if done.returncode:
                raise Stop("Could not install the kernel's packages: " + (done.stderr or done.stdout)[-600:])
        ready.touch()

    port = free_port(args.port)
    # Agents under test get a home and data folder inside the nest, and no GitHub sign-in. Claude keeps the real
    # home, which holds its own sign-in. This keeps tests tidy; it is not a security sandbox.
    env = {k: v for k, v in os.environ.items()
           if k not in ("GITHUB_TOKEN", "GH_TOKEN", "SOUL_PATH", "AGENTS_PATH", "VOICE_MODE", "PYTHONPATH")
           and not k.startswith("BRAINSTEM_")}
    brain = ["/usr/bin/env", "HOME=" + str(Path.home()), claude, "--model", args.model, "--tools", "", "--strict-mcp-config",
             "--setting-sources", "", "--no-session-persistence", "--system-prompt",
             "You are the language model inside another program. Follow the rules in the message exactly.", "-p"]
    env.update(HOME=str(home), PORT=str(port), BRAINSTEM_DATA_DIR=str(NEST / "data"), PYTHONUNBUFFERED="1",
               BRAINSTEM_AI=shlex.join(brain), BRAINSTEM_AI_STDIN="1")
    with open(NEST / "brainstem.log", "wb") as log:
        child = subprocess.Popen([str(python), "-c", START, str(grail), str(layers)], cwd=grail, env=env,
                                 stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
    MARK.write_text(json.dumps({"port": port, "pid": child.pid, "model": args.model}), encoding="utf-8")
    for _ in range(120):
        seen = health()
        if seen:
            break
        if child.poll() is not None:
            raise Stop("The kernel stopped while starting:\n" + tail(20))
        time.sleep(0.25)
    else:
        raise Stop("The kernel did not come up in time:\n" + tail(20))
    first = call("/chat", {"user_input": "Reply with one short greeting. Do not use any tools."})
    if first.get("error") or not first.get("response"):
        raise Stop(f"The kernel is up but its brain did not answer: {first.get('error')} {first.get('detail', '')}")
    print(f"Hatched. Grail {seen['version']}, kernel fingerprint checked and unchanged.\n"
          f"Address: http://localhost:{port}  Brain: claude ({args.model})  Nest: {NEST}\n"
          f"Agents: {', '.join(seen['agents'])}\nFirst words: {first['response']}")


def add(args):
    target, fields = args.agent, {}
    if target.startswith("@"):
        entry = next((a for a in json.loads(fetch(RAR + "registry.json"))["agents"] if a["name"] == target), None)
        if not entry:
            raise Stop(f"{target} is not in the public RAR catalog. If it is not published yet, add its file instead.")
        name, body = Path(entry["_file"]).name, fetch(RAR + urllib.request.quote(entry["_file"]), entry["_sha256"])
        fields["sha256"] = entry["_sha256"]
        needs = [d for d in entry.get("dependencies") or [] if d != "@rapp/basic_agent"]
        if needs:
            print("It lists other agents, which I did not add: " + ", ".join(needs))
    else:
        path = Path(target).expanduser()
        if not path.is_file():
            raise Stop(f"No file at {path}.")
        name, body = path.name, path.read_bytes()
    if not re.fullmatch(r"[A-Za-z0-9_.]+\.py", name):
        raise Stop(f"'{name}' needs a snake_case name that ends in _agent.py.")
    edge = uuid.uuid4().hex
    parts = [f'--{edge}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in fields.items()]
    parts.append(f'--{edge}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\n'
                 "Content-Type: text/x-python\r\n\r\n".encode() + body + f"\r\n--{edge}--\r\n".encode())
    reply = call("/agents/import", b"".join(parts), {"Content-Type": f"multipart/form-data; boundary={edge}"})
    if reply.get("error"):
        raise Stop("The kernel refused it: " + reply["error"])
    print(reply.get("message", "Added."))
    status(args)


def now():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def chat_file(name):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", name):
        raise Stop("A chat name uses letters, numbers, - and _ only.")
    return NEST / "chats" / (name + ".json")


def transcript(data):
    """A chat in the shape the grail page exports, held to the same rules as its import."""
    turns = data.get("turns") if isinstance(data, dict) else None
    if not isinstance(turns, list) or not turns:
        raise Stop("No turns found in that transcript.")
    for number, turn in enumerate(turns, 1):
        if not isinstance(turn, dict) or turn.get("role") not in ("user", "assistant") or not isinstance(turn.get("content"), str) \
                or not isinstance(turn.get("agent_logs"), (str, type(None))):
            raise Stop(f"Turn {number} of that transcript is not a valid chat turn.")
    if not all(isinstance(data.get(key), (str, type(None))) for key in ("session_id", "model")):
        raise Stop("That transcript's session_id and model must be text.")
    return data


def history(turns):
    """What the grail page would send along: the last 40 messages, within 60,000 characters."""
    sent = [{"role": t["role"], "content": t["content"]} for t in turns][-40:]
    while len(sent) > 1 and sum(len(m["content"]) for m in sent) > 60000:
        sent = sent[1:]
    return sent


def ask(args):
    path = chat_file(args.chat)
    chat = {"session_id": str(uuid.uuid4()), "turns": []}
    if path.exists() and not args.new:
        chat = json.loads(path.read_text(encoding="utf-8"))
        # Chats from version 1.0.0 kept bare messages.
        chat.setdefault("turns", chat.pop("history", []))
    began, asked = time.time(), now()
    session = chat.get("session_id") or str(uuid.uuid4())
    reply = call("/chat", {"user_input": args.text, "session_id": session, "conversation_history": history(chat["turns"])})
    if args.json:
        print(json.dumps(reply, indent=1, ensure_ascii=False))
    if reply.get("error"):
        raise Stop(f"The Brainstem reported an error: {reply['error']} {reply.get('detail', '')}")
    chat.update(session_id=reply["session_id"], model=reply["model"])
    chat["turns"] += [
        {"role": "user", "content": args.text, "timestamp": asked},
        {"role": "assistant", "content": reply["response"], "agent_logs": reply.get("agent_logs") or None,
         "voice_response": reply.get("voice_response"), "model": reply["model"], "session_id": reply["session_id"],
         "timestamp": now()}]
    path.write_text(json.dumps(chat, ensure_ascii=False), encoding="utf-8")
    if not args.json:
        print(f"BRAINSTEM: {reply['response']}\n\nAGENT CALLS: {reply.get('agent_logs') or 'none'}\n({time.time() - began:.1f}s)")


def export(args):
    path = chat_file(args.chat)
    if not path.exists():
        have = sorted(p.stem for p in (NEST / "chats").glob("*.json"))
        raise Stop(f"No chat named '{args.chat}'. There is: {', '.join(have) or 'none yet'}.")
    chat = json.loads(path.read_text(encoding="utf-8"))
    chat.setdefault("turns", chat.pop("history", []))
    folder = Path(args.folder).expanduser()
    folder.mkdir(parents=True, exist_ok=True)
    stamp = now()
    # Field for field what the page's Export button writes.
    out = transcript({"exported_at": stamp, "session_id": chat.get("session_id"),
                      "brainstem_version": (NEST / "grail" / "VERSION").read_text().strip(),
                      "model": chat.get("model") or "unknown", "turns": chat["turns"]})
    target = folder / f"brainstem-chat-{stamp[:19].replace(':', '-')}.json"
    target.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Transcript, {len(out['turns'])} turns: {target}\n  In the Brainstem's page, choose it with the import button.")
    added = [p for p in sorted((NEST / "grail" / "agents").glob("*_agent.py")) if "agents/" + p.name not in FILES]
    for agent in added:
        (folder / "agents").mkdir(exist_ok=True)
        shutil.copy(agent, folder / "agents" / agent.name)
    if added:
        print(f"Agents: {', '.join(p.name for p in added)} in {folder / 'agents'}\n"
              "  Drop them on the Brainstem's page, or copy them into its agents folder.")
    memory = NEST / "grail" / ".brainstem_data"
    if memory.is_dir() and any(p.is_file() for p in memory.rglob("*")):
        shutil.copytree(memory, folder / "brainstem_data", dirs_exist_ok=True)
        print(f"Memories: {folder / 'brainstem_data'}\n  For a Brainstem that has none yet: put it beside brainstem.py, "
              "renamed .brainstem_data. Do not copy it over existing memories.")


def bring(args):
    source, path = Path(args.file).expanduser(), chat_file(args.chat)
    try:
        data = transcript(json.loads(source.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        raise Stop(f"Could not read {source}: {exc}") from None
    if not MARK.exists():
        raise Stop("No pocket grail here yet. Run: pocket.py hatch")
    if path.exists() and not args.new:
        raise Stop(f"There is already a chat named '{args.chat}'. Give another --chat name, or --new to replace it.")
    path.write_text(json.dumps({k: data.get(k) for k in ("session_id", "model", "turns")}, ensure_ascii=False), encoding="utf-8")
    print(f"Imported {len(data['turns'])} turns. Carry on with: ask --chat {args.chat} \"...\"")


def take(args):
    source = NEST / "grail" / "agents" / Path(args.agent).name
    if not source.is_file():
        have = sorted(p.name for p in source.parent.glob("*_agent.py"))
        raise Stop(f"No {source.name} in the nest. It holds: {', '.join(have) or 'nothing yet'}.")
    folder = Path(args.folder).expanduser()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / source.name
    if target.exists() and target.samefile(source):
        raise Stop("That is the nest's own copy.")
    partial = folder / (source.name + ".part")
    shutil.copy(source, partial)
    os.replace(partial, target)
    print(f"Copied to {target}")


def called(reply):
    """The agents that ran, in order, from the kernel's own log lines."""
    return re.findall(r"^\[([A-Za-z0-9_-]+)\]", reply.get("agent_logs") or "", re.M)


def judge(turn, reply):
    """What this turn got wrong, or an empty list."""
    ran, wrong = called(reply), []
    if reply.get("error"):
        return [f"error: {reply['error']}"]
    if "agent" in turn:
        want = turn["agent"]
        if want is None and ran:
            wrong.append(f"no agent should run, but {', '.join(ran)} did")
        elif want is not None and want not in ran:
            wrong.append(f"{want} should run, but {', '.join(ran) or 'no agent'} did")
    for key, text in (("reply", reply.get("response") or ""), ("log", reply.get("agent_logs") or "")):
        if key in turn and not re.search(turn[key], text, re.I | re.S):
            wrong.append(f"{key} does not match /{turn[key]}/: {text[:160]!r}")
    return wrong


def scenarios(path):
    try:
        found = json.loads(Path(path).expanduser().read_text(encoding="utf-8"))
        for one in found:
            assert one["name"] and one["turns"]
            for turn in one["turns"]:
                assert isinstance(turn["say"], str) and set(turn) & {"agent", "reply", "log"}
                assert set(turn) <= {"say", "agent", "reply", "log"}
                for key in {"reply", "log"} & set(turn):
                    re.compile(turn[key])
        assert found
        return found
    except (OSError, ValueError, KeyError, TypeError, AssertionError, re.error) as exc:
        raise Stop(f"{path} is not a scenario list ({type(exc).__name__}: {exc}). It needs "
                   '[{"name": "...", "turns": [{"say": "...", "agent": "Name" or null, "reply": "regex", "log": "regex"}]}] '
                   "with at least one check on every turn.") from None


def play(one):
    session, said = str(uuid.uuid4()), []
    for number, turn in enumerate(one["turns"], 1):
        try:
            reply = call("/chat", {"user_input": turn["say"], "session_id": session, "conversation_history": said})
        except Stop as exc:
            reply = {"error": str(exc)}
        wrong = judge(turn, reply)
        if wrong:
            return [f"turn {number}, {turn['say']!r}: {w}" for w in wrong]
        said = said + [{"role": "user", "content": turn["say"]}, {"role": "assistant", "content": reply["response"]}]
    return []


def test(args):
    """Models vary, so a scenario can be repeated; it passes only when every repeat does."""
    found = scenarios(args.file)
    if not health():
        raise Stop("No pocket grail is running. Run: pocket.py hatch")
    jobs = [one for one in found for _ in range(args.repeat)]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        results = list(pool.map(play, jobs))
    failed = 0
    for n, one in enumerate(found):
        runs = results[n * args.repeat:(n + 1) * args.repeat]
        good = sum(not wrong for wrong in runs)
        failed += good < args.repeat
        print(f"{'PASS' if good == args.repeat else 'FAIL'} {good}/{args.repeat}  {one['name']}")
        for wrong in dict.fromkeys(w for run in runs for w in run):
            print(f"       {wrong}")
    print(f"{len(found) - failed} of {len(found)} scenarios passed.")
    return 1 if failed else 0


def status(args):
    seen = health()
    if not seen:
        print("No pocket grail is running. Run: pocket.py hatch")
        return
    changed = [n for n, sha in FILES.items() if not n.startswith("agents/") and
               hashlib.sha256((NEST / "grail" / n).read_bytes()).hexdigest() != sha]
    print(f"Running at http://localhost:{state()['port']}, grail {seen['version']}, "
          + (f"changed kernel files: {', '.join(changed)}" if changed else "kernel unchanged")
          + f"\nAgents: {', '.join(seen['agents'])}")
    for bad in seen.get("quarantined") or []:
        print(f"Not loaded: {bad['file']}: {bad['reason']}")


def tail(count):
    path = NEST / "brainstem.log"
    return "\n".join(path.read_text(encoding="utf-8", errors="replace").splitlines()[-count:]) if path.exists() else "No log yet."


def main():
    parser = argparse.ArgumentParser(description="A throwaway Brainstem on the unchanged grail, for testing agents.")
    subs = parser.add_subparsers(dest="cmd", required=True)
    p = subs.add_parser("hatch")
    p.add_argument("--fresh", action="store_true", help="erase the nest first (agents, memory and chats)")
    p.add_argument("--model", default="haiku", help="the claude model to think with (the grail also prefers haiku)")
    p.add_argument("--port", type=int)
    subs.add_parser("add").add_argument("agent", help="a file, or @publisher/slug")
    p = subs.add_parser("ask")
    p.add_argument("text")
    p.add_argument("--chat", default="main")
    p.add_argument("--new", action="store_true", help="start this chat over")
    p.add_argument("--json", action="store_true")
    p = subs.add_parser("export")
    p.add_argument("folder", help="where to put the transcript, added agents and memories")
    p.add_argument("--chat", default="main")
    p = subs.add_parser("import")
    p.add_argument("file", help="a transcript exported by a grail Brainstem")
    p.add_argument("--chat", default="main")
    p.add_argument("--new", action="store_true", help="replace the chat of that name")
    p = subs.add_parser("take")
    p.add_argument("agent", help="the agent's file name")
    p.add_argument("folder", help="where to put the copy")
    p = subs.add_parser("test")
    p.add_argument("file", help="a JSON list of scenarios")
    p.add_argument("--repeat", type=int, choices=range(1, 11), default=1, metavar="1-10")
    for name in ("status", "log", "stop"):
        subs.add_parser(name)
    args = parser.parse_args()
    try:
        if args.cmd == "stop":
            print("Stopped." if stop() else "It was not running.")
        elif args.cmd == "log":
            print(tail(80))
        elif args.cmd == "test":
            return test(args)
        else:
            {"hatch": hatch, "add": add, "ask": ask, "take": take, "export": export, "import": bring, "status": status}[args.cmd](args)
    except Stop as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
