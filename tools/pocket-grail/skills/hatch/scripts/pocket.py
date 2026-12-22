#!/usr/bin/env python3
"""Pocket grail: a throwaway Brainstem on the unchanged grail kernel, for testing agents.

    pocket.py hatch [--fresh] [--model haiku] [--port 7171]
    pocket.py add my_agent.py            (or @publisher/slug from the RAR catalog)
    pocket.py ask "what someone would say" [--chat NAME] [--new] [--json]
    pocket.py status | log | stop

Every kernel file is fetched from a pinned commit and checked by sha256. The brain is the
`claude` command, reached through RAR's own_ai layer, which leaves the kernel file untouched.
Everything lives in one folder (POCKET_GRAIL_HOME, default ~/.pocket-grail). A Brainstem in
~/.brainstem is never read or changed. Standard library only.
"""
import argparse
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


def ask(args):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", args.chat):
        raise Stop("A chat name uses letters, numbers, - and _ only.")
    path = NEST / "chats" / (args.chat + ".json")
    chat = {"session_id": str(uuid.uuid4()), "history": []}
    if path.exists() and not args.new:
        chat = json.loads(path.read_text(encoding="utf-8"))
    began = time.time()
    reply = call("/chat", {"user_input": args.text, "session_id": chat["session_id"], "conversation_history": chat["history"]})
    if args.json:
        print(json.dumps(reply, indent=1, ensure_ascii=False))
    if reply.get("error"):
        raise Stop(f"The Brainstem reported an error: {reply['error']} {reply.get('detail', '')}")
    chat["history"] += [{"role": "user", "content": args.text}, {"role": "assistant", "content": reply["response"]}]
    path.write_text(json.dumps(chat), encoding="utf-8")
    if not args.json:
        print(f"BRAINSTEM: {reply['response']}\n\nAGENT CALLS: {reply.get('agent_logs') or 'none'}\n({time.time() - began:.1f}s)")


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
    for name in ("status", "log", "stop"):
        subs.add_parser(name)
    args = parser.parse_args()
    try:
        if args.cmd == "stop":
            print("Stopped." if stop() else "It was not running.")
        elif args.cmd == "log":
            print(tail(80))
        else:
            {"hatch": hatch, "add": add, "ask": ask, "status": status}[args.cmd](args)
    except Stop as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
