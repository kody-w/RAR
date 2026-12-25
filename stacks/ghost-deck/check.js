// Is this deck standard play, version 1? node check.js cards.json [matches, 1500]     The rules are in PLAY.md.
const fs = require("fs"), E = require("./engine.js"), D = JSON.parse(fs.readFileSync(process.argv[2])), N = +(process.argv[3] || 1500), C = D.cards, mine = D.you.cards; Object.assign(E.FX, D.fx); E.R.days = D.days;
const ids = Object.keys(mine), stage = c => c.cost < 4 ? "early" : c.cost < 7 ? "mid" : "late", stats = { debugging: 25, patience: 22, chaos: 73, wisdom: 8, snark: 18 }, pc = x => Math.round(100 * x) + "%"; let bad = 0;
const rule = (ok, name, got, must) => { if (!ok) bad++; console.log(`${ok ? "ok  " : "FAIL"} ${name}: ${got}${ok ? "" : `   (must be ${must})`}`); };
const go = (cards, off, n, see) => { let w = 0; for (let i = 1; i <= n; i++) { const g = E.start(C, D.index, { build: "build", cards }, D.foe, (i + off) * 7919, { name: "Ghost", stats }, { asks: D.asks }); if (see) see(g); else E.auto(g); w += g.over.won ? 1 : 0; } return w / n; };
const sum = f => ids.reduce((a, i) => a + (f(C[i]) ? mine[i] : 0), 0);
rule(sum(() => 1) === 40, "Cards", sum(() => 1), "40"); rule(Math.max(...Object.values(mine)) <= 3, "Most copies of one card", Math.max(...Object.values(mine)), "3 or fewer");
rule(sum(c => c.base) >= 10, "Basics", sum(c => c.base), "10 or more"); rule(sum(c => c.cost === 1) >= 9, "Cards that cost 1", sum(c => c.cost === 1), "9 or more");
const told = Object.keys(D.foe.cards).filter(i => C[i].kind === "pitfall"), un = told.filter(i => !String(C[i].seen || "").trim()); rule(told.length && !un.length, "Mistakes that say when they happened", `${told.length - un.length} of ${told.length}`, "all");
const giv = s => ids.some(i => stage(C[i]) === s && C[i].trust); rule(["early", "mid", "late"].every(giv), "Stages that give Trust back", ["early", "mid", "late"].filter(giv).join(", ") || "none", "all three");
// The Trust is the deck's own; without one it is set on one set of shuffles, and everything below is played on others.
let trust = D.trust; if (!trust) { let b = 9; for (let t = 8; t <= 60; t++) { E.R.trust = t; const r = Math.abs(go(mine, 0, 300) - .6); if (r < b) { b = r; trust = t; } } } E.R.trust = trust;
const off = 3000000, mids = [], won = []; let first = 0, half = Math.ceil(D.days / 2);
const rate = go(mine, off, N, g => { first += g.hand.some(h => C[h.id].cost <= g.focus) ? 1 : 0; let mid = null; for (let k = 0; k < 400 && !g.over; k++) { for (let i = 0; i < 60 && !g.over; i++) { const m = E.advise(g); if (!m || E.act(g, m)) break; }
  if (g.turn === half && !g.over) mid = g.asks.reduce((a, x) => a + (x.done ? 0 : Math.max(0, x.left)), 0) / g.asks.reduce((a, x) => a + x.full, 0) - g.trust / trust; if (!g.over) E.end(g); } if (g.over.won) won.push(g.turn); if (mid != null) mids.push([mid, g.over.won]); });
console.log(`     Trust ${trust}, ${D.days} days, ${N} matches`); rule(rate >= .5 && rate <= .65, "I win", pc(rate), "50 to 65%"); rule(first / N >= .8, "Something to play on day one", pc(first / N), "80% or more");
won.sort((a, b) => a - b); const m = won[won.length >> 1] || 0; rule(m >= .6 * D.days, "The middle win comes on day", m, `${Math.ceil(.6 * D.days)} or later`);
mids.sort((a, b) => a[0] - b[0]); const last = mids.slice(-(mids.length >> 2) || undefined), back = last.filter(x => x[1]).length / Math.max(1, last.length); rule(back >= .2 && back <= .6, "Furthest behind, and still wins", pc(back), "20 to 60%");
const only = keep => { const o = {}, k = ids.filter(i => keep.includes(stage(C[i]))); let n = 0; if (!k.length) return null; while (n < 40) for (const i of k) for (let j = 0; j < mine[i] && n < 40; j++) { o[i] = (o[i] || 0) + 1; n++; } return o; };
for (const s of ["early", "mid", "late"]) { const a = only([s]), r = a ? go(a, off, 600) : null; rule(r != null && r < .25, `Only ${s} cards`, r == null ? "there are none" : pc(r), "under 25%"); }
const same = go(mine, off, 1200); for (const s of ["early", "mid", "late"]) { const a = only(["early", "mid", "late"].filter(x => x !== s)), r = a ? go(a, off, 1200) : 0; rule(r <= same - .05, `Without ${s} cards`, `${pc(r)} against ${pc(same)}`, "5 points less"); }
const d = ids.map(i => { const o = { ...mine }; delete o[i]; C.blank = { ...C[i], id: "blank", power: 0, trust: 0, draw: 0 }; o.blank = mine[i]; return [C[i].name, go(o, off, 1200) - same]; }).sort((a, b) => a[1] - b[1]);
rule(d[0][1] >= -.15, "The card that matters most", `${d[0][0]}, ${Math.round(-100 * d[0][1])} points`, "15 or fewer"); const l = d[d.length - 1]; rule(l[1] <= .04, "The card that helps least", `${l[0]}, ${Math.round(-100 * l[1])} points`, "no worse than -4");
console.log(bad ? `\nNot standard yet: ${bad} rule${bad > 1 ? "s" : ""} broken.` : "\nStandard play, version 1."); process.exit(bad ? 1 : 0);
