"""The front page tells an AI where to look, below everything a person reads."""

import re
from pathlib import Path

from tests.test_install_prompt import InstallParser


ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


def parse(html):
    parser = InstallParser()
    parser.feed(html)
    return parser


def test_ai_discovery_is_static_but_below_browsing():
    static = HTML.split("<body>", 1)[1].split("<script", 1)[0]
    parser = parse(static)
    assert static.index('id="search"') < static.index('id="grid"') < static.index('id="for-ais-title"')
    assert 'href="a/@kody-w/source_capture_agent/agent.md"' in static
    assert 'href="llms.txt"' in static
    assert 'href="LAYERS.md"' in static
    assert "No JavaScript is needed." in parser.elements["for-ais-title"]["parents"][-1][2]["text"]
    container_content = static.split('<div class="container">', 1)[1]
    # Pages are human first: only the one plain question may sit above search; no AI text there.
    head = re.sub(r"<noscript>.*?</noscript>", "", container_content.split('<div class="search-box">', 1)[0], flags=re.S)
    assert head.lstrip().startswith('<section class="ask"') and head.count("<h1") == 1
    assert "llms.txt" not in head and ".md" not in head and "http" not in head
