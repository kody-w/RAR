#!/usr/bin/python3
"""Wish Well: Pip's abilities build themselves.

When Pip's Library finds nothing in RAR, the person may tap "Ask RAR" on their phone. Only a few plain words (the
wish, rapp-wish/1) go to the app's iCloud folder, Wishes/. OpenRappter's homeostasis carries them to the well's inbox
(heal.py). This Mac then moves each wish along, one step per tick:

  intake   each wish becomes one RAR issue, "wish: <words>" (label wish). Open wish issues written by this account on
           GitHub count too.
  build    a strong model writes the test from the wish alone; it is kept as it is for every try, and the builder sees
           an ask only after failing it. Then a second call writes one agent file as a RAR stack, stacks/wish-<words>/. It must pass every gate:
           static rules, RAR's rapp_sdk test, its own self-test, Pip's Library finding it for the wish words, the
           ghost Pip (strong model, hot-loaded, by hand) and two blind judges. Then it is pushed and opened as a PR
           labelled wish. A failure goes back to the model with the reason, at most 5 tries.
  land     a wish PR whose checks are all green is squash-merged (Kody, 2026-12-21: "Yes build until it can build
           itself"). RAR's CI then rebuilds its list, every phone reads it within a day, and Pip tells the person
           their wish is there.
  live     the wish is done only when what people get works: the plugin on RAR's main holds the very file that was
           proven, loads, and answers a real ask. Looked at again every day. Broken twice in a row: the issue opens
           again, and if the agent itself fails, a PR that undoes the merge waits for a person.

  well.py tick | intake | build | land | live | status | install | uninstall

State, logs and the ghost's runs live in ~/.wish-well/ (never in a repo). One tick runs at a time."""
import ast
import fcntl
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = Path(os.environ.get("WISH_WELL_HOME") or Path.home() / ".wish-well")
PHONE = Path.home() / "Library/Mobile Documents/iCloud~com~airaptr~raptr/Documents/Wishes"   # heal.py carries these to WISHES
WISHES = Path(os.environ.get("WISH_WELL_WISHES") or HOME / "inbox")
OPENRAPPTER = Path(os.environ.get("OPENRAPPTER_HOME") or Path.home() / ".openrappter")
REPO = os.environ.get("WISH_WELL_REPO", "kody-w/RAR")
GH_USER = os.environ.get("WISH_WELL_GH_USER", "kody-w")
RAR = Path(os.environ.get("WISH_WELL_RAR") or Path.home() / "src/RAR")                # a clone; each build is a worktree of it
AIRAPTR = Path(os.environ.get("WISH_WELL_AIRAPTR") or Path.home() / "src/ai-raptr-library")   # the ghost and Pip's Library
CLAUDE = os.environ.get("WISH_WELL_CLAUDE") or shutil.which("claude") or str(Path.home() / ".local/bin/claude")
MODEL = os.environ.get("WISH_WELL_MODEL", "opus")
TRIES = 5
DAY = 24 * 3600
ANSWER = 60   # seconds a landed agent may take
CI_TIME = 2 * 3600   # RAR's CI writes the plugin a few minutes after a merge; after this long it is missing
LABEL = "wish"
FORBIDDEN = re.compile(r"(?<![\w.])(?:exec|eval|compile|__import__)\s*\(|\bsubprocess\b|\bos\.system\b|\bos\.popen\b|\bctypes\b|\bpickle\b")
OK_CHECKS = {"SUCCESS", "SKIPPED", "NEUTRAL"}


# ---- words, names, state -------------------------------------------------------------------------------------------
def clean(words):
    """As the phone cleans them (App/PipsLibrary.swift): lower-case letters, at most 8 words. A number never passes."""
    return " ".join(re.sub(r"[^a-z]+", " ", str(words or "").lower()).split()[:8])


def wish_id(want):
    return hashlib.sha256(clean(want).encode()).hexdigest()[:16]


def names(want):
    words = clean(want).split()
    slug = ("wish-" + "-".join(words))[:56].rstrip("-")
    snake = "_".join(words[:5])
    klass = "".join(w.capitalize() for w in words[:5])
    return slug, snake, klass


def log(*a):
    HOME.mkdir(parents=True, exist_ok=True)
    line = time.strftime("%Y-%m-%dT%H:%M:%S ") + " ".join(str(x) for x in a)
    print(line, flush=True)
    with open(HOME / "well.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def load():
    try:
        return json.loads((HOME / "state.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"wishes": {}}


def save(state):
    HOME.mkdir(parents=True, exist_ok=True)
    tmp = HOME / "state.json.tmp"
    tmp.write_text(json.dumps(state, indent=1, sort_keys=True), encoding="utf-8")
    os.replace(tmp, HOME / "state.json")


# ---- outside tools --------------------------------------------------------------------------------------------------
_token = []


def gh_env():
    if not _token:
        _token.append(subprocess.run(["gh", "auth", "token", "-u", GH_USER], capture_output=True, text=True, check=True).stdout.strip())
    return dict(os.environ, GH_TOKEN=_token[0])


def gh(*args, check=True):
    p = subprocess.run(["gh", *args], capture_output=True, text=True, env=gh_env())
    if check and p.returncode != 0:
        raise RuntimeError("gh %s: %s" % (" ".join(args[:3]), (p.stderr or p.stdout).strip()[-300:]))
    return p.stdout


def git(cwd, *args, check=True):
    p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, env=gh_env())
    if check and p.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args[:2]), (p.stderr or p.stdout).strip()[-300:]))
    return p.stdout


def ask_model(prompt, timeout=900):
    """One answer from a strong model, with no tools: it can only write."""
    with tempfile.TemporaryDirectory() as empty:
        p = subprocess.run([CLAUDE, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence", "--output-format", "text"],
                           input=prompt, capture_output=True, text=True, cwd=empty, timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError("model: %s" % (p.stderr or p.stdout).strip()[-300:])
    return p.stdout


def json_in(text):
    """The one JSON object in a model's answer (a code fence around it is forgiven)."""
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    a, b = text.find("{"), text.rfind("}")
    return json.loads(text[a:b + 1])


# ---- intake ---------------------------------------------------------------------------------------------------------
def ensure_label():
    gh("label", "create", LABEL, "-R", REPO, "--color", "7C3AED", "--description", "An ability someone asked Pip for; the Wish Well builds it", check=False)


def issue_for(want):
    title = "wish: " + want
    found = json.loads(gh("issue", "list", "-R", REPO, "--label", LABEL, "--state", "all", "--search", '"%s" in:title' % title,
                          "--json", "number,title", "--limit", "20") or "[]")
    for i in found:
        if i["title"].strip() == title:
            return i["number"]
    body = ("Someone asked Pip for this, and RAR had nothing for it. Only these words came from their phone, on their tap.\n\n"
            "The Wish Well (stacks/wish-well) builds it as `stacks/%s/`, proves it, and opens a PR.") % names(want)[0]
    out = gh("issue", "create", "-R", REPO, "--title", title, "--label", LABEL, "--body", body)
    return int(out.strip().rstrip("/").split("/")[-1])


def intake(state):
    got, inbox = [], []   # inbox: files whose wish is not filed yet; they stay put until it is
    # listdir, not glob: glob says "nothing here" for a folder it may not read, and wishes would wait unseen
    for f in sorted(WISHES / n for n in (os.listdir(WISHES) if WISHES.exists() else []) if n.endswith(".json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        want = clean(d.get("want")) if d.get("schema") == "rapp-wish/1" else ""
        if want and wish_id(want) not in state["wishes"]:
            got.append(want)
        inbox.append((f, "filed" if want else "refused"))
    # Wishes written straight on GitHub, by this account only (an issue anyone opens is not built).
    for i in json.loads(gh("issue", "list", "-R", REPO, "--label", LABEL, "--state", "open", "--author", GH_USER,
                           "--json", "number,title", "--limit", "50") or "[]"):
        if i["title"].startswith("wish: "):
            want = clean(i["title"][6:])
            if want and wish_id(want) not in state["wishes"]:
                got.append(want)
    if got:
        ensure_label()
    for want in dict.fromkeys(got):
        n = issue_for(want)
        state["wishes"][wish_id(want)] = {"want": want, "issue": n, "status": "filed", "tries": 0, "reasons": [], "since": int(time.time())}
        save(state)
        log("FILED", want, "as issue #%d" % n)
    for f, where in inbox:   # only now: a wish is never lost to a moment offline
        (WISHES / where).mkdir(exist_ok=True)
        shutil.move(str(f), str(WISHES / where / f.name))
    return got


# ---- build and its gates --------------------------------------------------------------------------------------------
def is_std(top):
    """A module of Python's own standard library (found, not imported: nothing of it runs here)."""
    import importlib.util, sysconfig
    if top in sys.builtin_module_names or top in getattr(sys, "stdlib_module_names", ()):
        return True
    try:
        spec = importlib.util.find_spec(top)
    except (ImportError, ValueError):
        return False
    origin = (spec and spec.origin) or ""
    if origin in ("built-in", "frozen"):
        return True
    std = sysconfig.get_paths()["stdlib"]
    return bool(origin) and origin.startswith(std) and "site-packages" not in origin


def static_gate(code, klass):
    """RAR's rules, read from the file (no running it): manifest, one BasicAgent class, standard library only."""
    if FORBIDDEN.search(code):
        return "uses something RAR refuses: %s" % FORBIDDEN.search(code).group(0)
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return "does not parse: %s" % e
    for node in ast.walk(tree):
        mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""] if isinstance(node, ast.ImportFrom) else []
        for m in mods:
            top = m.split(".")[0]
            if not is_std(top) and m not in ("agents.basic_agent", "basic_agent"):
                return "imports %s, which is not in the standard library" % m
    if "__manifest__" not in code or '"schema": "rapp-agent/1.0"' not in code:
        return "has no rapp-agent/1.0 __manifest__"
    if not any(isinstance(n, ast.ClassDef) and n.name == klass for n in tree.body):
        return "has no class %s" % klass
    if len(code) > 200000:
        return "is over 200 KB"
    return None


def write_stack(work, want, made):
    slug, snake, klass = names(want)
    d = work / "stacks" / slug
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    agent = snake + "_agent.py"
    (d / agent).write_text(made["agent_code"].rstrip() + "\n", encoding="utf-8")
    (d / "README.md").write_text("# %s\n\n%s\n\nMade by the Wish Well (stacks/wish-well) for the wish \"%s\": one agent file, "
                                 "brought onto Pip's computer through Pip's Library like any RAR agent.\n"
                                 % (made["display_name"], made["purpose"].strip(), want), encoding="utf-8")
    files = {}
    for f in (agent, "README.md"):
        b = (d / f).read_bytes()
        files[f] = {"size": len(b), "sha256": hashlib.sha256(b).hexdigest()}
    pack = {"schema": "rapp-rar-stack/1.2", "name": slug, "display_name": made["display_name"], "version": "1.0.0",
            "maturity": "staging", "purpose": made["purpose"].strip(), "kind_label": "rapplication",
            "install": {"type": "agent_pack", "agents": [agent], "destination": "agents/"}, "files": files}
    (d / "pack.json").write_text(json.dumps(pack, indent=1) + "\n", encoding="utf-8")
    return d, d / agent


def run_py(args, cwd, env=None, timeout=120):
    p = subprocess.run(["/usr/bin/python3", "-B", *args], cwd=cwd, capture_output=True, text=True, timeout=timeout,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", **(env or {})))
    return p.returncode, p.stdout + p.stderr


def found_by_library(work, stack, want):
    """Pip's Library, as on the phone, over RAR's list with this stack in it: the wish words must find it first."""
    code = ("import json, os, sys, tempfile; from pathlib import Path\n"
            "a = Path(sys.argv[1]); sys.path[:0] = [str(a / 'tools'), str(a / 'tools/gate'), str(a / 'Pocket/app/stock/pips_rapple_computer')]\n"
            "import library_index\n"
            "d = tempfile.mkdtemp(); os.environ['RAPPLEOS_LIBRARY'] = d\n"
            "idx = library_index.from_registry(json.loads(Path(sys.argv[2]).read_text()), [sys.argv[3]])\n"
            "Path(d, 'rar.json').write_text(json.dumps(idx))\n"
            "import library_agent\n"
            "got = library_agent.look(sys.argv[4], '', idx, 1)\n"
            "print('FOUND', got[0][2]['name'] if got else '')")
    rc, out = run_py(["-c", code, str(AIRAPTR), str(work / "registry.json"), str(stack), want], cwd=str(AIRAPTR))
    m = re.search(r"^FOUND (\S*)", out, re.M)
    return m.group(1) if m else "error: " + out.strip()[-200:]


def hot_breaks(kept, hot):
    """The asks where, with only this agent's file loaded, other programs ran than in the kept chat, or it broke. How
    often one program was called is not a break: three ingredients in one call or in three is the same ability."""
    out = []
    for f in sorted(kept.glob("talk-*.json")):
        k = json.loads(f.read_text(encoding="utf-8"))
        try:
            h = json.loads((hot / f.name).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            h = {"error": "no chat", "steps": []}
        if h.get("error") or set(h["steps"]) != set(k["steps"]):
            out.append(k["case"]["say"][:80])
    return out


def ghost(label, batch, agent):
    """The ghost Pip (ai-raptr docs/GHOST.md): a Brainstem on this Mac holding the phone's own files, with this agent
    brought in as the phone's Library does it. Strong model, then hot-loaded, then by hand with no model."""
    env = {"GHOST_KEEP": str(HOME / "ghost")}
    g = str(AIRAPTR / "tools/ghost/ghost.py")
    shutil.rmtree(HOME / "ghost" / label, ignore_errors=True)   # no chat of an earlier try may stand in this one's proof
    rc, out = run_py([g, "run", label, str(batch), "card=" + str(agent)], cwd=str(AIRAPTR), env=env, timeout=1800)
    m = re.search(r"GHOST DONE \S+: (\d+) said, \d+ kept .*?, (\d+) with an error", out)
    if not m:
        return "the ghost did not finish: " + out.strip()[-300:]
    said, errors = int(m.group(1)), int(m.group(2))
    if errors:
        return "the ghost had %d of %d with an error" % (errors, said)
    keep = HOME / "ghost" / label
    klass = re.search(r"BROUGHT \S+ as (\S+)", out)
    used = [json.loads(f.read_text())["steps"] for f in sorted(keep.glob("talk-*.json"))]
    if klass and sum(klass.group(1) in s for s in used) < max(1, said - 1):
        return "the ghost's model used it in only %d of %d asks" % (sum(klass.group(1) in s for s in used), said)
    rc, out = run_py([g, "hot", label], cwd=str(AIRAPTR), env=env, timeout=1800)
    if "HOT DONE" not in out:
        return "the hot-loaded ghost did not finish: " + out.strip()[-200:]
    broke = hot_breaks(keep, AIRAPTR / "build/ghost" / (label + "-hot"))
    if broke:
        return "hot-loaded, Pip did not use it for: " + "; ".join(broke)
    rc, out = run_py([g, "byhand", label], cwd=str(AIRAPTR), env=env, timeout=600)
    m = re.search(r"BYHAND DONE \S+: (\d+) of (\d+) come back the same", out)
    if not m or m.group(1) != m.group(2):
        return "by hand, not all came back the same: " + (m.group(0) if m else out.strip()[-200:])
    return None


def failing(label, verdicts):
    """What the builder is told after the judges refuse: each refused ask, what was needed, what Pip said, and why."""
    out = []
    for n in sorted({int(x) for v in verdicts for x in re.findall(r"^(\d+) REJECT", v, re.M)}):
        f = HOME / "ghost" / label / ("talk-%02d.json" % n)
        if not f.exists():
            continue
        c = json.loads(f.read_text(encoding="utf-8"))
        why = [m.group(1) for v in verdicts for m in [re.search(r"^%d REJECT\W+(.*)$" % n, v, re.M)] if m]
        gave = [str(x.get("result"))[:400] for x in c["turns"][1].get("calls") or []]
        out.append("Asked: %s\nNeeded: %s\nYour program returned: %s\nPip said: %s\nThe judges: %s" % (
            c["case"]["say"], c["case"]["must"], " / ".join(gave) or "(it was not used)", c["answer"][:600], " / ".join(why)))
    return "\n\n".join(out)


class Refused(Exception):
    """A gate's no: the short reason (kept and posted), and the detail only the builder sees."""
    def __init__(self, why, detail=""):
        super().__init__(why)
        self.detail = detail


def judge(label):
    """Two blind judges, each a strong model with only the rubric and what was said (ai-raptr tools/gate/judge_pack.py)."""
    run = AIRAPTR / "build/ghost" / (label + ".json")
    out = HOME / "judge" / label
    shutil.rmtree(out, ignore_errors=True)
    rc, said = run_py([str(AIRAPTR / "tools/gate/judge_pack.py"), str(out), str(HOME / "judge" / (label + "-key.json")), str(run)], cwd=str(AIRAPTR))
    if rc != 0:
        return "could not pack for the judges: " + said.strip()[-200:]
    rubric, results = (out / "RUBRIC.md").read_text(), (out / "results-A.json").read_text()
    prompt = ("You are a blind judge. The rubric:\n\n%s\n\nThe results:\n\n%s\n\nEach talk row has what the person said (say), "
              "what a good answer must do (must) and the answer. Where must speaks of which program ran, judge only what "
              "the answer's words show. Apply the rubric strictly. Reply with one line per row, `<n> ACCEPT|REJECT - <short "
              "reason>`, then a last line `ACCEPTED: <count> of <total>`. Nothing else." % (rubric, results))
    verdicts, texts = [], []
    for j in (1, 2):
        text = ask_model(prompt, timeout=600)
        (out / ("judge-%d.txt" % j)).write_text(text, encoding="utf-8")
        texts.append(text)
        m = re.search(r"ACCEPTED: (\d+) of (\d+)", text)
        verdicts.append((int(m.group(1)), int(m.group(2))) if m else (0, 1))
    total = len(list((HOME / "ghost" / label).glob("talk-*.json")))
    if any(v != (total, total) for v in verdicts):   # every row read, every row accepted, by both
        raise Refused("the judges accepted %s" % ", ".join("%d of %d" % v for v in verdicts), failing(label, texts))
    return None


def fresh_worktree(slug):
    work = HOME / "work" / slug
    git(RAR, "fetch", "-q", "origin", "main")
    if work.exists():
        git(RAR, "worktree", "remove", "--force", str(work), check=False)
        shutil.rmtree(work, ignore_errors=True)
    git(RAR, "worktree", "prune")
    git(RAR, "worktree", "add", "-q", "-B", "wish/" + slug, str(work), "origin/main")
    return work


def build(state, wid):
    w = state["wishes"][wid]
    want = w["want"]
    slug, snake, klass = names(want)
    env_name = "WISH_" + snake.upper() + "_HOME"
    last = HOME / "tries" / (wid + ".py")   # the last agent written: a retry mends it, it does not start over
    feedback = ""
    if w["reasons"]:
        feedback = "\nAn earlier try was refused: %s\n%s\n" % (w["reasons"][-1], w.get("detail", ""))
        if last.exists():
            feedback += "\nMend it, for every request like these and not only for these words. That try's file:\n\n" + last.read_text(encoding="utf-8")
    prompt = (HERE / "build_prompt.md").read_text(encoding="utf-8").format(want=want, snake=snake, klass=klass, env=env_name, feedback="{feedback}").replace("{feedback}", feedback)
    w["tries"] += 1
    log("BUILD", want, "try", w["tries"])
    why, w["detail"] = None, ""
    try:
        if not w.get("asks"):   # the test comes first, from the wish alone, and stays the same for every try
            asks = json_in(ask_model((HERE / "asks_prompt.md").read_text(encoding="utf-8").format(want=want)))["asks"]
            asks = [{"say": str(a["say"]), "must": str(a["must"])} for a in asks][:5]
            if len(asks) < 3:
                raise ValueError("the test has only %d asks" % len(asks))
            w["asks"] = asks
        made = json_in(ask_model(prompt))
        for k in ("display_name", "purpose", "agent_code"):
            if not made.get(k):
                raise ValueError("the model's answer has no %s" % k)
        last.parent.mkdir(parents=True, exist_ok=True)
        last.write_text(made["agent_code"], encoding="utf-8")
        why = static_gate(made["agent_code"], klass)
        if not why:
            work = fresh_worktree(slug)
            stack, agent = write_stack(work, want, made)
            # its own self-test first: it prints the assertion that failed, which RAR's test cuts short
            with tempfile.TemporaryDirectory() as t:
                rc, out = run_py([str(agent)], cwd=t, env={env_name: t})
            why = None if rc == 0 and "self-test" in out else "its self-test: " + out.strip()[-300:]
        if not why:
            rc, out = run_py([str(work / "rapp_sdk.py"), "test", str(agent)], cwd=str(work))
            m = re.search(r"(\d+)/(\d+) tests passed", out)
            if not m or m.group(1) != m.group(2):   # the builder is told which rule, not only how many
                failed = " / ".join(re.sub(r"\s+", " ", l).strip() for l in out.splitlines() if "[FAIL]" in l)
                why = "RAR's rapp_sdk test: %s %s" % (m.group(0) if m else out.strip()[-200:], failed[:300])
        if not why:
            top = found_by_library(work, stack, want)
            why = None if top == slug else "Pip's Library finds %r for the wish, not this stack" % top
        if not why:
            label = "wish-" + wid
            batch = HOME / "ghost" / "batches" / (label + ".json")
            batch.parent.mkdir(parents=True, exist_ok=True)
            batch.write_text(json.dumps({"what": "Wish Well: %s" % want, "asks": w["asks"]}, indent=1), encoding="utf-8")
            why = ghost(label, batch, agent) or judge(label)
    except Refused as e:
        why, w["detail"] = str(e), e.detail
    except (RuntimeError, OSError, subprocess.SubprocessError) as e:
        # Not the agent's fault: the network, GitHub, the model or this Mac's sleep. The try is given back; ten in a row
        # mean something needs a person.
        w["tries"] -= 1
        w["hiccups"] = w.get("hiccups", 0) + 1
        w["status"] = "stuck" if w["hiccups"] >= 10 else "retry"
        log("HICCUP", want, "-", type(e).__name__, str(e)[:200])
        return False
    except Exception as e:   # a step that broke is a refusal like any other: said, kept, and tried again
        why = "%s: %s" % (type(e).__name__, str(e)[:300])
    w["hiccups"] = 0
    if why:
        w["reasons"].append(why)
        w["status"] = "stuck" if w["tries"] >= TRIES else "retry"
        log("REFUSED", want, "-", why)
        gh("issue", "comment", str(w["issue"]), "-R", REPO, "--body", "Try %d was refused: %s%s" % (
            w["tries"], why, "\n\nFive tries are used up; this wish waits for a person." if w["status"] == "stuck" else ""), check=False)
        return False
    proof = ("Proof, on this Mac: RAR's rapp_sdk test, its own self-test, Pip's Library finds it first for \"%s\", the ghost Pip "
             "(strong model, hot-loaded, by hand: all held), and two blind judges accepted every answer." % want)
    git(work, "add", "stacks/" + slug)
    git(work, "-c", "user.name=Wish Well", "-c", "user.email=wish-well@users.noreply.github.com", "commit", "-q", "-m",
        "stacks: %s, built for the wish \"%s\"\n\n%s" % (slug, want, proof))
    w["head"] = git(work, "rev-parse", "HEAD").strip()   # the commit that was proved: the only one land() may merge
    git(work, "push", "-q", "-f", "origin", "HEAD:refs/heads/wish/" + slug)
    if not w.get("pr"):
        url = gh("pr", "create", "-R", REPO, "--head", "wish/" + slug, "--base", "main", "--label", LABEL,
                 "--title", "stacks: %s (wish: %s)" % (slug, want),
                 "--body", "Closes #%d\n\n%s\n\nMade by the Wish Well; it merges itself once every check is green." % (w["issue"], proof))
        w["pr"] = int(url.strip().rstrip("/").split("/")[-1])
    w["status"] = "proposed"
    log("PROPOSED", want, "as PR #%d" % w["pr"])
    git(RAR, "worktree", "remove", "--force", str(work), check=False)
    return True


# ---- land -----------------------------------------------------------------------------------------------------------
def land(state):
    for wid, w in state["wishes"].items():
        if w.get("status") != "proposed" or not w.get("pr"):
            continue
        pr = json.loads(gh("pr", "view", str(w["pr"]), "-R", REPO, "--json", "state,headRefOid,statusCheckRollup,mergeable"))
        if pr["state"] == "MERGED":
            w["status"] = "landed"; w["landed"] = int(time.time()); log("LANDED", w["want"]); continue
        if pr["state"] == "CLOSED":
            w["status"] = "stuck"; w["reasons"].append("its PR was closed by a person"); continue
        if pr["headRefOid"] != w.get("head"):
            w["status"] = "stuck"; w["reasons"].append("its PR holds a commit the well did not prove; a person must look")
            log("NOT MINE", w["want"], pr["headRefOid"][:8]); continue
        checks = pr.get("statusCheckRollup") or []
        if not checks or any(c.get("status") != "COMPLETED" for c in checks):
            continue   # still running: the next tick looks again
        failed = [c.get("name") for c in checks if c.get("conclusion") not in OK_CHECKS]
        if failed:
            w["reasons"].append("RAR's checks failed: " + ", ".join(failed))
            w["status"] = "stuck" if w["tries"] >= TRIES else "retry"
            log("CHECKS FAILED", w["want"], failed)
            continue
        if pr.get("mergeable") != "MERGEABLE":
            continue
        gh("pr", "merge", str(w["pr"]), "-R", REPO, "--squash", "--match-head-commit", pr["headRefOid"])
        w["status"] = "landed"; w["landed"] = int(time.time())
        log("MERGED", w["want"], "PR #%d" % w["pr"])


# ---- live: what people get ------------------------------------------------------------------------------------------
def published(slug, into):
    """RAR main's plugin for this stack, laid in a folder as an AI's plugin host lays it. None when it is not there."""
    names_ = git(RAR, "ls-tree", "--name-only", "origin/main", "tools/plugins/%s/" % slug).split()
    if not names_:
        return None
    for name in names_:
        if name.endswith((".py", ".json")):
            (into / Path(name).name).write_text(git(RAR, "show", "origin/main:" + name), encoding="utf-8")
    return into


def live_fault(wid, w, now):
    """(whose, why) when what RAR serves for this wish is broken, "" when it works, None when it is too soon to say.
    whose is "agent" when the proven file itself fails, else "plugin"."""
    slug, snake, _ = names(w["want"])
    proven = hashlib.sha256((HOME / "tries" / (wid + ".py")).read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory() as t:
        box, home = Path(t) / "plugin", Path(t) / "home"
        box.mkdir(); home.mkdir()
        if not published(slug, box):
            return None if now - w.get("landed", 0) < CI_TIME else ("plugin", "RAR's main has no plugin for it")
        agents = json.loads((box / "rar.json").read_text(encoding="utf-8"))["agents"]
        if proven not in agents.values():
            return ""   # a person has changed the agent since: theirs to look after, and never run here
        env = {"HOME": str(home)}   # throwaway: nothing it remembers lands in this Mac's own ~/.rapp
        rc, out = run_py([str(box / "server.py"), "--list"], cwd=str(home), env=env)
        try:
            tools = [x["name"] for x in json.loads(out.strip().splitlines()[-1])["tools"]]
        except (ValueError, KeyError, IndexError):
            tools = []
        if rc != 0 or not tools:
            return "plugin", "the plugin does not load: " + out.strip()[-300:]
        for a in w.get("asks") or []:
            try:
                rc, out = run_py([str(box / "server.py"), "--call", tools[0], json.dumps({"ask": a["say"]})], cwd=str(home), env=env, timeout=ANSWER)
            except subprocess.TimeoutExpired:
                return "agent", "no answer to \"%s\" in %d seconds" % (a["say"], ANSWER)
            if rc != 0 or not out.strip():
                return "agent", "it fails on \"%s\": %s" % (a["say"], out.strip()[-300:] or "no answer")
    return ""


def live(state, now=None):
    """Whether each landed wish works as people get it. One bad look may be this Mac or a half-written main, so a fault
    counts the second time in a row."""
    now = now or time.time()
    due = [(k, w) for k, w in state["wishes"].items()
           if w["status"] == "landed" or w.get("faults") or (w["status"] in ("done", "broken") and now - w.get("looked", 0) >= DAY)]
    due = [(k, w) for k, w in due if w["status"] in ("landed", "done", "broken")]
    if not due:
        return
    git(RAR, "fetch", "-q", "origin", "main")
    for wid, w in due:
        fault = live_fault(wid, w, now)
        if fault is None:
            continue
        w["looked"] = int(now)
        if not fault:
            if w["status"] != "done":
                log("LIVE", w["want"], "- the plugin on RAR's main answers")
                if w["status"] == "broken":
                    gh("issue", "close", str(w["issue"]), "-R", REPO, "--comment", "It works again as RAR serves it.", check=False)
            w["status"], w["faults"] = "done", 0
            continue
        whose, why = fault
        if w["status"] == "broken":
            continue   # already said; looked at again tomorrow
        w["faults"] = w.get("faults", 0) + 1
        log("FAULT", w["want"], "-", why)
        if w["faults"] < 2:
            continue
        w["status"], w["faults"] = "broken", 0
        w["reasons"].append("live: " + why)
        said = "What RAR serves for this wish is broken: " + why
        gh("issue", "reopen", str(w["issue"]), "-R", REPO, "--comment", said, check=False)
        if whose == "agent" and not w.get("undo"):   # written, and left: taking something out of RAR is a person's call
            w["undo"] = gh("pr", "revert", str(w["pr"]), "-R", REPO, "--title", "Undo stacks: %s" % names(w["want"])[0],
                           "--body", said + "\n\nWritten by the Wish Well. It does not merge itself.").strip()
            log("UNDO", w["want"], w["undo"])


# ---- the tick -------------------------------------------------------------------------------------------------------
def alone(work):
    """Runs work(state) with the well's lock held, so launchd's tick and a person's command never cross."""
    HOME.mkdir(parents=True, exist_ok=True)
    with open(HOME / "tick.lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            log("the well is already at work"); return
        (HOME / "heartbeat").write_text(str(int(time.time())))   # heal.py reads this: a well that stops is noticed
        state = load()
        try:
            work(state)
        finally:
            save(state)


def next_wish(state):
    return next((k for k, w in sorted(state["wishes"].items(), key=lambda kv: (kv[1]["tries"], kv[1].get("since", 0)))
                 if w["status"] in ("filed", "retry")), None)


def turn(state):
    """One step for each part. A part that breaks (offline, a service down) is said and left for the next tick."""
    def part(name, fn):
        try:
            fn()
        except Exception as e:
            log("SKIPPED", name, "-", type(e).__name__, str(e)[:200])
        save(state)
    part("intake", lambda: intake(state))
    part("land", lambda: land(state))
    part("live", lambda: live(state))
    wid = next_wish(state)
    if wid:   # one build a tick: each is minutes of a strong model
        part("build", lambda: build(state, wid))


def tick():
    alone(turn)


def status():
    for wid, w in sorted(load()["wishes"].items(), key=lambda kv: kv[1].get("since", 0)):
        print("%-10s %-40s issue #%s%s tries %d%s" % (w["status"], w["want"], w.get("issue"), (" PR #%s" % w["pr"]) if w.get("pr") else "",
                                                      w["tries"], (" | " + w["reasons"][-1][:80]) if w["reasons"] and w["status"] != "done" else ""))


def register():
    """Names heal.py in OpenRappter's pack index, so homeostasis carries the phone's wishes and watches the well."""
    packs = OPENRAPPTER / "synapse/packs"
    if not packs.is_dir():
        print("no OpenRappter here: wishes come from GitHub issues only"); return
    PHONE.mkdir(parents=True, exist_ok=True); (HOME / "inbox").mkdir(parents=True, exist_ok=True)
    f = packs / "wish-well.json"
    tmp = packs / "wish-well.json.tmp"
    tmp.write_text(json.dumps({"pack": "wish-well", "rooms": {}, "installed": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                               "tend": {"command": [os.path.realpath(sys.executable), str(HOME / "bin/heal.py")],
                                        "reads": [str(HOME)], "writes": [str(HOME / "inbox"), str(PHONE)]}}, indent=1), encoding="utf-8")
    os.replace(tmp, f)
    print("REGISTERED heal.py with OpenRappter: %s" % f)


PLIST = Path.home() / "Library/LaunchAgents/com.kody-w.wish-well.plist"


def install(every=900):
    """Copies the well to ~/.wish-well/bin and has launchd tick it every 15 minutes. caffeinate keeps the Mac from
    idling to sleep in the middle of a tick, and only then; while the Mac sleeps the well waits, and goes on after."""
    b = HOME / "bin"
    b.mkdir(parents=True, exist_ok=True)
    for f in ("well.py", "build_prompt.md", "asks_prompt.md", "heal.py"):
        shutil.copyfile(HERE / f, b / f)
    path = ":".join([str(Path(CLAUDE).parent), str(Path(shutil.which("gh") or "/opt/homebrew/bin/gh").parent), "/usr/bin", "/bin", "/usr/sbin", "/sbin"])
    PLIST.write_text("""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
 <key>Label</key><string>com.kody-w.wish-well</string>
 <key>ProgramArguments</key><array><string>/usr/bin/caffeinate</string><string>-i</string><string>/usr/bin/python3</string><string>%s</string><string>tick</string></array>
 <key>StartInterval</key><integer>%d</integer>
 <key>RunAtLoad</key><true/>
 <key>EnvironmentVariables</key><dict><key>PATH</key><string>%s</string></dict>
 <key>StandardOutPath</key><string>%s</string>
 <key>StandardErrorPath</key><string>%s</string>
</dict></plist>
""" % (b / "well.py", every, path, HOME / "launchd.log", HOME / "launchd.log"), encoding="utf-8")
    register()
    uid = os.getuid()
    subprocess.run(["launchctl", "bootout", "gui/%d" % uid, str(PLIST)], capture_output=True)
    subprocess.run(["launchctl", "bootstrap", "gui/%d" % uid, str(PLIST)], check=True)
    print("INSTALLED com.kody-w.wish-well: every %d s, from %s" % (every, b / "well.py"))


def uninstall():
    subprocess.run(["launchctl", "bootout", "gui/%d" % os.getuid(), str(PLIST)], capture_output=True)
    PLIST.unlink(missing_ok=True)
    (OPENRAPPTER / "synapse/packs/wish-well.json").unlink(missing_ok=True)
    print("UNINSTALLED com.kody-w.wish-well (state stays in %s)" % HOME)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "tick": tick()
    elif cmd == "intake": alone(intake)
    elif cmd == "land": alone(land)
    elif cmd == "live": alone(live)
    elif cmd == "build": alone(lambda st: build(st, next_wish(st)) if next_wish(st) else print("nothing to build"))
    elif cmd == "install": install()
    elif cmd == "uninstall": uninstall()
    else: status()
