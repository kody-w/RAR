"""The store offers exactly the same other-AI choice as an agent's own page."""
import json
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


class Buttons(HTMLParser):
    def __init__(self):
        super().__init__()
        self.buttons = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "button" and "data-copy" in attrs:
            self.current = {"copy": attrs["data-copy"], "after": attrs["data-after"], "text": ""}

    def handle_data(self, data):
        if self.current is not None:
            self.current["text"] += data

    def handle_endtag(self, tag):
        if tag == "button" and self.current is not None:
            self.buttons.append(self.current)
            self.current = None


@pytest.mark.skipif(not shutil.which("node"), reason="node runs store JavaScript")
def test_store_uses_the_agent_pages_button():
    store = (ROOT / "store.html").read_text(encoding="utf-8")
    match = re.search(r"async function addOtherAiButton\(name, target\) \{.*?\n\}", store, re.S)
    assert match, "the agent window must load its own page's other-AI button"
    assert '<script src="scripts/get.js" defer></script>' in store
    assert 'addOtherAiButton(a.name,' in store

    pages = {}
    for path in (ROOT / "a").glob("@*/*/index.html"):
        parser = Buttons()
        parser.feed(path.read_text(encoding="utf-8"))
        pages["/".join(path.parts[-3:-1])] = parser.buttons
    eligible = next(name for name, buttons in pages.items()
                    if any(b["text"] == "Use it without a Brainstem" for b in buttons))
    ineligible = next(name for name, buttons in pages.items()
                      if buttons and all(b["text"] != "Use it without a Brainstem" for b in buttons))
    program = r"""
const pages = JSON.parse(process.argv[1]);
let listener, copied, fail = false, calls = 0;
const document = {
  addEventListener: (event, fn) => { if (event === 'click') listener = fn; },
  querySelectorAll: () => [],
  createElement: () => ({
    dataset: {},
    set textContent(s) { this._text = s; this.innerHTML = s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); },
    get textContent() { return this._text; },
  }),
};
const navigator = {clipboard: {writeText: async text => { if (fail) throw Error(); copied = text; }}};
const matchMedia = () => ({matches: false});
const fetch = async url => {
  calls++;
  const name = url.slice(2, -1);
  return {ok: name in pages, text: async () => JSON.stringify(pages[name])};
};
class DOMParser {
  parseFromString(text) {
    return {querySelectorAll: selector => {
      if (selector !== 'button.plain[data-copy]') throw Error('unexpected selector');
      return JSON.parse(text).map(b => ({dataset: {copy: b.copy, after: b.after}, textContent: b.text}));
    }};
  }
}
""" + match.group() + "\n" + (ROOT / "scripts/get.js").read_text(encoding="utf-8") + r"""
(async () => {
  const [yes, no] = JSON.parse(process.argv[2]);
  function target() {
    const done = {innerHTML: '', scrollIntoView() {}};
    return {isConnected: true, done, appendChild(button) { this.button = button; button.closest = () => ({querySelector: () => done}); }};
  }
  const t = target();
  await addOtherAiButton(yes, t);
  if (!t.button) throw Error('missing eligible button');
  const original = pages[yes].find(b => b.text === 'Use it without a Brainstem');
  if (t.button.textContent !== original.text || t.button.dataset.copy !== original.copy || t.button.dataset.after !== original.after)
    throw Error('button differs from its page');
  await listener({target: {closest: s => s === '[data-copy]' ? t.button : null}});
  if (copied !== original.copy || !t.done.innerHTML.includes(original.after)) throw Error('copy failed');
  fail = true;
  await listener({target: {closest: s => s === '[data-copy]' ? t.button : null}});
  if (!t.done.innerHTML.includes('Your browser did not let me copy') || !t.done.innerHTML.includes(original.copy))
    throw Error('missing clipboard fallback');
  const other = target();
  await addOtherAiButton(no, other);
  if (other.button) throw Error('ineligible agent has a button');
  const gone = target(); gone.isConnected = false;
  await addOtherAiButton(yes, gone);
  if (gone.button) throw Error('inserted into a replaced window');
  const before = calls;
  await addOtherAiButton('../elsewhere', target());
  if (calls !== before) throw Error('invalid name was fetched');
})().catch(error => { console.error(error); process.exit(1); });
"""
    subprocess.run(["node", "-e", program, json.dumps({n: pages[n] for n in (eligible, ineligible)}),
                    json.dumps([eligible, ineligible])],
                   check=True, capture_output=True, text=True)
