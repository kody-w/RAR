"""Retirement steers discovery without unpublishing a pack or changing its pins."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import build_registry

ROOT = Path(__file__).resolve().parent.parent
RETIRED = {
    "since": "2026-11-04",
    "reason": "Template generator; use the existing agent.",
    "replacement": "@kody-w/vibe_coding_loop",
}


def _pack(root, name, **fields):
    directory = root / name
    directory.mkdir()
    pack = {"name": name, "files": {}, **fields}
    path = directory / "pack.json"
    path.write_text(json.dumps(pack))
    return path


def test_retirement_passes_through_without_changing_pins_or_bytes(tmp_path):
    path = _pack(tmp_path, "old")
    [before] = build_registry.build_stack_packs(set(), tmp_path)
    pack = json.loads(path.read_text())
    pack.update(status="retired", retired=RETIRED)
    path.write_text(json.dumps(pack))
    raw = path.read_bytes()
    [after] = build_registry.build_stack_packs(set(), tmp_path)
    assert before["status"] == "current"
    assert after["status"] == "retired"
    assert after["retired"] == RETIRED
    assert {k: v for k, v in after.items() if k not in ("status", "retired")} == {
        k: v for k, v in before.items() if k != "status"
    }
    assert path.read_bytes() == raw


@pytest.mark.parametrize("retirement", [
    None,
    {**RETIRED, "since": "2026-02-30"},
    {**RETIRED, "since": "November 4"},
    {**RETIRED, "reason": " "},
    {**RETIRED, "replacement": 42},
    {k: v for k, v in RETIRED.items() if k != "replacement"},
])
def test_invalid_retirement_fails_the_builder(tmp_path, retirement):
    _pack(tmp_path, "old", status="retired", retired=retirement)
    with pytest.raises(ValueError, match="old:"):
        build_registry.build_stack_packs(set(), tmp_path)


def test_null_replacement_is_valid(tmp_path):
    _pack(tmp_path, "old", status="retired", retired={**RETIRED, "replacement": None})
    [pack] = build_registry.build_stack_packs(set(), tmp_path)
    assert pack["retired"]["replacement"] is None


@pytest.mark.parametrize("fields", [
    {"status": "deleted"},
    {"retired": RETIRED},
])
def test_inconsistent_status_is_rejected(tmp_path, fields):
    _pack(tmp_path, "old", **fields)
    with pytest.raises(ValueError, match="old:"):
        build_registry.build_stack_packs(set(), tmp_path)


@pytest.mark.parametrize("name,extra", [
    ("starter-test", {}),
    ("custom-starter", {"shelf": "starter"}),
    ("card-table", {}),   # until 26 December 2026 only starters were asked, and 48 of the 67 stacks were checked by nobody
])
@pytest.mark.parametrize("transitive", [False, True])
def test_no_stack_brings_in_a_retired_one(tmp_path, name, extra, transitive):
    _pack(tmp_path, "old", status="retired", retired=RETIRED)
    includes = ["old"]
    if transitive:
        _pack(tmp_path, "bridge", install={"includes": includes})
        includes = ["bridge"]
    _pack(tmp_path, name, install={"includes": includes}, **extra)
    by = "bridge" if transitive else name
    with pytest.raises(ValueError, match=f"{by}: install.includes reaches retired pack: {by} -> old"):
        build_registry.build_stack_packs(set(), tmp_path)


def test_current_includes_and_cycles_still_build(tmp_path):
    _pack(tmp_path, "starter-test", install={"includes": ["current"]})
    _pack(tmp_path, "current", install={"includes": ["starter-test"]})
    assert len(build_registry.build_stack_packs(set(), tmp_path)) == 2


def test_retired_starter_cannot_include_itself(tmp_path):
    _pack(tmp_path, "starter-old", status="retired", retired=RETIRED,
          install={"includes": ["starter-old"]})
    with pytest.raises(ValueError, match="install.includes reaches retired pack"):
        build_registry.build_stack_packs(set(), tmp_path)


@pytest.mark.parametrize("name,replacement", [
    ("vibe-coding-loop", "@kody-w/vibe_coding_loop"),
    ("inheritance", None),
    ("wildhaven-hearth", "starter-personal"),
])
def test_published_catalog_retains_all_packs_and_retirement_metadata(name, replacement):
    registry = json.loads((ROOT / "registry.json").read_text())
    catalog = json.loads((ROOT / "api/v1/catalog.json").read_text())
    assert catalog["stack_packs"] == registry["stack_packs"]
    retired = next(p for p in catalog["stack_packs"] if p["name"] == name)
    assert retired["status"] == "retired"
    assert retired["retired"]["replacement"] == replacement
    assert retired["_verified"] is True


def test_personal_starter_no_longer_promises_or_includes_succession():
    pack = json.loads((ROOT / "stacks/starter-personal/pack.json").read_text())
    assert pack["version"] == "1.2.1"
    assert "inheritance" not in pack["install"]["includes"]
    assert "inherits" not in pack["purpose"]
    packs = {
        p.parent.name: json.loads(p.read_text())
        for p in (ROOT / "stacks").glob("*/pack.json")
    }
    build_registry.validate_stack_pack_status(packs)


def _node(script):
    if not shutil.which("node"):
        pytest.skip("node is not installed")
    result = subprocess.run(["node", "-e", script], capture_output=True, text=True, timeout=15)
    assert result.returncode == 0, result.stderr


DOM = """
const assert = require('node:assert/strict');
function element() {
  return {innerHTML: '', textContent: '', children: [], appendChild(x) { this.children.push(x); },
          querySelector() { return element(); }, setAttribute() {}, classList: {toggle() {}}};
}
"""


def test_the_stacks_page_hides_retired_stacks_until_asked():
    page = (ROOT / "distros.html").read_text()
    js = page[page.index("  var showRetired = false;"):page.index('  fetch("registry.json"')]
    _node(DOM + """
const list = element(), document = {getElementById: () => list, createElement: element};
const packs = [{name: 'starter-hobby', shelf: 'starter'}, {name: 'starter-personal', shelf: 'starter'},
               {name: 'current', shelf: 'pack'}, {name: 'old', shelf: 'app', status: 'retired'}];
const cardFor = p => p.name;
const shown = () => list.children.filter(x => x.className === 'grid').map(x => x.children);
const button = () => list.children.at(-1).children[0];
""" + js.replace('list.innerHTML = "";', 'list.children = [];') + """
render();
assert.deepEqual(shown(), [['starter-personal', 'starter-hobby'], ['current']], 'starters first, the one for your own life before all');
assert.equal(button().textContent, 'Show the 1 retired ones');
button().onclick();
assert.deepEqual(shown().at(-1), ['old']);
button().onclick();
assert.equal(shown().length, 2);
""")


def test_a_stack_that_brings_no_agent_never_says_add():
    """Until 26 December 2026 all 67 said "Add to cart", and 11 of them put nothing into a Brainstem."""
    page = (ROOT / "distros.html").read_text()
    js = page[page.index("  function many("):page.index("  // One big icon per stack")] + page[page.index("  function cardFor(p)"):page.index("  var packs = [], chosen = {}")]
    stacks = json.loads((ROOT / "registry.json").read_text())["stack_packs"]
    for stack in stacks:
        own = [f for f in stack["files"] if f.endswith("_agent.py") and "/" not in f]
        assert stack["adds"] >= len(own), stack["name"]
        if stack["status"] == "current":
            assert stack["say"] and len(stack["say"]) <= 110, f"{stack['name']} has to say what it is for"
    _node(DOM + f"const packs = {json.dumps(stacks)}, chosen = {{}}, PAGE = '';" + """
const document = {createElement: element}, esc = x => String(x), logo = () => '';
""" + js + """
for (const p of packs) {
  const tile = cardFor(p).innerHTML, adds = />Add</.test(tile);
  assert.equal(adds, p.adds > 0 && !p.stuck && p.status === 'current', p.name);
  if (p.status !== 'current') assert.match(tile, /Retired 20/, p.name);                       // and what to use instead
  else if (p.stuck) assert.match(tile, /It can&#39;t run yet/, p.name);   // it says so instead of offering itself
  else if (!adds) assert.match(tile, />(Play|Open|Read it)</, p.name);
  if (p.status === 'current') assert.ok(tile.includes(p.say), p.name + ' has to say what it is for');
}
assert.match(cardFor(packs.find(p => p.name === 'ghost-deck')).innerHTML, />Play</);
""")


def test_store_installable_packs_hide_retired_until_toggle():
    page = (ROOT / "store.html").read_text()
    js = page[page.index("let installablePacks = []"):page.index("function buildVerticalPacks(reg)")]
    _node("""
const assert = require('node:assert/strict');
const elements = Object.fromEntries(
  ['installable-packs', 'store-retired-toggle', 'store-retired-count', 'store-show-retired']
  .map(id => [id, {checked: false}]));
const document = {getElementById: id => elements[id]};
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
""" + js + f"""
installablePacks = [
  {{name: 'current', display_name: 'Current'}},
  {{name: 'old', display_name: 'Old pack', status: 'retired', retired: {json.dumps(RETIRED)}}}
];
renderInstallablePacks();
assert.doesNotMatch(elements['installable-packs'].innerHTML, /Old pack/);
assert.equal(elements['store-retired-count'].textContent, 1);
assert.equal(elements['store-retired-toggle'].hidden, false);
elements['store-show-retired'].checked = true;
renderInstallablePacks();
assert.match(elements['installable-packs'].innerHTML, /Old pack \\(retired\\)/);
assert.match(elements['installable-packs'].innerHTML, /@kody-w\\/vibe_coding_loop/);
""")


GRADUATED = {"since": "2026-11-29", "reason": "Used by a real newcomer and on two hosts."}


def test_graduation_is_published_with_its_reason(tmp_path):
    _pack(tmp_path, "new", maturity="staging")
    [staging] = build_registry.build_stack_packs(set(), tmp_path)
    assert staging["maturity"] == "staging" and "graduated" not in staging
    path = tmp_path / "new" / "pack.json"
    pack = json.loads(path.read_text())
    pack.update(maturity="production", graduated=GRADUATED)
    path.write_text(json.dumps(pack))
    [after] = build_registry.build_stack_packs(set(), tmp_path)
    assert after["maturity"] == "production" and after["graduated"] == GRADUATED


@pytest.mark.parametrize("fields", [
    {"maturity": "production"},                                    # left staging without saying why
    {"maturity": "staging", "graduated": GRADUATED},               # says it graduated but is still staging
    {"maturity": "production", "graduated": {"since": "2026-11-29", "reason": " "}},
    {"maturity": "beta"},
])
def test_nothing_leaves_staging_silently(tmp_path, fields):
    _pack(tmp_path, "new", **fields)
    with pytest.raises(ValueError):
        build_registry.build_stack_packs(set(), tmp_path)
