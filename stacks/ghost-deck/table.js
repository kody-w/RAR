// The table of one match: a seed and the days so far, played again on every call, so nothing can be changed afterwards.
// node table.js DIR            the table now          node table.js DIR day          you play today
// node table.js DIR end [ids]  Ghost plays these      node table.js DIR end          Ghost plays by his own stats
// node table.js DIR shots      every step             node table.js tune CARDS       how much Trust makes it a fair game
const fs = require("fs"), E = require("./engine.js"), stats = { debugging: 25, patience: 22, chaos: 73, wisdom: 8, snark: 18 };
const tune = process.argv[2] === "tune", dir = process.argv[2], D = JSON.parse(fs.readFileSync(tune ? process.argv[3] : dir + "/cards.json")), C = D.cards;
Object.assign(E.FX, D.fx); E.R.days = D.days;
const start = seed => E.start(C, D.index, D.you, D.foe, seed, { name: "Ghost", stats }, { asks: D.asks });
if (tune) {
  // The most often won at 60%. More Trust never makes it harder, so halving finds it.
  const rate = t => { E.R.trust = t; let w = 0; for (let i = 1; i <= 600; i++) w += E.auto(start(i * 7919)).over.won ? 1 : 0; return w / 600; };
  let lo = 3, hi = 90; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (rate(m) < .6) lo = m; else hi = m; }
  const a = rate(lo), b = rate(hi), best = Math.abs(a - .59) < Math.abs(b - .59) ? { trust: lo, wins: a } : { trust: hi, wins: b }; console.log(JSON.stringify(best)); process.exit();
}
E.R.trust = D.trust; const f = dir + "/state.json", S = JSON.parse(fs.readFileSync(f)), g = start(S.seed), shots = [];
const shot = from => ({ d: g.turn, f: g.focus, t: Math.max(0, g.trust), over: g.over, field: g.field.map(x => [x.id, Math.max(0, x.left)]), asks: g.asks.map(x => [x.id, Math.max(0, x.left), x.done ? 1 : 0, E.open(g, x) ? 1 : 0]), bench: g.bench.map(h => [h.id, h.ready ? 1 : 0]), foe: g.foeHand.slice(), room: E.R.field - g.field.length, ghostFocus: Math.min(E.R.focusMax, g.turn), events: g.log.slice(from) });
const day = () => { for (let i = 0; i < 60 && !g.over; i++) { const n = g.log.length, m = E.advise(g); if (!m || E.act(g, m)) break; shots.push(shot(n)); } }, end = p => { const n = g.log.length; E.end(g, p || undefined); shots.push(shot(n)); };
shots.push(shot(0)); for (const m of S.moves) m === "day" ? day() : end(m.end);
const k = shots.length, go = process.argv[3];
if (go === "day") { day(); S.moves.push("day"); } else if (go === "end") { const p = process.argv[4] ? JSON.parse(process.argv[4]) : null; end(p); S.moves.push({ end: p }); }
if (go === "day" || go === "end") fs.writeFileSync(f, JSON.stringify(S));
console.log(JSON.stringify(go === "shots" ? shots : { new: shots.slice(k), now: shot(g.log.length) }));
