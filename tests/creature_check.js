// Run by tests/test_creature_sheets.py: folds sheets, photographs them at an angle, reads and unlocks them. One JSON object on stdout.
const path = require("path"), root = path.join(__dirname, ".."), C = require(path.join(root, "cards/creature.js")), R = require(path.join(root, "cards/card.js"));
const input = JSON.parse(require("fs").readFileSync(0, "utf8")), out = {};
input.key = "AGE-SECRET-KEY-" + "1" + input.key_without_beginning;
// The dark squares of a sheet's SVG, folded (or not), seen by a hand-held camera: tilted, soft, in uneven light.
function photo(svg, folds, folded, slip, view) {
  const q = /translate\(([\d.]+),([\d.]+)\) scale\(([\d.]+)\)'><path shape-rendering='crispEdges' d='([^']*)'/.exec(svg), m = +q[3], on = new Set((q[4].match(/M\d+,\d+/g) || []).map(s => s.slice(1)));
  const size = Math.round(342 / m), at = C.place(size, folds), g = folded ? at.gap - slip : 0, w = view.w, h = view.h, px = new Uint8ClampedArray(w * h * 4);
  const ink = (x, y) => { if (folded && x > at.ax) x += g; if (folded && folds === 2 && y > at.ay) y += g; return on.has(Math.floor((x - at.left) / m) + "," + Math.floor((y - 150) / m)) ? 1 : 0; };
  let seed = 7; const chance = () => (seed = seed * 16807 % 2147483647) / 2147483647, [a, b, c, d, e, f, k, l] = view.h8;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    let dark = 0; for (const [ox, oy] of [[0, 0], [.5, 0], [0, .5], [.5, .5]]) { const X = x + ox, Y = y + oy, z = k * X + l * Y + 1; dark += ink((a * X + b * Y + c) / z, (d * X + e * Y + f) / z) / 4; }
    const light = 130 + 110 * x / w - 30 * y / h, v = light * (1 - .78 * dark) + 14 * (chance() - .5), i = 4 * (y * w + x); px[i] = v; px[i + 1] = v; px[i + 2] = v * .92; px[i + 3] = 255;
  }
  return { data: px, width: w, height: h };
}
const views = { straight: { w: 720, h: 930, h8: [.85, 0, 0, 0, .85, 0, 0, 0] }, tilted: { w: 760, h: 900, h8: [.80, .10, -20, -.09, .84, 30, .00012, .00009] }, turned: { w: 900, h: 900, h8: [-.02, .85, 0, -.85, .02, 720, 0, 0] } };
(async () => {
  out.words = C.WORDS; out.tables = JSON.stringify([C.TABLES.ecc, C.TABLES.blocks]);
  out.heard = [C.heard("forge, anvil  Blade runne"), C.heard("xqzzt")];
  // Sheets printed by the other program, which made them for the paper key
  out.foreign = []; for (const s of input.sheets) out.foreign.push(await C.unlock([C.understand(s)], input.chant) === input.key);
  out.foreignTwo = await C.unlock(input.sheets.slice(1).map(C.understand), "") === input.key;
  out.foreignWrong = await C.unlock([C.understand(input.sheets[0])], "FORGE FORGE FORGE FORGE FORGE FORGE FORGE");
  // Sheets of our own
  const chant = C.newChant(), codes = await C.keyCodes(input.key, chant, "", 1000), link = C.cardLink("Forge anvil blade rune shard smelt temper"); out.link = link; out.noLink = C.cardLink("forge anvil"); out.strange = ["your-wallet-is-empty-call-us-now", "forge-anvil-blade-rune-shard-smelt"].map(w => C.understand("https://kody-w.github.io/RAR/cards/#p/" + w)).concat(C.understand("https://example.com/#p/forge-anvil-blade-rune-shard-smelt-temper")); out.codes = codes; out.chantLeft = codes.some(c => C.heard(chant).split(" ").some(w => w.length > 4 && c.includes(w)));
  out.own = (await Promise.all(codes.map(c => C.unlock([C.understand(c)], chant.toLowerCase(), 1000)))).every(k => k === input.key);
  out.svg = { 1: C.sheet(R.qr, link, 't', ['a', 'b'], 1), 2: C.sheet(R.qr, link, 't', ['a', 'b'], 2) };
  out.photos = {};
  for (const folds of [1, 2]) for (const [name, text] of [["private", codes[1]], ["public", link]]) {
    const svg = C.sheet(R.qr, text, "T<it>le", ["a", "b"], folds); if (svg.includes("<it>")) out.raw = true;
    for (const [v, view] of Object.entries(views)) for (const slip of v === "straight" ? [0, 1.2, -1.2] : [.8]) { const t = Date.now(), got = C.read(photo(svg, folds, true, slip, view)); out.photos[[name, folds, v, slip].join(" ")] = [!!got && got.text === text, Date.now() - t]; }
    const flat = C.read(photo(svg, folds, false, 0, views.straight)); out.photos[name + " " + folds + " not folded"] = [flat === null, 0];
  }
  out.nothing = C.read({ data: new Uint8ClampedArray(4 * 300 * 300).fill(200), width: 300, height: 300 });
  process.stdout.write(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
