// The table of one match of standard play, version 2: a seed and the rounds so far, played again on every call.
// node table.js DIR            the table now          node table.js DIR day [id]     you play this round, on that one thing
// node table.js DIR end [ids]  Ghost attacks, then plays these      node table.js DIR shots      every step
// node table.js versus A B      two dealt decks against each other
// node table.js tune CARDS [aim]  the same table in this version's numbers, with things that weigh what makes it a fair game
const fs = require("fs"), E = require("./engine.js"), dir = process.argv[2], read = f => JSON.parse(fs.readFileSync(f));
if (dir === "tune") {   // the more the things weigh, the harder it is: halving finds a match won about 58 times in 100. Of five ways for Ghost to bite, the one with matches of about 12 rounds that seldom end on empty decks is kept
  // "aim": tuned for somebody who names one card and stays on it until it is answered, as `ghostdeck.py day` asks
  const go1 = process.argv[4] !== "aim" ? E.auto : g => { let on = null; while (!g.over && g.round < 60) { const o = g.things.filter((t, i) => !t.done && (i < g.things.length - 1 || g.things.every(x => x.done || x === t))); if (!o.some(t => t.id === on)) on = o[0].id; E.day(g, on); E.night(g); } return g; };
  const T = read(process.argv[3]), play = (x, h, n, style) => { const D = { ...E.deck(T, x, h), style }, r = []; let w = 0, out = 0; for (let i = 1; i <= n; i++) { const g = go1(E.start(D, i * 7919)); w += g.over.won ? 1 : 0; r.push(g.round); if (/card left/.test(g.over.why)) out++; } return { x, h, wins: w / n, out: out / n, rounds: r.reduce((a, b) => a + b, 0) / n }; };
  const near = [.8, .95, 1.12, 1.3, 1.5].map(h => { let lo = .3, hi = 4; for (let i = 0; i < 7; i++) { const m = (lo + hi) / 2; if (play(m, h, 300).wins > .58) lo = m; else hi = m; } return play(Math.round(50 * (lo + hi)) / 100, h, 1500); });
  near.forEach(q => { const w = Object.keys(E.STYLES).map(k => play(q.x, q.h, 300, k).wins); q.shut = w.reduce((a, v) => a + Math.max(0, .35 - v) + Math.max(0, v - .75), 0); });   // all five styles should have a chance
  const off = q => 20 * q.shut + Math.abs(q.rounds - 12) + 60 * Math.abs(q.wins - .58) + 40 * Math.max(0, q.out - .08), b = near.sort((a, b) => off(a) - off(b))[0]; console.log(JSON.stringify({ ...E.deck(T, b.x, b.h), style: T.style || "everyday", scale: b.x, hard: b.h, wins: b.wins })); process.exit();
}
if (dir === "versus") {   // deck against deck, two legs on the same shuffles: my forty against your Ghost, then yours against mine
  const [A, B] = [read(process.argv[3]), read(process.argv[4])], N = +(process.argv[5] || 500), leg = (me, foe) => { const c = { ...foe.cards }, m = {}; Object.keys(me.me).forEach(i => { c["my:" + i] = { ...me.cards[i], id: "my:" + i }; m["my:" + i] = me.me[i]; }); return { ...foe, cards: c, me: m, style: me.style }; };
  const a = leg(A, B), b = leg(B, A), r = { a: 0, b: 0, even: 0 }; for (let i = 1; i <= N; i++) { const p = [a, b].map(d => { const g = E.auto(E.start(d, (i + 7e6) * 7919)); return (g.over.won ? 10 : 0) + g.me.score - g.gh.score; }); r[p[0] > p[1] ? "a" : p[1] > p[0] ? "b" : "even"]++; } console.log(JSON.stringify({ ...r, matches: N })); process.exit();
}
const D = read(dir + "/cards.json"), f = dir + "/state.json", S = read(f), g = E.start(D, S.seed), shots = [];
const shot = from => ({ d: g.round, f: g.me.focus, t: E.R.goal - g.gh.score, me: g.me.score, over: g.over, field: g.gh.bench.map(x => [x.id, Math.max(0, x.left)]), asks: g.things.map(x => [x.id, Math.max(0, x.left), x.done ? 1 : 0, E.open(g, x) ? 1 : 0, (E.wall(g, x) || {}).id || null]), bench: g.me.bench.map(h => [h.id, h.ready || h.fresh ? 1 : 0]), foe: g.gh.hand.map(h => h.id), room: E.R.field - g.gh.bench.length, ghostFocus: Math.max(1, Math.min(E.R.focusMax, g.round + E.R.ahead) - g.gh.less), events: g.log.slice(from) });
let at = 0; const keep = () => { shots.push(shot(at)); at = g.log.length; };
g.see = e => { shots.push({ ...shot(g.log.length - 1) }); at = g.log.length; };   // one picture for every single thing that happens
const go = process.argv[3], half = m => m === "day" ? E.day(g) : m.day ? E.day(g, m.day) : E.night(g, m.end || undefined); keep(); S.moves.forEach(half); const k = shots.length;
if (go === "day" && !g.over) { const m = process.argv[4] ? { day: process.argv[4] } : "day"; half(m); S.moves.push(m); } else if (go === "end") { const m = { end: process.argv[4] ? JSON.parse(process.argv[4]) : null }; half(m); S.moves.push(m); }
if (go === "day" || go === "end") fs.writeFileSync(f, JSON.stringify(S));
console.log(JSON.stringify(go === "shots" ? shots : { new: shots.slice(k), now: shot(g.log.length) }));
