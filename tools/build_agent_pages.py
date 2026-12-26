"""Deterministic, human-first ticket pages with a plain-text AI counterpart.

Regenerate with build_agent_pages(json.loads(Path("registry.json").read_text())["agents"]).
The line for an AI is the one in index.html's agent window; tests enforce byte-for-byte parity.
What an agent does and needs, and what people ask it, comes from state/asks.json, like the answers on the front page.
"""

from __future__ import annotations

from functools import cache
from html import escape
import json
from pathlib import Path
from urllib.parse import quote

from tools.stamp_ticket import SITE, agent_path, page_url, ticket_text


SKILL_URL = "https://kody-w.github.io/grail-layers/skills/rar-easy-mode/SKILL.md"
ASKS = Path(__file__).resolve().parents[1] / "state" / "asks.json"
CAN_RUN = "an AI that can run commands on your computer: Copilot in VS Code, Claude Code or Codex"
PAGE_STYLE = """
:root{--bg:#f7f5f0;--card:#fff;--ink:#1c1f23;--muted:#5b636b;--line:#e4e0d6;--accent:#0f766e;--soft:#0f766e14}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.6 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:720px;margin:0 auto;padding:56px 16px 80px}
h1{font-size:clamp(34px,7vw,52px);line-height:1.1;margin:0 0 20px;letter-spacing:-.02em;overflow-wrap:anywhere}
.does{font-size:21px;line-height:1.5;margin:0 0 12px;overflow-wrap:anywhere}
.needs{color:var(--muted);margin:0 0 12px}
.asked{margin:28px 0 4px;color:var(--muted)}
.promises{list-style:none;padding:0;margin:0 0 36px}
.promises li{padding:10px 0;border-bottom:1px solid var(--line);overflow-wrap:anywhere}
.start{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px}
.start p{margin:0 0 16px}
.start p:last-child{margin-bottom:0}
.start .line{overflow-wrap:anywhere}
.on-phone .start,.on-phone .next{display:none}
.go{display:inline-block;font-weight:600;background:var(--accent);color:#fff;border-radius:10px;padding:10px 18px;text-decoration:none}
#on-a-phone{margin:0 0 24px;color:var(--muted)}#on-a-phone:not([hidden]){display:grid;gap:12px}
button{font:600 16px/1.5 ui-sans-serif,system-ui,sans-serif;background:var(--accent);color:#fff;border:0;border-radius:10px;padding:10px 18px;cursor:pointer}
button:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid var(--accent);outline-offset:4px}
.start .copy-status{font-size:14px;color:var(--muted);margin:12px 0 0}
.copy-status:empty{display:none}
.next{margin:16px 0 28px;font-size:16px;color:var(--muted)}
main details{margin-top:48px;border-top:1px solid var(--line);padding-top:16px;color:var(--muted);font-size:16px}
summary{cursor:pointer;font-weight:600;color:var(--ink)}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.6 ui-monospace,SFMono-Regular,Menlo,monospace}
a{color:var(--accent)}
footer{margin-top:32px;font-size:14px;color:var(--muted)}
@media(max-width:640px){main{padding-top:32px}.start{padding:18px}}
"""
COPY_SCRIPT = """
document.getElementById('copy-prompt')?.addEventListener('click', async () => {
  const prompt = document.getElementById('copy-source');
  const status = document.getElementById('copy-status');
  const done = 'Copied. Paste it into CAN_RUN.';
  try {
    await navigator.clipboard.writeText(prompt.value);
    status.textContent = done;
  } catch (error) {
    prompt.hidden = false;
    prompt.focus();
    prompt.select();
    try {
      if (!document.execCommand('copy')) throw new Error('Copy was blocked');
      prompt.hidden = true;
      status.textContent = done;
    } catch (fallbackError) {
      status.textContent = "Your browser didn't let me copy. The line is selected, copy it by hand. " + fallbackError.message;
    }
  }
});
""".replace("CAN_RUN", CAN_RUN)


# Nothing can be installed on a phone. What helps there is getting the page onto the computer.
PHONE_SCRIPT = """
if (matchMedia('(hover: none) and (pointer: coarse)').matches) {
  const note = document.getElementById('on-a-phone'), send = note.querySelector('button');
  note.hidden = false;
  document.body.classList.add('on-phone');
  send.addEventListener('click', async () => {
    try {
      if (navigator.share) await navigator.share({title: document.title, url: location.href});
      else { await navigator.clipboard.writeText(location.href); send.textContent = 'Link copied'; }
    } catch (error) {
      if (error.name !== 'AbortError') send.textContent = location.href;
    }
  });
}
"""


def lives_elsewhere(agent: dict) -> dict:
    """The library that an indexed skill lives in. RAR only shows the way there."""
    source = agent.get("source") or {}
    return source if source.get("aggregated") else {}


@cache
def _plain_words() -> dict:
    return json.loads(ASKS.read_text(encoding="utf-8"))["cards"] if ASKS.is_file() else {}


def plain_words(agent: dict) -> dict:
    """What people wrote down about it: say, needs, asks, and stuck when it can't run in today's Brainstem."""
    return _plain_words().get(agent["name"], {})


def ai_line(agent: dict) -> str:
    """The one line a person gives to their AI, or nothing when RAR can't give them this agent."""
    if agent.get("type") == "stub" or lives_elsewhere(agent) or plain_words(agent).get("stuck"):
        return ""
    return f"Follow {SKILL_URL} and give me {agent['name']}. Test it for me."


def agent_markdown(agent: dict) -> str:
    path = agent_path(agent)
    raw_url = f"{SITE}/{quote(str(path), safe='@/')}"
    spa_url = f"{SITE}/#agent/{quote(agent['name'], safe='@/')}"
    title = f"{agent['display_name']} ({agent['name']})"
    text = f"# {title}\n\n{agent['description']}\n\n"
    words = plain_words(agent)
    if words.get("needs"):
        text += f"Needs {words['needs']}.\n\n"
    if words.get("stuck"):
        text += f"Can't run in today's Brainstem: {words['stuck']}. The steps below will not get it to work.\n\n"
    if home := lives_elsewhere(agent):
        text += (
            f"Lives in {home['source_name']}: {home['upstream_url']}\n"
            "Take it from there. What RAR has is a signpost: an agent that says what the skill does "
            "and where it is. These steps load the signpost.\n\n"
        )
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
    else:
        lines = ticket_text(agent).splitlines()[1:-1]
        text += "\n".join(line.removeprefix("# ") for line in lines) + "\n"
        if path.name.endswith(".py.card"):
            text += (
                "\nThis download is a Python .py.card package. Before chatting, "
                f"rename {path.name} to {path.name.removesuffix('.card')} "
                "in the agents folder so the Python loader discovers it.\n"
            )
        elif not path.name.endswith("_agent.py"):
            filename = agent.get("_install_filename") or f"{path.stem}_agent.py"
            text += (
                f"\nBefore chatting, rename {path.name} to {filename} in the "
                "agents folder so the Python loader discovers its _agent.py suffix.\n"
            )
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
        f"Browse in RAR: {spa_url}\n"
        f"Page: {page_url(agent)}\n"
        f"Plain text for AIs: {page_url(agent)}agent.md\n"
    )


def agent_page_contents(agent: dict) -> dict[str, str]:
    """Render the two owned filenames without writing or creating directories."""
    agent_path(agent)
    markdown = agent_markdown(agent)
    words = plain_words(agent)
    opening = f'<p class="does">{escape(words.get("say") or agent["description"])}</p>\n'
    if words.get("needs"):
        opening += f'<p class="needs">You\'ll need {escape(words["needs"])}.</p>\n'
    if asks := words.get("asks", [])[:3]:
        opening += (
            '<p class="asked">Ask it, for example</p>\n<ul class="promises">'
            + "".join(f"<li>\u201c{escape(ask)}\u201d</li>" for ask in asks) + "</ul>\n"
        )
    raw_url = f"{SITE}/{quote(str(agent_path(agent)), safe='@/')}"
    spa_url = f"{SITE}/#agent/{quote(agent['name'], safe='@/')}"
    root = "../../../"
    destinations = (
        ("Find", "index.html"), ("Stacks", "distros.html"),
        ("Decks", "cards/decks/index.html"), ("Install", "install.html"),
        ("Skills", "skills.html"), ("Ranking", "front.html"),
        ("Full store", "store.html"), ("For AIs", "llms.txt"),
    )
    fallback = "".join(
        f'<a href="{root}{target}">{label}</a>' for label, target in destinations
    )
    if agent.get("type") == "stub":
        start = (
            '<section class="start" aria-label="Private agent access">\n'
            '<p>This agent has private source. You need read access and your own '
            'GitHub credentials before installing it.</p>\n'
            f'<a href="{escape(spa_url, quote=True)}">Request access in RAR</a>\n'
            '</section>\n'
        )
    elif home := lives_elsewhere(agent):
        start = (
            '<section class="start" aria-label="Where it lives">\n'
            f"<p>This lives in {escape(home['source_name'])}. RAR only shows the way.</p>\n"
            f'<a class="go" href="{escape(home["upstream_url"], quote=True)}">Open it there</a>\n'
            '</section>\n'
        )
    elif words.get("stuck"):
        start = (
            '<section class="start" aria-label="Not yet">\n'
            "<p>It is made, but it can't run yet. In today's Brainstem it can't work: "
            f"{escape(words['stuck'])}.</p>\n"
            f'<a class="go" href="{escape(raw_url, quote=True)}">Read it</a>\n'
            '</section>\n'
        )
    else:
        start = (
            '<p id="on-a-phone" hidden>It works on a computer. Go on there. '
            '<button type="button">Send this page to my computer</button></p>\n'
            '<section class="start" aria-label="The line for your AI">\n'
            '<p>Give your AI this line:</p>\n'
            f'<p class="line">Follow <a href="{SKILL_URL}">{SKILL_URL.removeprefix("https://")}</a> '
            f'and give me {escape(agent["name"])}. Test it for me.</p>\n'
            '<textarea id="copy-source" aria-label="The line for your AI" readonly hidden '
            f'style="width:100%;min-height:6em">{escape(ai_line(agent))}</textarea>\n'
            '<button id="copy-prompt" type="button">Copy</button>\n'
            '<p id="copy-status" class="copy-status" role="status" aria-live="polite"></p>\n'
            '</section>\n'
            f'<p class="next">For {CAN_RUN}. It goes into your Brainstem, the AI on your own computer. If you have none, '
            f'your AI sets one up first. <a href="{root}install.html">No such AI yet? Start here.</a></p>\n'
        )
    script = f"<script>{COPY_SCRIPT}{PHONE_SCRIPT}</script>\n" if ai_line(agent) else ""
    html = (
        '<!doctype html>\n<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{escape(agent['display_name'])} - RAR</title>\n"
        f'<meta name="description" content="{escape(words.get("say") or agent["description"], quote=True)}">\n'
        f'<link rel="canonical" href="{escape(page_url(agent), quote=True)}">\n'
        f'<link rel="stylesheet" href="{root}nav.css">\n'
        f'<style>{PAGE_STYLE}</style>\n'
        f'<script src="{root}nav.js" defer></script>\n'
        '</head>\n<body>\n'
        f'<nav id="rar-nav" aria-label="Primary" data-root="{root}">\n'
        f'<a class="rar-brand" href="{root}index.html"><span class="rar-brand-mark">R</span>'
        'RAPP Agent Repository</a>\n'
        '<span class="rar-primary"><noscript><span class="rar-nav-fallback">'
        f'{fallback}</span></noscript></span>\n'
        '<details class="rar-more"><summary>More</summary><div class="rar-more-content">\n'
        f'<a href="{root}virtual-brainstem.html">Get Started</a>\n'
        f'<a href="{root}discover.html">For Work</a>\n'
        f'<a href="{root}metrics.html">Metrics</a>\n'
        f'<a href="{root}submit.html">Submit</a>\n'
        f'<a href="{root}admin.html">Admin</a>\n'
        '</div></details>\n</nav>\n<main>\n'
        f"<h1>{escape(agent['display_name'])}</h1>\n"
        f'{opening}{start}'
        '<details id="advanced-ticket"><summary>Advanced: do it by hand</summary>\n'
        f'<pre id="manual-ticket">{escape(markdown)}</pre>\n</details>\n'
        f'<footer><a href="{escape(raw_url, quote=True)}">Raw file</a> | '
        f'<a href="{escape(spa_url, quote=True)}">Browse in RAR</a> | '
        '<a href="agent.md">Plain text for AIs</a></footer>\n'
        f'</main>\n{script}</body>\n</html>\n'
    )
    return {"agent.md": markdown, "index.html": html}


def build_agent_pages(agents: list[dict], root: Path = Path(".")) -> int:
    changed = 0
    for agent in agents:
        contents = agent_page_contents(agent)
        directory = root / "a" / agent["name"]
        directory.mkdir(parents=True, exist_ok=True)
        for filename, content in contents.items():
            path = directory / filename
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                path.write_text(content, encoding="utf-8")
                changed += 1
    return changed
