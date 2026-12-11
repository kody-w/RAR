"""guid_memory.py — run any published member on a plain Brainstem, its memory streamed in by GUID.

A sidecar: it talks to the Brainstem only through /health, /models/set and /chat, and keeps the member's memory itself.
Before a chat it puts the member's agent.py and <guid>.memory.json in the Brainstem's agents/ folder; after it, it reads
the memory back and takes both files out, so the Brainstem is bare again. The kernel is untouched.

  python3 guid_memory.py --base https://raw.githubusercontent.com/<owner>/<repo>/main/relay/identities/<member>/ \\
      --agents ~/my-brainstem/agents --say "hello" [--host http://127.0.0.1:7071] [--model claude-opus-5.5] [--keep memory.json]

Prints one Brainstem chat export (exported_at, session_id, brainstem_version, model, turns) with a run block that holds
the GUID and the memory line counts in and out. --keep writes the returned memory.json to a file you choose.
One member per Brainstem at a time: it refuses if agents/ holds anything but basic_agent.py."""
import argparse, json, os, sys, time, urllib.request, uuid
def get(u): return urllib.request.urlopen(u, timeout=60).read()
def post(host, path, body, t=900):
    r = urllib.request.Request(host + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(r, timeout=t).read())
def main():
    a = argparse.ArgumentParser(); a.add_argument("--base", required=True); a.add_argument("--agents", required=True)
    a.add_argument("--say", required=True); a.add_argument("--host", default="http://127.0.0.1:7071")
    a.add_argument("--model"); a.add_argument("--keep"); o = a.parse_args()
    base = o.base if o.base.endswith("/") else o.base + "/"; agents = os.path.expanduser(o.agents)
    extra = [f for f in os.listdir(agents) if f.endswith(".py") and f not in ("basic_agent.py", "__init__.py")]
    health = json.loads(get(o.host + "/health"))
    if extra or health.get("agents"): sys.exit("refused: the Brainstem is not bare (" + ", ".join(extra or health["agents"]) + ")")
    code = get(base + "agent.py"); mem_in = json.loads(get(base + "memory.json")); guid = mem_in["guid"]
    name = mem_in.get("member", guid).replace("-", "_") + "_agent.py"
    ap, mp = os.path.join(agents, name), os.path.join(agents, guid + ".memory.json")
    open(mp, "w").write(json.dumps(mem_in, ensure_ascii=False)); open(ap, "wb").write(code)
    t0 = time.strftime("%Y-%m-%dT%H:%M:%S"); r = {}
    try:
        if o.model: post(o.host, "/models/set", {"model": o.model}, 30)
        time.sleep(1)
        try: r = post(o.host, "/chat", {"user_input": o.say})
        except Exception as e: r = {"error": str(e)[:300]}
        mem_out = json.load(open(mp))
    finally:
        for p in (ap, mp):
            if os.path.exists(p): os.remove(p)
    if o.keep: open(o.keep, "w").write(json.dumps(mem_out, indent=1, ensure_ascii=False) + "\n")
    sid = r.get("session_id") or str(uuid.uuid4()); t1 = time.strftime("%Y-%m-%dT%H:%M:%S")
    print(json.dumps({"exported_at": t1, "session_id": sid, "brainstem_version": health.get("version"), "model": r.get("model"),
        "turns": [{"role": "user", "content": o.say, "timestamp": t0},
                  {"role": "assistant", "content": r.get("response"), "agent_logs": r.get("agent_logs"), "voice_response": r.get("voice_response"),
                   "model": r.get("model"), "session_id": sid, "timestamp": t1, **({"error": r["error"]} if r.get("error") else {})}],
        "run": {"guid": guid, "member": mem_in.get("member"), "base": base, "memory_lines_in": len(mem_in.get("memory", [])),
                "memory_lines_out": len(mem_out.get("memory", []))}}, indent=2, ensure_ascii=False))
if __name__ == "__main__": main()
