#!/usr/bin/env python3
"""Counts what two decks say about the public RAR: decks/public-rar, what it is, and decks/public-rar-rival, what it has more than once.

  python3 prove_rar.py      in a copy of RAR with git. Python 3.10 or newer, nothing to install, about ten seconds

It only reads. Numbers move with every build, so a card is wrong only when what it promises began or stopped being true.
What needs GitHub's own lists (open alarms, finished branches, failed runs) or a person isn't counted here."""
import collections, hashlib, json, os, re, statistics, subprocess, sys
from pathlib import Path

H = Path(__file__).resolve().parent; R = H.parents[1]; said = []
F = [f for f in subprocess.run(["git", "ls-files", "-z"], cwd=R, capture_output=True, text=True, check=True).stdout.split("\0") if f and (R / f).is_file()]
SIZE = {f: (R / f).stat().st_size for f in F}
text = lambda p: (R / p).read_text(encoding="utf-8", errors="replace")
data = lambda p: json.loads(text(p))
mb = lambda *at: round(sum(s for f, s in SIZE.items() if f.startswith(at)) / 1e6)


def say(card, holds, what): said.append((card, bool(holds))); print(f"{'keeps ' if holds else 'BREAKS'}  {card}: {what}", flush=True)
def lines(p): return [x.strip() for x in text(p).splitlines() if len(x.strip()) > 12]
def alike(a, b): A, B = lines(a), set(lines(b)); return int(100 * sum(x in B for x in A) / len(A))
def runs(*a): return subprocess.run([sys.executable, *a], cwd=R, capture_output=True, text=True)


def what_it_is(reg):
    A = [a for a in reg["agents"] if a.get("_sha256") and not a.get("_stub_sha256")]; n = len(A)
    one = sum(a["_file"].endswith((".py", ".py.card")) and (R / a["_file"]).is_file() for a in A); say("one-agent-one-file", one == n, f"{one} of {n} agents in the list are one file with Python in it.")
    r = runs("scripts/check_url_stability.py"); m = re.search(r"ledger entries : (\d+)", r.stdout); say("address-forever", r.returncode == 0, f"RAR's own check: {m[1] if m else '?'} addresses are promised since 1 August 2026, and " + ("every one still answers." if r.returncode == 0 else "not every one answers."))
    r = runs("scripts/check_ratchet.py"); say("only-tidier", r.returncode == 0, f"{r.stdout.count('[ok]')} counts of clutter may only go down, and " + ("none went up." if r.returncode == 0 else "one went up."))
    ok = sum(hashlib.sha256((R / a["_file"]).read_bytes()).hexdigest() == a["_sha256"] for a in A); say("what-was-checked", ok == n, f"{ok} of {n} agent files have the fingerprint that the list says.")
    t = text("store.html"); live = "releases/latest/download" not in t and "api/v1/stats/downloads.json" in t; say("right-file", live, "the store looks up which file is published." if live else "the store's download button takes whatever the newest seasonal release holds, and nothing checks that it is there.")
    got = sum(v.get("downloads", 0) > 0 for v in data("state/downloads.json")["agents"].values()); rows = data("state/downloads.json"); say("every-download-counts", len(rows.get("cards", {})) > 0 and sum("file" in v for v in rows["agents"].values()) > n * .9, f"{len(rows['agents'])} of {n} agents have a file that GitHub counts, {got} of them were ever taken, and {len(rows.get('cards', {}))} cards have one.")
    tier = collections.Counter(a.get("quality_tier") for a in A); rev = [x for v in data("state/reviews.json")["agents"].values() for x in v if x["text"].strip() != "Your review"]; say("which-is-good", tier["verified"] >= n / 4 or len(rev) >= 20, f"{tier['verified']} of {n} agents are marked as verified. Reviews with words of their own: {len(rev)}.")
    c = collections.Counter(a.get("category") for a in A); say("a-real-shelf", c["general"] < n / 5, f"{c['general']} of {n} agents are on the shelf “general”, and {sum(v == 1 for v in c.values())} shelves hold one agent.")
    p = sum(not a.get("platforms") for a in A); say("runs-on-mine", p == 0, f"{p} of {n} don't say where they run.")
    d = sum(len(a.get("description", "")) > 200 or "\n" in a.get("description", "") for a in A); say("one-line", d == 0, f"{d} of {n} need more than one line to say what they do.")
    big = sum(int(float(int(a["_seed"]))) != int(a["_seed"]) and not isinstance(a["_seed"], str) for a in A if a.get("_seed")); say("number-that-fits", big == 0, f"{big} of {n} card numbers change when a browser reads them.")
    need = [a for a in A if a.get("requires_env")]; told = sum(all((e if isinstance(e, str) else e.get("name", "")) in text(f"a/{a['name']}/agent.md") for e in a["requires_env"]) for a in need if (R / f"a/{a['name']}/agent.md").is_file()); say("says-what-it-needs", told == len(need), f"{len(need)} agents need a setting before they work. The page made for an AI says so for {told}.")
    s = collections.Counter(x.get("maturity") for x in reg["stack_packs"] if x.get("status") != "retired"); say("something-wins", s["production"] >= 5, f"of {sum(s.values())} stacks {s['staging']} are on trial and {s['production']} has come out of it.")


def more_than_once(reg):
    A = [a for a in reg["agents"] if a.get("_sha256") and not a.get("_stub_sha256")]; n = len(A); all_ = round(sum(SIZE.values()) / 1e6); old = mb("versions/api/", "versions/registry/")
    say("whole-list-again", old < all_ / 4, f"{old} of {all_} MB are old lists, kept whole at every change.")
    x = [mb("cards/faces/"), mb("api/v1/faces/"), mb("versions/api/v1/faces/")]; say("one-picture", sum(v > 5 for v in x) == 1, f"the cards' pictures are kept in three places: {x[0]}, {x[1]} and {x[2]} MB.")
    w = [p for p in F if p.startswith(".github/workflows/") and re.search(r'git add |FILES="', text(p))]; say("who-saves-what", len(w) <= 1, f"{len(w)} workflows each carry their own list of files to save.")
    say("one-catalog", False, f"{n} agents are listed whole in " + ", ".join(f"{p} ({SIZE[p] // 1024:,} KB)" for p in ("registry.json", "api/v1/catalog.json", "api/v1/index.json", "api/v1/front.json", "api/v1/cards.json")) + ".")
    r = [f for f in F if f.endswith("/run_agent.py")]; say("one-runner", len(r) <= 2, f"run_agent.py is there {len(r)} times, in {len({(R / f).read_bytes() for f in r})} version" + ("s." if len({(R / f).read_bytes() for f in r}) != 1 else "."))
    low = [f.lower().replace("-", "_") for f in F]; per = []
    for a in A: p, s = a["name"].strip("@").lower().replace("-", "_").split("/"); s = re.sub("_agent$", "", s); per.append(sum(p in f and s in f for f in low))
    say("agent-many-files", statistics.median(per) <= 6, f"one agent brings {statistics.median(per):.0f} files with it. That is the middle one of {n}.")
    v = alike("virtual-brainstem-summon.html", "virtual-brainstem.html"); say("one-browser-brainstem", v < 50, f"two pages are a Brainstem in the browser, and {v}% of their lines are the same.")
    v = alike("cards/press.html", "cards/index.html"); say("one-card-page", v < 50, f"{v}% of the lines of the press page are in the card page too.")
    v = alike("rapp_skill.md", "rapp_skills.md"); say("one-skill-file", v < 50, f"rapp_skill.md and rapp_skills.md are {v}% the same, and skill.md is a third one.")
    d = sum(a["_install_filename"] not in text(f"a/{a['name']}/agent.md") for a in A if (R / f"a/{a['name']}/agent.md").is_file()); say("one-file-name", d == 0, f"for {d} of {n} agents the list and the agent's page don't give the same name for the installed file.")
    t = [int(m.replace(",", "")) for p in ("README.md", "skill.md") for m in re.findall(r"([\d,]+)\+? (?:notarized )?agents\b", text(p))]; t = sorted({x for x in t if x > 100}); n_ = len(reg["agents"]); say("one-size", t in ([], [n_]), f"RAR has {n_} agents. Its own texts say {' and '.join(f'{x:,}' for x in t)}.")
    r = runs("scripts/check_near_duplicates.py", "--report"); m = re.search(r"(\d+) clusters covering (\d+) agents", r.stdout); say("twins", bool(m) and int(m[1]) == 0, f"RAR's own check finds {m[1] if m else '?'} groups of agents that do nearly the same, {m[2] if m else '?'} agents in all.")
    names = collections.defaultdict(set); [names[os.path.basename(f)].add(hashlib.sha256((R / f).read_bytes()).hexdigest()) for f in F if f.endswith("_agent.py") and not f.startswith("versions/")]; k = sum(len(v) > 1 for v in names.values()); say("same-name", k < 10, f"{k} agent file names stand for more than one content.")
    ten = [f for f in F if f.split("/")[0] in ("scout", "orappter", "blog", "rappterpedia", "incubator", "private-rar-template")]; say("lodgers", len(ten) < 200, f"{len(ten):,} files belong to six other products that live in RAR.")
    shop = [p for p in ("index.html", "store.html", "front.html", "discover.html") if (R / p).is_file()]; say("one-shop-window", len(shop) <= 1, f"{len(shop)} pages are for finding an agent: {', '.join(shop)}.")


def main():
    reg = data("registry.json"); what_it_is(reg); print(); more_than_once(reg); state = {}
    for d in ("public-rar", "public-rar-rival"):
        p = H / "decks" / d / "deck.json"
        if p.is_file(): state.update({c["id"]: "keeps" if c.get("done") else "open" if c.get("built") else c["who"] for c in json.loads(p.read_text(encoding="utf-8"))["improve"]})
    odd = [i for i, h in said if i in state and state[i] not in ("locked", "open") and (state[i] == "keeps") != h]; none = [i for i, _ in said if state and i not in state]; bent = [i for i, h in said if state.get(i) == "locked" and not h]
    print(f"\n{sum(h for _, h in said)} hold, {sum(not h for _, h in said)} don't." + (f" The decks are out of date on: {', '.join(odd)}." if odd else " The decks say the same.") + (f" No card for: {', '.join(none)}." if none else "") + (f" A LOCKED PROMISE IS BROKEN: {', '.join(bent)}." if bent else "")); return 1 if odd or none or bent else 0


if __name__ == "__main__": raise SystemExit(main())
