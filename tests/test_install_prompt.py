"""The install page: the primary prompt first, readable without JS, and every line on it leads to the real Brainstem."""

import os
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
ENGINE = "https://kody-w.github.io/rapp-installer/install.sh"
ENGINE_WINDOWS = "https://raw.githubusercontent.com/kody-w/rapp-installer/main/install.ps1"
WITH_PARTS = "https://kody-w.github.io/grail-layers/install.sh"


class InstallParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.elements = {}
        self.body_children = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if self.stack and self.stack[-1][0] == "body":
            self.body_children.append((tag, attrs.get("id"), attrs.get("class")))
        element = {"tag": tag, "attrs": attrs, "parents": self.stack[:], "text": ""}
        if "id" in attrs:
            assert attrs["id"] not in self.elements
            self.elements[attrs["id"]] = element
        if tag not in {"meta", "link", "br", "hr", "input", "img"}:
            self.stack.append((tag, attrs.get("id"), element))

    def handle_data(self, data):
        for _, _, element in self.stack:
            element["text"] += data

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break


def test_install_prompt_is_primary_and_terminal_is_folded():
    html = (Path(__file__).resolve().parents[1] / "install.html").read_text(encoding="utf-8")
    parser = InstallParser()
    parser.feed(html)
    elements = parser.elements
    nav_index = next(i for i, child in enumerate(parser.body_children)
                     if child[1] == "rar-nav")
    assert parser.body_children[nav_index + 1] == ("section", None, "copilot-install")
    assert elements["copilot-install-title"]["text"] == "Install with GitHub Copilot in VS Code"
    prompt = elements["install-prompt"]["text"]
    assert prompt.startswith("Install the RAPP Brainstem on this computer and get it running.")
    assert "https://kody-w.github.io/grail-layers/skills/rar-easy-mode/SKILL.md exactly." in prompt
    assert "show me the GitHub code" in prompt
    assert "test message to the Brainstem and showing me the reply" in prompt
    assert "http://localhost:<port>/" in prompt
    assert "typing and sending a chat message with browser tools" in prompt
    assert "If those tools are unavailable" in prompt
    assert elements["copy-prompt"]["tag"] == "button"
    assert elements["copy-prompt"]["attrs"]["onclick"] == "copyPrompt()"
    assert elements["copy-prompt-status"]["attrs"]["role"] == "status"
    assert 'href="https://code.visualstudio.com/download"' in html
    assert 'href="https://code.visualstudio.com/docs/copilot/setup"' in html
    advanced = elements["advanced-install"]
    assert advanced["tag"] == "details" and "open" not in advanced["attrs"]
    assert "Advanced: install from a terminal" in advanced["text"]
    assert elements["install-cmd"]["text"] == f"curl -fsSL {ENGINE} | bash"
    assert elements["install-cmd-windows"]["text"] == f"irm {ENGINE_WINDOWS} | iex"
    for element_id in ("install-cmd", "install-cmd-windows"):
        assert any(parent[1] == "advanced-install" for parent in elements[element_id]["parents"])
    # Addresses people may have kept still land on something true.
    for part in ("ollama", "brainstem", "hippocampus", "nervous-system"):
        assert part in elements and not any(parent[1] == "advanced-install" for parent in elements[part]["parents"])
    # The way in ends with a first skill, not with an engine that has nothing to do.
    assert 'href="index.html">Find a skill' in html


def test_every_line_to_paste_leads_to_the_real_brainstem():
    """No page, and no installer of RAR's, sends anybody to a copy of the installer that can go stale."""
    pages = [*ROOT.glob("*.html"), *(ROOT / n for n in ("README.md", "llms.txt", "skill.md"))]
    pasted = re.compile(r"(?:curl|irm)[^|\n<`]*?(https?://[^\s|`<\"']+\.(?:sh|ps1))[^|\n<`]*\|\s*(?:ba|z)?(?:sh|iex)\b")
    for page in pages:
        for url in pasted.findall(page.read_text(encoding="utf-8", errors="replace")):
            assert url in {ENGINE, ENGINE_WINDOWS} or url.startswith("https://kody-w.github.io/grail-layers/"), (page.name, url)
    html = (ROOT / "install.html").read_text(encoding="utf-8")
    assert {ENGINE, ENGINE_WINDOWS, WITH_PARTS} <= set(pasted.findall(html))
    for stale in ("ollama launch", "scripts/install", "MSFTAIBAS", "localhost:7071/health", "11434"):
        assert stale not in html, stale


@pytest.fixture
def newcomer(tmp_path):
    """A home folder, and a curl that hands over RAR's own files and notes which installer was asked for."""
    home, tools, asked = tmp_path / "home", tmp_path / "bin", tmp_path / "asked"
    home.mkdir(); tools.mkdir()
    curl = tools / "curl"
    curl.write_text(f"""#!/bin/bash
url="${{@: -1}}"
case "$url" in
  https://raw.githubusercontent.com/kody-w/RAR/main/*) cat "{ROOT}/${{url#https://raw.githubusercontent.com/kody-w/RAR/main/}}" ;;
  *) echo "$url" >> "{asked}"; echo 'echo "installer ran with: $*"' ;;
esac
""", encoding="utf-8")
    curl.chmod(0o755)

    def run(script, *args):
        env = {"HOME": str(home), "PATH": f"{tools}:/usr/bin:/bin"}
        with open(ROOT / "scripts" / script, "rb") as piped:  # the way "curl ... | bash" gives it to bash
            done = subprocess.run(["bash", "-s", "--", *args], stdin=piped, env=env, capture_output=True, text=True, timeout=30)
        assert done.returncode == 0, done.stderr
        return done.stdout, asked.read_text().split() if asked.exists() else []
    run.home = home
    return run


def checkout(home, origin, *files):
    src = home / ".brainstem" / "src"
    (src / ".git").mkdir(parents=True)
    (src / ".git" / "config").write_text(f'[remote "origin"]\n\turl = https://github.com/{origin}.git\n')
    for name in files:
        (src / name).parent.mkdir(parents=True, exist_ok=True)
        (src / name).write_text("mine")
    return src


def test_old_address_hands_over_and_touches_nothing_else(newcomer):
    out, asked = newcomer("install.sh", "--version", "v0.6.16")
    assert asked == [ENGINE] and "installer ran with: --version v0.6.16" in out
    assert list(newcomer.home.iterdir()) == []


def test_what_the_old_script_left_is_set_aside_and_nothing_is_lost(newcomer):
    src = checkout(newcomer.home, "kody-w/CommunityRAPP", "README.md", "agents/mine_agent.py")
    alias = f"alias brainstem='cd {src} && python3 run.py'"
    before = f"export A=1\n\n# RAR Brainstem\n{alias}\nalias gs='git status'\n"
    (newcomer.home / ".zshrc").write_text(before)
    out, asked = newcomer("install.sh")
    kept = list((newcomer.home / ".brainstem").glob("src.before-*"))
    assert asked == [ENGINE] and not src.exists() and len(kept) == 1 and str(kept[0]) in out
    assert (kept[0] / "agents" / "mine_agent.py").read_text() == "mine"
    assert (newcomer.home / ".zshrc").read_text() == before.replace(alias + "\n", "")
    assert (newcomer.home / ".zshrc.before-brainstem").read_text() == before
    newcomer("install.sh")  # a second time there is nothing left to do
    assert (newcomer.home / ".zshrc.before-brainstem").read_text() == before
    assert len(list((newcomer.home / ".brainstem").iterdir())) == 1


@pytest.mark.parametrize("origin, files", [
    ("kody-w/rapp-installer", ["rapp_brainstem/brainstem.py"]),        # the real one
    ("kody-w/CommunityRAPP", ["rapp_brainstem/brainstem.py"]),         # an engine is in it: not ours to move
    ("somebody/their-own-engine", ["brain.py"]),                       # somebody's own
])
def test_a_real_brainstem_or_somebody_elses_is_left_alone(newcomer, origin, files):
    src = checkout(newcomer.home, origin, *files)
    rc = "alias brainstem='open http://localhost:7071'\n"
    (newcomer.home / ".zshrc").write_text(rc)
    newcomer("install.sh")
    assert all((src / name).read_text() == "mine" for name in files)
    assert (newcomer.home / ".zshrc").read_text() == rc and not (newcomer.home / ".zshrc.before-brainstem").exists()


def test_own_model_says_the_truth_before_it_installs(newcomer):
    out, asked = newcomer("install_local.sh")
    assert asked == [WITH_PARTS]
    first, ran, then = out.index("You sign in to GitHub once"), out.index("installer ran with:"), out.index("ollama pull")
    assert first < ran < then
    assert "No cloud" not in out and "No API keys" not in out


@pytest.mark.skipif(not shutil.which("pwsh"), reason="needs PowerShell")
@pytest.mark.parametrize("script, origin, moved, asked", [
    ("install.ps1", "kody-w/CommunityRAPP", True, True),
    ("install.ps1", "kody-w/rapp-installer", False, True),
    ("install_local.ps1", "kody-w/CommunityRAPP", False, False),
])
def test_windows_addresses(tmp_path, script, origin, moved, asked):
    src = checkout(tmp_path, origin, "README.md")
    fake = "function Invoke-RestMethod($u) { \"Write-Host 'ENGINE $u'\" }; "
    done = subprocess.run(["pwsh", "-NoProfile", "-Command", fake + f"Get-Content -Raw '{ROOT / 'scripts' / script}' | Invoke-Expression"],
                          env={**os.environ, "USERPROFILE": str(tmp_path)}, capture_output=True, text=True, timeout=60)
    assert done.returncode == 0, done.stderr
    assert (f"ENGINE {ENGINE_WINDOWS}" in done.stdout) == asked
    kept = list((tmp_path / ".brainstem").glob("src.before-*"))
    assert src.exists() != moved and len(kept) == int(moved)
    assert ((kept[0] if moved else src) / "README.md").read_text() == "mine"


def test_second_door_sits_after_the_primary_install_and_before_the_terminal():
    """Already have an AI: one sentence, readable without JS, quieter than the primary install."""
    root = Path(__file__).resolve().parents[1]
    html = (root / "install.html").read_text(encoding="utf-8")
    parser = InstallParser()
    parser.feed(html)
    kids = [c for c in parser.body_children if c[0] in ("section", "details")]
    assert kids[:3] == [("section", None, "copilot-install"), ("section", "second-door", "second-door"),
                        ("details", "advanced-install", "fold")]
    e = parser.elements
    assert e["second-door-title"]["tag"] == "h2"
    assert e["door-prompt"]["text"] == ("Go and read https://kody-w.github.io/RAR/stacks/brainstem-skill/SKILL.md "
                                        "and do what it says.")
    assert (root / "stacks" / "brainstem-skill" / "SKILL.md").is_file()
    assert e["copy-door"]["tag"] == "button" and e["copy-door-status"]["attrs"]["role"] == "status"
    text = e["second-door"]["text"]
    assert "one yes" in text and "delete the agents folder" in text and "still being proven" in text
