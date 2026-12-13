"""The exit test (CARDS.md §7.3): does your AI estate leave with you?

    python3 cards/exit_test.py <folder of .card.html> --grail <rapp_brainstem folder> [--json]

Take ONLY your .card.html files to a brand-new Brainstem and check that everything still works there:

1. Every card reads: its fingerprints, its 1st Edition seal if it has one, and the code it shows is the code it runs.
2. Every card inserts into an empty Brainstem through the drive, the same way a person drops one in.
3. Every agent loads as a valid tool, with nothing quarantined.
4. Leaks are named: an agent that names one model (the Brainstem picks the model, never the card), reads a host's
   own memory or chat history, or needs a key that isn't set on this computer.

No model is called and nothing leaves this computer: the Brainstem runs in this process, in a temporary folder.
Run it with a different model selected and chat with the cards for the last step a script can't take.
Exit code 0 means no host owns what these cards do.
"""
import importlib.util
import json
import os
import re
import sys
import tempfile
from io import BytesIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rar_card as rc  # noqa: E402

# A card names no model: the Brainstem chooses it. These are names of particular models, not the word "model".
MODEL_NAMES = re.compile(r"""["'](?:gpt-[0-9a-z.\-]+|o[134](?:-mini)?|claude-[a-z0-9.\-]+|gemini-[0-9a-z.\-]+|"""
                         r"""llama-?[0-9][a-z0-9.\-]*|mistral-[a-z0-9.\-]+|grok-[0-9a-z.\-]+)["']""", re.I)
# A card keeps its memory in its own storage: these are a host's own memory and history.
HOST_STORES = re.compile(r"""(?:\.claude/projects|\.claude\.json|claude\.ai/api|chatgpt\.com/backend-api|"""
                         r"""\.codex/sessions|Library/Application Support/(?:Claude|ChatGPT))""")


def leaks(source):
    out = []
    for m in sorted(set(MODEL_NAMES.findall(source))):
        out.append(f"names the model {m}: let the Brainstem choose")
    for m in sorted(set(HOST_STORES.findall(source))):
        out.append(f"reads a host's own store ({m}): keep memory in the agent's own storage")
    return out


def brainstem(grail, agents):
    """A fresh Brainstem kernel in this process, its agents folder empty but for the base class."""
    os.environ["AGENTS_PATH"] = str(agents)
    (agents / "basic_agent.py").write_bytes((Path(grail) / "agents" / "basic_agent.py").read_bytes())
    sys.path.insert(0, str(grail))
    spec = importlib.util.spec_from_file_location("exit_brainstem", Path(grail) / "brainstem.py")
    bs = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bs)
    bs.AGENTS_PATH = str(agents)
    bs.card_reviewed = lambda sha: None          # no network: reviewed or not, the person says yes here
    bs.MISSING_PACKAGES = []
    def no_install(name):                        # never install anything here: a package a card needs is named instead
        bs.MISSING_PACKAGES.append(name)
        return False
    bs._auto_install = no_install
    return bs


def run(folder, grail):
    report, ok = [], True
    with tempfile.TemporaryDirectory() as tmp:
        agents = Path(tmp) / "agents"
        agents.mkdir()
        bs = brainstem(grail, agents)
        client = bs.app.test_client()
        for f in sorted(Path(folder).glob("*.card.html")):
            row = {"file": f.name, "problems": [], "leaks": [], "agents": []}
            data = f.read_bytes()
            try:
                got = rc.read_cartridge(data)
                face = json.loads(got["face"]) if got["face"] else None
                if face and face.get("edition") and not rc.check_edition(face, got["card"]["seed"]):
                    row["problems"].append("its 1st Edition seal doesn't verify")
                for p, b in got["files"].items():
                    if p.endswith(".py"):
                        row["leaks"] += [f"{p.rsplit('/', 1)[-1]}: {x}" for x in leaks(b.decode("utf-8", "replace"))]
            except ValueError as e:
                row["problems"].append(f"doesn't read: {e}")
            label = client.post("/drive/read", data={"file": (BytesIO(data), f.name)}, content_type="multipart/form-data")
            if label.status_code != 200:
                row["problems"].append(f"the Brainstem won't read it: {label.get_json().get('error')}")
            else:
                lab = label.get_json()
                for a in lab["agents"]:
                    row["leaks"] += [f"{a['filename']}: needs {k}, not set here" for k in a["needs"]["missing"]]
                r = client.post("/agents/import", data={"file": (BytesIO(data), f.name), "accept": lab["accept"]},
                                content_type="multipart/form-data").get_json()
                if r.get("status") != "ok":
                    row["problems"].append(f"didn't insert: {r.get('error')}")
                else:
                    row["agents"] = [a["filename"] for a in r["card"]["agents"]]
            report.append(row)
        loaded = bs.load_agents()
        tools = []
        for name, agent in sorted(loaded.items()):
            try:
                tools.append(agent.to_tool()["function"]["name"])
            except Exception as e:
                ok = False
                report.append({"file": name, "problems": [f"not a valid tool: {e}"], "leaks": [], "agents": []})
        for name in sorted(set(bs.MISSING_PACKAGES)):
            report.append({"file": "(packages)", "problems": [], "agents": [],
                           "leaks": [f"needs the package {name}, which this Brainstem doesn't have: carry it in the card"]})
        quarantined = sorted(getattr(bs, "_quarantined_agents", {}).items())
        for path, why in quarantined:
            ok = False
            report.append({"file": os.path.basename(path), "problems": [f"quarantined: {why}"], "leaks": [], "agents": []})
    ok = ok and all(not r["problems"] for r in report)
    return {"ok": ok, "cards": report, "tools": tools}


def main(argv):
    if not argv or "--grail" not in argv:
        print(__doc__)
        return 2
    out = run(argv[0], argv[argv.index("--grail") + 1])
    if "--json" in argv:
        print(json.dumps(out, indent=1))
    else:
        for r in out["cards"]:
            mark = "✗" if r["problems"] else ("!" if r["leaks"] else "✓")
            print(f"{mark} {r['file']}" + (f"  ({', '.join(r['agents'])})" if r["agents"] else ""))
            for p in r["problems"]:
                print(f"    problem: {p}")
            for x in r["leaks"]:
                print(f"    leak: {x}")
        print(f"\n{len(out['tools'])} tool(s) answer in a fresh Brainstem. "
              + ("Exit test passed: these cards don't depend on any host." if out["ok"] else "Exit test FAILED."))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
