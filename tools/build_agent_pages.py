"""One page for every skill, an agent or a stack: what the front page says about it, the button that takes it, and its file
to read. An agent has a plain-text counterpart for AIs beside it.

build_registry.py writes them all: python3 build_registry.py. tests/test_skill_pages.py holds them to the front page's words.
"""

from __future__ import annotations

from html import escape
import json
import re
from pathlib import Path
from urllib.parse import quote

from tools.stamp_ticket import ROOT, SITE, agent_path, page_url, ticket_text


SKILL_URL = "https://kody-w.github.io/grail-layers/skills/rar-easy-mode/SKILL.md"
COPIED = ("Copied. Paste it into an AI that can run commands on your computer: Copilot in VS Code, Claude Code or Codex. "
          "It adds {} and tries it out.")
# Seen on clean machines on 26 December 2026: the first Brainstem took five to six minutes.
SLOW = " If you have no Brainstem yet, it installs one first. That takes about six minutes, and asks you to sign in with GitHub."
ADDED = "Copied. Paste it into an AI that can run commands on your computer, like Claude Code or Codex. It needs no Brainstem."
ASKS = ROOT / "state" / "asks.json"
WORDS = json.loads(ASKS.read_text(encoding="utf-8")) if ASKS.exists() else {}
SAID, BUILT_IN = WORDS.get("cards", {}), WORDS.get("built_in", [])
# RAR keeps every agent as a skill of its own too, for an AI without a Brainstem: its folder, by the agent's name.
COPIES = ROOT / "scout" / "catalog" / "catalog.json"
FOLDERS = {s["identity"]: f"scout/bundles/{s['bundle']}/skills/{s['skill_name']}"
           for s in (json.loads(COPIES.read_text(encoding="utf-8"))["skills"] if COPIES.exists() else []) if s.get("source_kind") == "rar-agent"}


def alone(name: str) -> str:
    """The folder of a skill that any AI can use by itself, or nothing: some only make sense inside a Brainstem."""
    works = name in FOLDERS and name not in BUILT_IN and not SAID.get(name, {}).get("stuck")
    return FOLDERS[name] if works and "rainstem" not in WORDS.get("skills", {}).get(name, {}).get("needs", "") else ""


# The front page's own colours: "Read it first" leads here, and it has to feel like the same place.
PAGE_STYLE = """
:root{color-scheme:dark;--bg:#0d1117;--ink:#e6edf3;--muted:#8b949e;--line:#30363d;--accent:#58a6ff}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.6 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:720px;margin:0 auto;padding:56px 16px 80px}
h1{font-size:clamp(34px,7vw,52px);line-height:1.1;margin:0 0 20px;letter-spacing:-.02em;overflow-wrap:anywhere}
.found p{margin:0 0 16px}
.found{margin-bottom:32px}
.needs{font-weight:600}
.get{display:inline-block;font:600 16px/1.5 ui-sans-serif,system-ui,sans-serif;background:#238636;color:#fff;border:0;border-radius:12px;padding:11px 20px;cursor:pointer;text-decoration:none}
.get:hover{background:#2ea043}
.get:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid var(--accent);outline-offset:4px}
.plain{font:inherit;font-size:16px;background:none;border:0;padding:0;color:var(--accent);text-decoration:underline;cursor:pointer}
@media (pointer:coarse){.plain{padding:9px 0}main summary{padding:7px 0}}
.done{font-size:16px;color:var(--muted)}
.done:empty{display:none}
.words{overflow-wrap:anywhere;user-select:all;font:14px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace}
main details{border-top:1px solid var(--line);padding:16px 0;color:var(--muted);font-size:16px}
summary{cursor:pointer;font-weight:600;color:var(--ink)}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.6 ui-monospace,SFMono-Regular,Menlo,monospace}
a{color:var(--accent)}
footer{margin-top:32px;font-size:14px;color:var(--muted)}
@media(max-width:640px){main{padding-top:32px}}
"""


# Every one of this library's 95 agents says in its own file that its data is made up (read on 26 December 2026).
ALL_MADE_UP = {"aibast-agents-library"}


def needs_of(agent, said):
    """What somebody will need: in plain words from state/asks.json, or at least the names of the settings the file asks for."""
    env = agent.get("requires_env") or []
    return said.get("needs") or (f"{' and '.join(env)} set in your Brainstem's settings" if env and agent["name"] not in SAID else "")


def first_sentence(text, most=150):
    """The first sentence, cut at a word when it runs on."""
    text = re.sub(r"\s+", " ", text or "").strip()
    one = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", text)[0]
    return one if len(one) <= most else one[:most].rsplit(" ", 1)[0].rstrip(" ,;:(\u2014-") + "\u2026"


def where(agent):
    """Where the real one lives, in a sentence for a person. The front page and the agent's own page both say it."""
    source, names = agent["source"], [f"Microsoft {p}" if not n else p for n, p in enumerate(agent.get("platforms", []))]
    if source.get("source_id") in ALL_MADE_UP:
        return f"It shows the idea on made-up data and lives in the {source['source_name']}. RAR only shows the way."
    made_for = " and ".join([", ".join(names[:-1]), names[-1]] if len(names) > 1 else names)
    return f"It was made for {made_for}, not for a Brainstem, and lives in {source['source_name']}. RAR only shows the way."


def elsewhere(agent: dict) -> bool:
    """RAR only points to it: the file under this name holds general steps, not the real skill."""
    return bool((agent.get("source") or {}).get("aggregated"))


def get_line(name: str) -> str:
    """What "Get it" copies: the same line as on the front page."""
    return f"Follow {SKILL_URL} and give me {name}. Test it for me."


def add_line(folder: str) -> str:
    """The line for any AI, with no Brainstem. It says yes to a free package: without that, an AI stops and asks (tried on 31 December 2026)."""
    return (f"Add this one skill to yourself: https://github.com/kody-w/RAR/tree/main/{folder} (the whole folder, and nothing else from there; "
            "its SKILL.md says how to run it). If it needs a free Python package, install it. Then use it once and show me what it does.")


def agent_markdown(agent: dict) -> str:
    path = agent_path(agent)
    raw_url = f"{SITE}/{quote(str(path), safe='@/')}"
    title = f"{agent['display_name']} ({agent['name']})"
    text = f"# {title}\n\n{agent['description']}\n\n"
    said = SAID.get(agent["name"], {})   # the same words as on the page for people
    if agent["name"] in BUILT_IN:
        text += "Every Brainstem already has this.\n\n"
    if needs_of(agent, said):
        text += f"Needs {needs_of(agent, said)}.\n\n"
    if said.get("stuck"):
        text += f"Can't run in today's Brainstem: {said['stuck']}. The steps below will not get it to work.\n\n"
    if agent.get("type") == "stub":
        source = agent["_source"]
        text += (
            "GATED LISTING: this public file is metadata, NOT executable agent code.\n"
            "Do not copy the .py.stub into the agents folder. Your person needs read "
            f"access to {source['repo']} and their own GitHub credentials.\n\n"
            "1. Brainstem: if http://localhost:7071/health does not answer, run:\n"
            "   curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash\n"
            "2. In your paired Brainstem chat, ask:\n"
            f"   rar install {agent['name']}\n"
            "   It resolves the private source using your own gh auth access. "
            "No restart is needed.\n"
            '3. Open http://localhost:7071, or POST /chat {"user_input": "..."}; '
            'the reply is in "response".\n\n'
            "Can't run commands (a web chat AI)? Give your person these steps.\n"
        )
    elif elsewhere(agent):
        return (
            text + f"{where(agent)}\nThe real one: {agent['source']['upstream_url']}\n\n"
            "Don't load RAR's own file of this name as if it were that skill: it holds general steps only.\n\n"
            f"Page: {page_url(agent)}\nPlain text for AIs: {page_url(agent)}agent.md\n"
        )
    else:
        lines = ticket_text(agent).splitlines()[1:-1]
        text += "\n".join(line.removeprefix("# ") for line in lines) + "\n"
    text += (
        "\nOnly load code you trust. If that filename already exists, keep a backup "
        "and inspect it before replacing it. Configure any required environment "
        "variables and dependencies before use.\n"
    )
    env = agent.get("requires_env") or []
    deps = agent.get("dependencies") or []
    if env:
        text += f"Required environment variables: {', '.join(env)}\n"
    if deps:
        text += f"Dependencies: {', '.join(deps)}\n"
    return (
        text + f"\nRaw file: {raw_url}\n"
        f"Page: {page_url(agent)}\n"
        f"Plain text for AIs: {page_url(agent)}agent.md\n"
    )


def page(name: str, title: str, say: str, needs: str, body: str, files: list[str], footer: str, url: str, listed: str = "") -> str:
    """One page for every skill, agent or stack, in the words of the front page."""
    root = "../" * (name.count("/") + 2)
    title, say = escape(title), escape(say)
    if files:
        urls = f"{SITE}/{listed} and every .py file it lists" if len(files) > 2 else " and ".join(f"{SITE}/{quote(f, safe='@/')}" for f in files)
        ask = f"Read {urls} and tell me in plain words what it does, what it can reach on my computer and what it sends away. Don't run it."
        body += (f'<p><button type="button" class="plain" data-copy="{escape(ask, quote=True)}" '
                 'data-after="Copied. Paste it into any AI that can open a web address.">Have your AI explain it first</button>')
        if name in FOLDERS and name not in BUILT_IN and "RAR doesn't have" not in SAID.get(name, {}).get("stuck", ""):
            if alone(name):   # the big button does that already
                body += (f' &middot; <button type="button" class="plain" data-copy="{escape(get_line(name), quote=True)}" '
                         f'data-after="{escape(COPIED.format(title) + SLOW, quote=True)}">Add it to a Brainstem</button>')
            else:
                body += (f' &middot; <button type="button" class="plain" data-any-ai data-copy="{escape(add_line(FOLDERS[name]), quote=True)}" '
                         f'data-after="{ADDED}">Use it without a Brainstem</button>')
        body += '</p>\n'
    if "data-copy=" in body:
        body += '<p class="done" role="status"></p>\n'
    read = "".join(
        f'<details class="file"><summary>Read {escape("the file" if len(files) == 1 else f.rsplit("/", 1)[-1])}</summary>'
        f'<pre data-file="{escape(f, quote=True)}"><a href="https://github.com/kody-w/RAR/blob/main/{escape(quote(f, safe="@/"), quote=True)}">'
        'Read it on GitHub</a></pre></details>\n' for f in files)
    destinations = (
        ("Find", "index.html"), ("Stacks", "distros.html"),
        ("Decks", "cards/decks/index.html"), ("Install", "install.html"),
        ("For work", "discover.html"), ("Full store", "store.html"),
        ("Add yours", "submit.html"), ("For AIs", "llms.txt"),
    )
    fallback = "".join(f'<a href="{root}{target}">{label}</a>' for label, target in destinations)
    needs = f' <span class="needs">You\'ll need {escape(needs)}.</span>' if needs else ""
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{title} - RAR</title>\n<meta name="description" content="{say}">\n'
        f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{say}">\n'
        f'<link rel="canonical" href="{escape(url, quote=True)}">\n<link rel="stylesheet" href="{root}nav.css">\n'
        f'<style>{PAGE_STYLE}</style>\n<script src="{root}nav.js" defer></script>\n<script src="{root}scripts/get.js" defer></script>\n'
        f'</head>\n<body>\n<nav id="rar-nav" aria-label="Primary" data-root="{root}">\n'
        f'<a class="rar-brand" href="{root}index.html"><span class="rar-brand-mark">R</span>RAPP Agent Repository</a>\n'
        f'<span class="rar-primary"><noscript><span class="rar-nav-fallback">{fallback}</span></noscript></span>\n'
        '<details class="rar-more"><summary>More</summary><div class="rar-more-content"></div></details>\n</nav>\n<main>\n'
        f'<section class="found">\n<h1>{title}</h1>\n<p>{say}{needs}</p>\n{body}</section>\n{read}<footer>{footer}</footer>\n</main>\n</body>\n</html>\n'
    )


def take(name: str, title: str) -> str:
    """The button, and the same line in words for somebody without JavaScript."""
    folder = alone(name)
    line, after = (add_line(folder), ADDED) if folder else (get_line(name), COPIED.format(title) + SLOW)
    line = escape(line, quote=True)
    said = SAID.get(name, {}).get("asks") or []
    return (
        f'<p><button type="button" class="get"{" data-any-ai" if folder else ""} data-copy="{line}" data-after="{escape(after, quote=True)}" data-start>Get it</button></p>\n'
        f'<noscript><p>Paste this into your AI: <span class="words">{line}</span></p></noscript>\n'
        + (f"<p>Then say to your {'AI' if folder else 'Brainstem'}: \u201c{escape(said[0])}\u201d</p>\n" if said else "")
    )


def agent_page_contents(agent: dict) -> dict[str, str]:
    """Render the two owned filenames without writing or creating directories."""
    path, name, said = str(agent_path(agent)), agent["name"], SAID.get(agent["name"], {})
    files = [path]
    if agent.get("type") == "stub":
        files, body = [], (
            "<p>Its maker keeps this file private. You need to be let in, and your own GitHub sign-in.</p>\n"
            f'<p><a class="get" href="{escape("https://github.com/" + agent["_source"]["repo"], quote=True)}">See who makes it</a></p>\n')
    elif (agent.get("source") or {}).get("upstream_removed"):
        files, body = [], f"<p>{escape(agent['source']['source_name'])}, where it lived, has taken it away. There is nothing to get here any more.</p>\n"
    elif elsewhere(agent):
        files, body = [], (f"<p>{escape(where(agent))}</p>\n"
                           f'<p><a class="get" href="{escape(agent["source"]["upstream_url"], quote=True)}">Open it there</a></p>\n')
    elif said.get("stuck"):
        body = f"<p>In today's Brainstem it can't work: {escape(said['stuck'])}.</p>\n"
    elif name in BUILT_IN:
        body = '<p>Every <a href="../../../install.html">Brainstem</a>, the AI on your own computer, already has this. Just ask it.</p>\n'
    else:
        body = take(name, agent["display_name"])
    return {"agent.md": agent_markdown(agent),
            "index.html": page(name, agent["display_name"], said.get("say") or first_sentence(agent["description"]), needs_of(agent, said),
                               body, files, f'Made by {escape(agent.get("author") or name.split("/")[0])} | <a href="agent.md">Plain text for AIs</a>', page_url(agent))}


RUNS = ("_agent.py", "_sense.py", "_page.py", "_organ.py")  # what the installer (grail-layers' packs.py) puts into a Brainstem


def stack_page_contents(pack: dict, titles: dict[str, str]) -> dict[str, str]:
    """A stack gets the same page, at a/<name>/. Every file it puts into a Brainstem can be read there, and what comes along is named."""
    name, said, readme = pack["name"], SAID.get(pack["name"], {}), f"https://github.com/kody-w/RAR/tree/main/{pack['path']}#readme"
    install = json.loads((ROOT / pack["path"] / "pack.json").read_text(encoding="utf-8")).get("install") or {}
    files = [f for f in sorted(pack["files"]) if f.endswith(RUNS) and "/" not in f]
    files += [p["file"] for p in install.get("parts") or [] if p["id"] in install.get("seed", [p["id"]])]
    if pack.get("status") == "retired":  # Its address was given out, so it still answers: why it is gone, and what to take.
        gone, use = pack["retired"], pack["retired"].get("replacement")
        body, files = f"<p>Retired {escape(gone['since'])}: {escape(gone['reason'])}</p>\n", []
        said = {**said, "needs": ""}
        if use:
            body += f'<p><a class="get" href="../{quote(use, safe="@/")}/">Take this one instead</a></p>\n'
    elif said.get("stuck"):
        body = f"<p>In today's Brainstem it can't work: {escape(said['stuck'])}.</p>\n"
    elif pack.get("opens"):  # It puts nothing into a Brainstem. Its button says what it does instead.
        label, address = pack["opens"]
        body, files = f'<p><a class="get" href="{escape(address if "://" in address else "../../" + address, quote=True)}">{escape(label)}</a></p>\n', []
    else:
        body = take(name, pack["display_name"])
        along = [f'<a href="../{quote(n)}/">{escape(titles[n])}</a>' for n in install.get("includes") or [] if n in titles]
        if along:
            body += f'<p>It brings along {" and ".join([", ".join(along[:-1]), along[-1]] if len(along) > 1 else along)}.</p>\n'
    beside = [f for f in sorted(pack["files"]) if re.search(r"\.(py|js|sh)$", f) and f not in files]
    if beside and "data-copy=" in body:
        body += (f'<p>Its folder also holds {", ".join(map(escape, beside))}. Get it doesn\'t add {"that" if len(beside) == 1 else "those"}: '
                 f'<a href="{readme}">what {"it is" if len(beside) == 1 else "they are"} for</a>.</p>\n')
    about = ROOT / pack["path"] / "README.md"
    if re.search(r"\bapp\b", said.get("needs", "")) and about.is_file() and re.search(r"https://\S+/#rapp=", about.read_text(encoding="utf-8")):
        body += f'<p><a href="{readme}">Where to get the app</a></p>\n'
    more = "" if pack.get("opens", [None, None])[1] == readme else f'<a href="{readme}">More about it</a>'
    return {"index.html": page(name, pack["display_name"], said.get("say") or first_sentence(pack["purpose"]), said.get("needs", ""),
                               body, [f"{pack['path']}/{f}" for f in files], more, f"{SITE}/a/{name}/", f"{pack['path']}/pack.json")}


def gone_page_contents(name: str) -> dict[str, str]:
    """Its address was given out, so it still answers. It says that there is nothing to get here any more."""
    say = "This one was taken out of RAR. There is nothing to get here any more."
    return {"agent.md": f"# {name}\n\n{say}\n",
            "index.html": page(name, name, say, "", '<p><a class="get" href="../../../index.html">Look for another</a></p>\n', [], "", f"{SITE}/a/{name}/")}


def build_agent_pages(agents: list[dict], root: Path = Path("."), stacks: list[dict] = ()) -> int:
    changed = 0
    titles = {p["name"]: p["display_name"] for p in stacks}
    life = root / "state" / "agent_lifecycle.json"
    gone = [n for n, a in json.loads(life.read_text(encoding="utf-8"))["agents"].items() if a["status"] != "active"] if life.exists() else []
    for thing, contents in [(a, agent_page_contents(a)) for a in agents] + [(p, stack_page_contents(p, titles)) for p in stacks] \
            + [({"name": n}, gone_page_contents(n)) for n in gone if (root / "a" / n).is_dir()]:
        directory = root / "a" / thing["name"]
        if thing.get("status") == "retired" and not directory.is_dir():
            continue   # it was gone before stacks had pages
        directory.mkdir(parents=True, exist_ok=True)
        for filename, content in contents.items():
            path = directory / filename
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                path.write_text(content, encoding="utf-8")
                changed += 1
    return changed
