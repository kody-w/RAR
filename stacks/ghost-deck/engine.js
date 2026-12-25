// Standard play, version 2: a match worth watching. No drawing, no files, no network.
// Both sides bring 40. First to 6 wins: I answer six things, or Ghost takes my six Trust cards. Out of cards to draw: you lose.
var Match = (function () {
  var R = { deck: 40, hand: 5, goal: 6, focusMax: 10, bench: 5, field: 5, handMax: 9, copies: 3, ahead: 1, two: 4 };
  function rng(s) { s |= 0; return function () { s = (s + 0x6D2B79F5) | 0; var t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function shuffle(a, r) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
  function list(d) { var o = []; Object.keys(d).forEach(function (k) { for (var i = 0; i < d[k]; i++) o.push(k); }); return o; }
  // D: {cards, me:{id:n}, ghost:{id:n}, things:[five ids, then the last one]}
  function start(D, seed) {
    var r = rng(seed), g = { C: D.cards, way: D.style || "everyday", r: r, round: 0, over: null, uid: 0, log: [],
      me: { name: "me", deck: shuffle(list(style(D, D.style)), r), hand: [], bench: [], focus: 0, less: 0, score: 0 },
      gh: { name: "ghost", deck: shuffle(list(D.ghost), r), hand: [], bench: [], focus: 0, less: 0, score: 0 } };
    g.things = D.things.map(function (id) { var w = D.cards[id].weight; return { uid: ++g.uid, id: id, left: w, full: w, done: false }; });
    g.trust = g.me.deck.splice(0, R.goal);                       // six of my own cards, face down
    for (var i = 0; i < R.hand; i++) { take(g, g.me); take(g, g.gh); } take(g, g.gh);   // Ghost goes second and has one card more
    return g;
  }
  function say(g, e) { e.round = g.round; g.log.push(e); if (g.see) g.see(e, g); return e; }
  function finish(g, won, why) { if (!g.over) { g.over = { won: won, why: why }; say(g, { t: "over", won: won, why: why }); } }
  function take(g, s) { if (!s.deck.length) return false; var id = s.deck.pop(); if (s.hand.length < R.handMax) s.hand.push({ uid: ++g.uid, id: id }); return true; }
  function wake(g, s) {
    s.focus = Math.max(1, Math.min(R.focusMax, g.round + R.ahead) - s.less); s.less = 0;
    if (!take(g, s)) return finish(g, s !== g.me, (s === g.me ? "I have" : "Ghost has") + " no card left to draw.");
    s.bench.forEach(function (h) { h.ready = !h.nap; h.nap = false; h.fresh = false; h.worked = false; });
    if (s === g.me) { g.less1 = g.way === "play" ? 1 : 0; if (g.way === "learn" && s.hand.length <= 3 && s.deck.length > 8) take(g, s); }
  }
  function put(g, s, h) { var c = g.C[h.id], b = { uid: h.uid, id: h.id, left: c.stay, full: c.stay, ready: false, fresh: true, nap: false }; s.bench.push(b); return b; }
  function has(g, uid) { return g.me.hand.concat(g.me.bench, g.gh.bench, g.gh.hand, g.things).find(function (x) { return x.uid === uid; }); }

  // What stands in the way of a thing: a part of the project that is still unclear.
  function wall(g, t) { return g.C[t.id].part && g.gh.bench.find(function (b) { return g.C[b.id].kind === "part" && g.C[b.id].part === g.C[t.id].part; }); }
  function open(g, t) { return !t.done && !wall(g, t) && (t !== g.things[g.things.length - 1] || g.things.every(function (x) { return x.done || x === t; })); }
  // g.aim: the one thing I say I am working on. Then no other thing can be answered this round; what stands in the way still can be hit.
  function targets(g) { return g.gh.bench.concat(g.things.filter(function (t) { return open(g, t) && (!g.aim || t.id === g.aim); })); }

  function strike(g, by, t, n, from) {   // I hit one of Ghost's cards, or one of the things
    var thing = g.things.indexOf(t) >= 0; t.left -= n; var e = say(g, { t: "hit", card: by, on: t.id, hit: n, left: Math.max(0, t.left), thing: thing, from: from, to: t.uid }); if (t.left > 0) return;
    e.down = true;
    if (!thing) { g.gh.bench = g.gh.bench.filter(function (x) { return x !== t; }); if (g.C[t.id].kind === "part") say(g, { t: "read", card: t.id }); return; }
    t.done = true; g.me.score++; say(g, { t: "answered", card: t.id, by: by, me: g.me.score, ghost: g.gh.score }); take(g, g.gh); if (g.way === "done" && g.me.deck.length > 8) take(g, g.me);   // who falls behind gets a card
    if (g.me.score >= R.goal) finish(g, true, "Every one has an answer.");
  }
  function lose(g, by, n) {        // Ghost takes Trust, and each lost Trust card comes to my hand
    for (var i = 0; i < n && !g.over; i++) { var id = g.trust.pop(); g.gh.score++; if (g.me.hand.length < R.handMax) g.me.hand.push({ uid: ++g.uid, id: id }); say(g, { t: "trust", card: by, gives: id, me: g.me.score, ghost: g.gh.score }); if (g.gh.score >= R.goal) finish(g, false, "The Trust is gone."); }
  }
  // My turn
  function price(g, c) { return Math.max(1, c.cost - (g.less1 || 0)); }
  function play(g, uid, on) {
    var h = g.me.hand.find(function (x) { return x.uid === uid; }), c = h && g.C[h.id], t = on && targets(g).find(function (x) { return x.uid === on; });
    if (!h || g.over) return "no"; if (price(g, c) > g.me.focus) return "Focus"; if (c.kind === "helper" && g.me.bench.length >= R.bench) return "full"; if (c.kind === "move" && !t) return "target";
    g.me.focus -= price(g, c); g.less1 = 0; g.me.hand = g.me.hand.filter(function (x) { return x !== h; }); if (c.kind === "helper") put(g, g.me, h); say(g, { t: "play", card: h.id, on: t ? t.id : null });
    if (c.kind === "move") strike(g, h.id, t, c.power, h.uid);
    for (var i = 0; i < (c.draw || 0) && g.me.deck.length > 8; i++) take(g, g.me);   // an extra card is never one of the last eight, so drawing can't lose the match
    if (!g.over && c.back && g.trust.length && g.gh.score > 0 && g.me.deck.length) { g.trust.unshift(g.me.deck.pop()); g.gh.score--; say(g, { t: "back", card: h.id, me: g.me.score, ghost: g.gh.score }); }
    return null;
  }
  function work(g, uid, on) {     // a helper that works is tired, and cannot stand guard until my next turn
    var h = g.me.bench.find(function (x) { return x.uid === uid; }), t = targets(g).find(function (x) { return x.uid === on; }); if (!h || !h.ready || !t || g.over) return "no";
    h.ready = false; h.worked = true; var c = g.C[t.id], hits = g.things.indexOf(t) < 0 ? c.bite || 0 : 0; strike(g, h.id, t, g.C[h.id].power, h.uid);
    if (hits) hurt(g, h, t.id, hits); return null;                 // a mistake bites back
  }
  function hurt(g, h, by, n) { h.left -= n; if (h.left <= 0) { g.me.bench = g.me.bench.filter(function (x) { return x !== h; }); say(g, { t: "gone", card: h.id, by: by, from: h.uid }); } }
  // Ghost's turn: what was there already attacks, then new ones land
  function stands(g, h) { return h.ready || (g.way === "there" && h.worked && !h.nap && g.gh.score >= 4); }   // can stand guard: not tired, and not just played
  function guard(g, a, uid) {
    var c = g.C[a.id], h = uid && g.me.bench.find(function (x) { return x.uid === uid && stands(g, x); }); a.ready = false;
    if (!h) return lose(g, a.id, c.bite >= R.two ? 2 : 1);
    if (h.worked) h.nap = true; h.ready = false; h.worked = false; say(g, { t: "guard", card: h.id, on: a.id, from: h.uid, to: a.uid }); var n = g.C[h.id].power; a.left -= n; if (a.left <= 0) { g.gh.bench = g.gh.bench.filter(function (x) { return x !== a; }); say(g, { t: "fell", card: a.id, by: h.id, from: a.uid }); } hurt(g, h, a.id, c.bite);
  }
  function land(g, uid) {
    var h = g.gh.hand.find(function (x) { return x.uid === uid; }), c = g.C[h.id]; g.gh.focus -= c.cost; g.gh.hand = g.gh.hand.filter(function (x) { return x !== h; }); put(g, g.gh, h); say(g, { t: "foe", card: h.id });
    var best = g.me.bench.slice().sort(function (a, b) { return g.C[b.id].power - g.C[a.id].power; })[0], todo = g.things.filter(function (t) { return !t.done; }), f = c.effect, on = null;
    if (f === "nap" && best) { best.ready = false; best.nap = true; on = best.id; }
    if (f === "napall") g.me.bench.forEach(function (x) { x.nap = true; x.ready = false; });
    if (f === "ask" || f === "ask3") { var t = todo[Math.floor(g.r() * todo.length)]; t.left += f === "ask" ? 1 : 2; t.full = Math.max(t.full, t.left); on = t.id; }
    if (f === "drop" && g.me.hand.length) { var i = Math.floor(g.r() * g.me.hand.length); on = g.me.hand.splice(i, 1)[0].id; }
    if (f === "grow") g.gh.bench.forEach(function (x) { x.left += 2; x.full = Math.max(x.full, x.left); });
    if (f === "tired") g.me.bench.slice().forEach(function (x) { hurt(g, x, h.id, 1); });
    if (f === "focus") g.me.less = 2;
    if (f === "send" && best) { g.me.bench = g.me.bench.filter(function (x) { return x !== best; }); if (g.me.hand.length < R.handMax) g.me.hand.push({ uid: best.uid, id: best.id }); on = best.id; }
    if (f) say(g, { t: "fx", card: h.id, fx: f, on: on });
    if (f === "trust") lose(g, h.id, 1);
  }
  // A table from ghostdeck.py (the forty, the parts, the mistakes, the things) in this version's numbers. scale: how much the things weigh. hard: how hard Ghost bites.
  var FX = { nap: "Your strongest helper must rest.", ask: "One thing gets harder.", ask3: "One thing gets a lot harder.", drop: "You lose a card from your hand.", grow: "Every card of Ghost's gets tougher.", tired: "All your helpers are worn down.", focus: "You have 2 less Focus next round.", send: "Your strongest helper goes back to your hand.", napall: "All your helpers must rest.", trust: "You lose one Trust at once." };
  // A card with ten real uses or more: helped nine times in ten, 1 stronger; under six in ten, 1 weaker.
  function record(c) { var r = c.record; return !r || r.used < 10 ? 0 : r.helped >= .9 * r.used ? 1 : r.helped < .6 * r.used ? -1 : 0; }
  function deck(D, scale, hard) {
    var C = {}, me = D.you.cards, ghost = {}, ids = Object.keys(D.foe.cards), n = 0, of = function (k) { return ids.filter(function (i) { return D.cards[i].kind === k; }); };
    var put = function (i, x) { C[i] = {}; for (var k in D.cards[i]) C[i][k] = D.cards[i][k]; for (k in x) C[i][k] = x[k]; };
    Object.keys(me).forEach(function (i) { var c = D.cards[i], mv = c.kind === "move"; put(i, { kind: mv ? "move" : "helper", power: Math.max(1, record(c) + (mv ? Math.min(Math.round(c.power * 1.5) + 1, 4 + 2 * c.cost) : Math.max(Math.round(c.power * .8), Math.ceil(c.cost * 1.2)))), draw: c.draw || 0, back: c.trust >= 3 ? 1 : 0, stay: mv ? 0 : Math.round(c.cost * .9) + 2 }); });
    var things = D.asks.filter(function (i) { return i !== "final"; }).slice(0, R.goal - 1), part = function (t) { return of("variant").find(function (p) { return (D.index[p] || {})[t]; }); };
    var walls = things.map(part).filter(function (p, i, a) { return p && a.indexOf(p) === i; }).slice(0, 4); walls.forEach(function (i) { put(i, { kind: "part", part: i, cost: 3, stay: 5, bite: 0 }); ghost[i] = 1; n++; });
    var bad = of("pitfall").sort(function (a, b) { return D.cards[a].cost - D.cards[b].cost; }); bad.forEach(function (i) { var c = D.cards[i]; put(i, { kind: "mistake", stay: c.cost + 3, bite: Math.max(1, Math.round(c.cost * .9 * (hard || 1))), effect: (D.fx[i] || [])[0] }); ghost[i] = 1; n++; });
    for (var k = 2; k <= R.copies; k++) bad.forEach(function (i) { if (n < R.deck && ghost[i] < k && (k < 3 ? C[i].cost < 7 : C[i].cost < 6)) { ghost[i]++; n++; } });
    for (k = 2; k <= R.copies; k++) bad.forEach(function (i) { if (n < R.deck && ghost[i] < k) { ghost[i]++; n++; } });
    var w = things.map(function (i) { return D.cards[i].weight; }), mean = w.reduce(function (a, b) { return a + b; }, 0) / w.length;
    things.forEach(function (i, x) { put(i, { kind: "thing", part: walls.indexOf(part(i)) >= 0 ? part(i) : null, weight: Math.max(4, Math.round(20 * (.5 + .5 * w[x] / mean) * scale)) }); }); while (things.length < R.goal - 1) { var id = "again-" + things.length; C[id] = { id: id, kind: "thing", name: "Once More", mark: "🔁", what: "One of the things, looked at a second time.", weight: Math.round(20 * scale) }; things.push(id); }
    put("final", { kind: "thing", part: null, weight: Math.round(29 * scale) }); return { play: 2, cards: C, me: me, ghost: ghost, things: things.concat("final"), fx: FX, rounds: "first to six" };
  }

  // Five kinds of companionship, five ways to play the same cards. Each leans on other cards and has one rule of its own.
  var STYLES = {
    everyday: { name: "Every Day", mark: "🏡", line: "A bit of everything, and always there.", way: "No rule of its own.", like: null },
    done: { name: "Getting It Done", mark: "✅", line: "Productivity. It takes work off somebody's hands and finishes it.", way: "When a thing is answered, you draw a card.", like: function (c) { return (c.kind === "move" ? 2 : 0) + (c.cost === 1 ? 7 : c.cost < 7 ? 2 : 0); } },
    there: { name: "Being There", mark: "🫂", line: "Emotional support. It listens, stays, and guards the Trust.", way: "When you are down to two Trust cards, a helper that worked can still stand guard. Then it rests a round.", like: function (c) { return (c.kind === "helper" ? 6 : 0) + (c.back ? 3 : 0) + (c.cost === 1 ? 5 : c.cost > 3 && c.cost < 8 ? 2 : 0); } },
    learn: { name: "Learning Together", mark: "🌱", line: "Curiosity. Slow at first, and it grows.", way: "With three cards or fewer in your hand, you draw one more.", like: function (c) { return (c.cost >= 7 ? 6 : c.cost >= 4 ? 6 : c.cost === 1 ? 8 : 2) + (c.draw ? 3 : 0); } },
    play: { name: "Making and Playing", mark: "🎨", line: "Creativity and fun. Many small tries, quickly.", way: "Your first card each round costs 1 less.", like: function (c) { return c.cost > 8 ? 5.5 : 9 - c.cost; } } };
  function style(D, name) {      // 22 different cards, up to 12 of them the deck's own that suit the style best; the other 18 are the style's
    var S = STYLES[name]; if (!S || !S.like) return D.me; var ids = Object.keys(D.me), C = D.cards, o = {}, n = 0, add = function (i, most) { if (n < R.deck && (o[i] || 0) < most) { o[i] = (o[i] || 0) + 1; n++; } };
    var by = ids.slice().sort(function (a, b) { return S.like(C[b]) - S.like(C[a]) || C[a].cost - C[b].cost; });
    ids.forEach(function (i) { if (C[i].cost === 1) add(i, 1); }); by.filter(function (i) { return !C[i].base; }).slice(0, 12).forEach(function (i) { add(i, 1); });
    var rest = ids.filter(function (i) { return !o[i]; }), want = Math.max(0, 22 - n), step = rest.length / Math.max(1, want); for (var j = 0; j < want; j++) add(rest[Math.floor(j * step)], 1);
    for (var k = 1; k <= R.copies; k++) by.slice(0, k < 3 ? 18 : 32).forEach(function (i) { add(i, k); }); return o;
  }

  // Two plain, sensible players
  function mine(g) {
    var best = null, see = function (v, move) { if (v > 0 && (!best || v > best.v)) best = { v: v, move: move, f: function () { return (move[0] === "p" ? play : work)(g, move[1], move[2]); } }; }, ts = targets(g), risk = g.gh.bench.reduce(function (a, b) { return a + (g.C[b.id].kind === "part" ? 0 : 1); }, 0), close = R.goal - g.gh.score;
    var worth = function (n, t) { var th = g.things.indexOf(t) >= 0, hit = Math.min(n, t.left), kill = n >= t.left, c = g.C[t.id];
      if (th) return hit * .9 + (kill ? 7 + (g.me.score === R.goal - 1 ? 99 : 0) : 0) + (1 - t.left / t.full) * 2 - (n - hit) * .3;
      return hit * (c.kind === "part" ? .7 : .8) + (kill ? 2 + (c.bite || 0) * (close < 3 ? 1.6 : .8) : 0) - (n - hit) * .3; };
    g.me.hand.forEach(function (h) { var c = g.C[h.id]; if (price(g, c) > g.me.focus) return;
      if (c.kind === "helper") { if (g.me.bench.length < R.bench) see(5 + c.power + c.stay * .5 + (c.back && g.gh.score ? 4 : 0) + (c.draw || 0), ["p", h.uid]); }
      else ts.forEach(function (t) { see(worth(c.power, t) - c.cost * .5 + (c.back && g.gh.score ? 4 : 0) + (c.draw || 0), ["p", h.uid, t.uid]); }); });
    var up = g.me.bench.filter(function (h) { return h.ready; });
    up.forEach(function (h) { var stay = risk > g.me.bench.filter(function (x) { return x.ready && x !== h; }).length ? (g.way === "there" && g.gh.score >= 4 ? 0 : close <= 2 ? 9 : close <= 3 ? 4 : 1.5) : 0;   // is it needed on guard?
      ts.forEach(function (t) { var th = g.things.indexOf(t) >= 0, b = th ? 0 : g.C[t.id].bite || 0; see(worth(g.C[h.id].power, t) - stay - (b >= h.left ? 2.5 : b * .3), ["w", h.uid, t.uid]); }); });
    return best;
  }
  function chooseGuard(g, a) {
    var c = g.C[a.id], n = c.bite >= R.two ? 2 : 1, close = R.goal - g.gh.score, up = g.me.bench.filter(function (x) { return stands(g, x); }); if (!up.length) return null;
    var v = up.map(function (h) { var p = g.C[h.id]; return [(p.power >= a.left ? 5 : p.power * .3) - (c.bite >= h.left ? 2 + p.cost * .8 : 0) + n * (close <= n ? 99 : close <= 3 ? 5 : 2.4), h]; }).sort(function (x, y) { return y[0] - x[0]; })[0]; return v[0] > 0 ? v[1].uid : null;
  }
  function chooseAttack(g) {      // the one that would get through, or hurt the most; two Trust are worth more than one
    var up = g.gh.bench.filter(function (a) { return a.ready && g.C[a.id].kind !== "part"; }), strong = Math.max.apply(null, [0].concat(g.me.bench.filter(function (x) { return stands(g, x); }).map(function (h) { return g.C[h.id].power; })));
    return up.map(function (a) { var c = g.C[a.id]; return [c.bite * 1.5 + (c.bite >= R.two ? 4 : 0) + (a.left > strong ? 2 : 0) + g.r() * 2, a]; }).sort(function (x, y) { return y[0] - x[0]; }).map(function (x) { return x[1]; })[0];
  }
  function chooseLand(g) {
    var can = g.gh.hand.filter(function (h) { return g.C[h.id].cost <= g.gh.focus; }); if (!can.length || g.gh.bench.length >= R.field) return null;
    return can.map(function (h) { var c = g.C[h.id]; return [c.cost * 1.5 + (c.kind === "part" ? (g.things.some(function (t) { return !t.done && g.C[t.id].part === c.part; }) ? g.me.score + 1 : -9) : 0) + (/nap|send|tired/.test(c.effect || "") ? g.me.bench.length : 0) + g.r() * 3, h]; }).sort(function (a, b) { return b[0] - a[0]; })[0][1].uid;
  }
  function day(g, aim) { g.aim = aim || null; g.round++; say(g, { t: "round" }); wake(g, g.me); if (g.over) return; for (var k = 0; k < 60 && !g.over; k++) { var m = mine(g); if (!m || m.f()) break; } }
  function dusk(g) {               // Ghost wakes and attacks with one card, so everybody can follow it
    if (g.over) return null; say(g, { t: "ghost" }); wake(g, g.gh); if (g.over) return null; var a = chooseAttack(g); if (a) say(g, { t: "attack", card: a.id, from: a.uid }); return a || null;
  }
  function night(g, picks) { var a = dusk(g); if (a) guard(g, a, chooseGuard(g, a)); after(g, picks); }
  function after(g, picks) {       // picks: the cards Ghost chose to put down, by name; without them he chooses for himself
    for (var k = 0; k < 6 && !g.over && g.gh.bench.length < R.field; k++) { var u = picks ? (g.gh.hand.find(function (h) { return h.id === picks[k] && g.C[h.id].cost <= g.gh.focus; }) || {}).uid : chooseLand(g); if (u) land(g, u); else if (!picks) break; }
  }
  // What is about to happen: at most three short lines, so there is always one more thing to see.
  function next(g) {
    var o = [], hit = g.me.bench.reduce(function (n, h) { return n + g.C[h.id].power; }, 0), t = targets(g).filter(function (t) { return g.things.indexOf(t) >= 0; }).sort(function (a, b) { return a.left - b.left; })[0], f = Math.min(R.focusMax, g.round + 1 + R.ahead) - g.me.less;
    if (t && t.left <= hit + 4) o.push({ t: "near", card: t.id, n: t.left });
    var big = g.me.hand.filter(function (h) { return g.C[h.id].cost === f; }).sort(function (a, b) { return g.C[b.id].power - g.C[a.id].power; })[0]; if (big) o.push({ t: "card", card: big.id });
    var w = g.things.map(function (t) { return !t.done && wall(g, t); }).filter(Boolean).sort(function (a, b) { return a.left - b.left; })[0]; if (w && o.length < 2) o.push({ t: "wall", card: w.id, n: w.left });
    var b = g.gh.bench.filter(function (x) { return (g.C[x.id].bite || 0) >= R.two; })[0]; if (b) o.push({ t: "danger", card: b.id });
    if (g.me.score === R.goal - 1 || g.gh.score === R.goal - 1) o.unshift({ t: "last", me: g.me.score === R.goal - 1, ghost: g.gh.score === R.goal - 1 });
    return o.slice(0, 3);
  }
  function round(g) { day(g); night(g); }
  function auto(g) { while (!g.over && g.round < 60) round(g); return g; }
  // somebody who names one card and stays on it until it is answered, as `ghostdeck.py day` asks
  function stay(g) { var on = null; while (!g.over && g.round < 60) { var o = g.things.filter(function (t, i) { return !t.done && (i < g.things.length - 1 || g.things.every(function (x) { return x.done || x === t; })); }); if (!o.some(function (t) { return t.id === on; })) on = o[0].id; day(g, on); night(g); } return g; }
  return { R: R, stay: stay, wall: function (g, t) { return !t.done && wall(g, t) || null; }, start: start, round: round, day: day, night: night, dusk: dusk, after: after, dawn: function (g) { g.round++; say(g, { t: "round" }); wake(g, g.me); }, mine: mine, chooseGuard: chooseGuard, price: price, stands: stands, next: next, auto: auto, deck: deck, style: style, STYLES: STYLES, play: play, work: work, guard: guard, land: land, targets: targets, open: open, wall: wall, rng: rng };
})();
if (typeof module !== "undefined") module.exports = Match;
