// The rules of a Ghost Deck: the table, the ghost's own way of playing, and a plain player. No drawing, no files, no network.
var Engine = (function () {
  var R = { deck: 40, hand: 5, focusMax: 10, trust: 25, bench: 5, field: 6, asks: 4, days: 16, copies: 3, handMax: 9, legs: 5, punch: 2.5 };
  // What a mistake card does the moment it lands: {card: [effect, words]}. The deck fills this in.
  var FX = {};

  function rng(seed) { var s = seed | 0; return function () { s = (s + 0x6D2B79F5) | 0; var t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function shuffle(a, r) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
  function list(deck) { var out = []; Object.keys(deck.cards).forEach(function (id) { for (var i = 0; i < deck.cards[id]; i++) out.push(id); }); return out; }

  // One match. index[variant][need] says which variants have something for a need.
  function start(C, index, you, foe, seed, buddy, opt) {
    var r = rng(seed), asks = opt.asks;
    var g = { C: C, index: index, r: r, seed: seed, turn: 0, trust: R.trust, focus: 0, foeFocus: 0, less: 0, over: null, uid: 0, log: [], buddy: buddy || { name: "Ghost", stats: { debugging: 25, patience: 22, chaos: 73, wisdom: 8, snark: 18 } },
      build: you.build, built: false, moves: 0, read: [], bench: [], field: [], hand: [], deck: shuffle(list(you), r), foeHand: [], foeDeck: shuffle(list(foe), r), playable: [0, 0], opt: opt || {} };
    g.asks = asks.map(function (id) { var w = C[id].weight; return { uid: ++g.uid, id: id, left: w, full: w, done: false }; });
    if (opt && opt.read) opt.read.forEach(function (i) { if (g.read.indexOf(i) < 0) g.read.push(i); });   // what an earlier match already read
    for (var i = 0; i < R.hand; i++) { draw(g); foeDraw(g); }
    begin(g); return g;
  }
  function say(g, e) { e.turn = g.turn; g.log.push(e); return e; }
  function draw(g) { if (g.deck.length && g.hand.length < R.handMax) g.hand.push({ uid: ++g.uid, id: g.deck.pop() }); }
  function foeDraw(g) { if (g.foeDeck.length && g.foeHand.length < R.handMax) g.foeHand.push(g.foeDeck.pop()); }
  function begin(g) {
    g.turn++; g.focus = Math.max(0, Math.min(R.focusMax, g.turn) - g.less); g.less = 0; g.moves = 0; draw(g);
    g.bench.forEach(function (h) { h.ready = !h.nap; h.nap = false; });
    g.hand.forEach(function (c) { g.playable[1]++; if (cost(g, c.id) <= g.focus) g.playable[0]++; });
    say(g, { t: "turn", focus: g.focus });
  }
  function cost(g, id) {
    return Math.max(1, g.C[id].cost);
  }
  // Who, among what you have read (or your build's own code), has something for this need?
  function helpers(g, need) { return Object.keys(g.index).filter(function (v) { return g.index[v][need] && g.read.indexOf(v) >= 0; }); }
  function open(g, a) { return !a.done && (a.id !== "final" || (g.built && g.asks.every(function (x) { return x.done || x === a; }))); }
  function targets(g) { return g.field.concat(g.asks.filter(function (a) { return open(g, a); })); }
  function find(g, uid) { return g.field.concat(g.asks, g.bench, g.hand).find(function (x) { return x.uid === uid; }); }

  function force(g, id, t) {   // how hard does this card hit that one?
    var c = g.C[id], k = g.C[t.id], p = c.kind === "move" ? Math.floor(c.power * R.punch) : c.power, s = c.strong || [], twice = false;
    if (s.indexOf(t.id) >= 0 || (k.kind === "variant" && s.indexOf("variant") >= 0)) twice = true;
    if (k.kind === "need" && helpers(g, t.id).length) twice = true;
    if (twice) p *= 2;
    var half = k.kind === "pitfall" && c.kind === "basic" && !twice; if (half) p = Math.ceil(p / 2);   // tools alone do not cure a pitfall
    var alone = c.kind === "move" && !g.bench.length; if (alone) p = Math.ceil(p / 2);   // a way of working needs somebody to do it
    return { hit: p, twice: twice, half: half, alone: alone };
  }
  function strike(g, id, t) {
    var f = force(g, id, t); t.left -= f.hit;
    var e = say(g, { t: "hit", card: id, on: t.id, hit: f.hit, twice: f.twice, left: Math.max(0, t.left) });
    if (t.left > 0) return e;
    if (g.C[t.id].kind === "need") { t.done = true; e.done = true; g.trust = Math.min(R.trust, g.trust + 3); say(g, { t: "answered", card: t.id, by: id }); }
    else {
      g.field = g.field.filter(function (x) { return x !== t; }); e.gone = true;
      if (g.C[t.id].kind === "variant" && g.read.indexOf(t.id) < 0) { g.read.push(t.id); say(g, { t: "read", card: t.id }); }
    }
    if (g.asks.every(function (a) { return a.done; })) finish(g, true, "Every one has an answer.");
    return e;
  }
  function finish(g, won, why) { if (!g.over) { g.over = { won: won, why: why }; say(g, { t: "over", won: won, why: why }); } }

  // What you can do. Each returns null, or why not.
  function build(g) {
    if (g.over) return "It is over."; if (g.built) return "Your build is already standing.";
    var k = g.C[g.build].cost; if (k > g.focus) return "That needs " + k + " Focus."; g.focus -= k; g.built = true; say(g, { t: "play", card: g.build, on: null }); return null;
  }
  function play(g, uid, on) {
    if (g.over) return "It is over.";
    var h = g.hand.find(function (x) { return x.uid === uid; }); if (!h) return "That card is not in your hand.";
    var c = g.C[h.id], k = cost(g, h.id), t = on == null ? null : targets(g).find(function (x) { return x.uid === on; });
    if (k > g.focus) return "That needs " + k + " Focus.";
    if (c.kind === "basic" && g.bench.length >= R.bench) return "Your bench is full.";
    if (c.kind === "move" && !t) return "Choose what to play it on.";
    g.focus -= k; g.hand = g.hand.filter(function (x) { return x !== h; });
    say(g, { t: "play", card: h.id, on: t ? t.id : null });
    for (var i = 0; i < (c.draw || 0) + (c.kind === "move" ? 1 : 0); i++) draw(g);   // a way of working also teaches: one card more
    if (c.trust) g.trust = Math.min(R.trust, g.trust + c.trust);
    if (c.kind === "basic") g.bench.push({ uid: h.uid, id: h.id, legs: R.legs, ready: true, nap: false });
    else { g.moves++; strike(g, h.id, t); }
    return null;
  }
  function work(g, uid, on) {
    if (g.over) return "It is over.";
    var h = g.bench.find(function (x) { return x.uid === uid; }), t = targets(g).find(function (x) { return x.uid === on; });
    if (!h) return "Not on your bench."; if (!h.ready) return g.C[h.id].name + " has worked this turn."; if (!t) return "That cannot be worked on now.";
    h.ready = false; h.legs--; strike(g, h.id, t);
    if (h.legs <= 0) { g.bench = g.bench.filter(function (x) { return x !== h; }); say(g, { t: "home", card: h.id }); }
    return null;
  }
  function end(g, picks) {   // picks: what the other side chose to play; without it the buddy's stats decide
    if (g.over) return;
    var d = 0; g.field.forEach(function (x) { d += g.C[x.id].drain; }); g.trust -= d; if (d) say(g, { t: "drain", hit: d });
    if (g.trust <= 0) { g.trust = 0; return finish(g, false, "The trust is gone."); }
    foeTurn(g, picks); if (g.trust <= 0) { g.trust = 0; return finish(g, false, "The trust is gone."); }
    if (g.turn >= R.days) return finish(g, false, "The days are used up.");
    begin(g);
  }

  // The buddy. Its own five stats decide how it plays.
  function foeTurn(g, picks) {
    var s = g.buddy.stats, r = g.r, C = g.C; g.foeFocus = Math.min(R.focusMax, g.turn); foeDraw(g);
    for (var guard = 0; guard < 6 && g.field.length < R.field; guard++) {
      var can = g.foeHand.filter(function (id) { return C[id].cost <= g.foeFocus && (!picks || picks[guard] === id); });
      if (!can.length) break;
      var worth = function (id) {
        var c = C[id], v = c.drain * 3 + c.weight * 0.5, fx = (FX[id] || [])[0];
        if (fx) v += (/nap|tired|send/.test(fx) ? g.bench.length : 2) * (0.5 + s.debugging / 60);             // debugging: knows where it hurts
        if (c.kind === "variant") v -= s.wisdom / 25 * Object.keys(g.index[id] || {}).filter(function (n) { return g.asks.some(function (a) { return a.id === n && !a.done; }); }).length;   // wisdom: does not hand you what you need
        v -= s.patience / 40 * (g.foeFocus - c.cost > 3 ? 1 : 0);                                              // patience: no small cards on a big turn
        return v + (r() - 0.5) * s.chaos / 7;                                                                 // chaos: anything can happen
      };
      var pick = can.map(function (id) { return [worth(id), id]; }).sort(function (a, b) { return b[0] - a[0]; })[0][1], c = C[pick];
      g.foeFocus -= c.cost; g.foeHand.splice(g.foeHand.indexOf(pick), 1);
      g.field.push({ uid: ++g.uid, id: pick, left: c.weight, full: c.weight }); say(g, { t: "foe", card: pick }); land(g, pick);
    }
  }
  function land(g, id) {
    var f = FX[id]; if (!f) return; var r = g.r, any = function (a) { return a[Math.floor(r() * a.length)]; }, asks = g.asks.filter(function (a) { return !a.done; });
    var strong = g.bench.slice().sort(function (a, b) { return g.C[b.id].power - g.C[a.id].power; })[0], on = null;
    var harder = function (n) { var a = any(asks); a.left += n; a.full = Math.max(a.full, a.left); on = a.id; };
    if (f[0] === "nap" && strong) { strong.nap = true; on = strong.id; }
    if (f[0] === "napall") g.bench.forEach(function (h) { h.nap = true; });
    if (f[0] === "ask") harder(2); if (f[0] === "ask3" || f[0] === "forget") harder(3);
    if (f[0] === "drop" && g.hand.length) { var h = any(g.hand); g.hand = g.hand.filter(function (x) { return x !== h; }); on = h.id; }
    if (f[0] === "grow") g.field.forEach(function (x) { x.left++; x.full = Math.max(x.full, x.left); });
    if (f[0] === "tired") { g.bench.forEach(function (h) { h.legs--; }); g.bench = g.bench.filter(function (h) { return h.legs > 0; }); }
    if (f[0] === "focus") g.less = 2;
    if (f[0] === "send" && strong) { g.bench = g.bench.filter(function (h) { return h !== strong; }); if (g.hand.length < R.handMax) g.hand.push({ uid: ++g.uid, id: strong.id }); on = strong.id; }
    if (f[0] === "trust") g.trust -= 3;
    say(g, { t: "fx", card: id, on: on, text: f[1] });
  }

  // A plain, sensible player for the tests, and for "show me a good move".
  function advise(g) {
    var ts = targets(g), best = null;
    var val = function (id, t, price) {
      var f = force(g, id, t), k = g.C[t.id], hit = Math.min(f.hit, t.left), kill = f.hit >= t.left, danger = g.trust < 12 ? 1.8 : 1, v;
      if (k.kind === "need") v = hit * (g.turn > 9 ? 1.5 : 1) + (kill ? 5 : 0);
      else { v = hit * k.drain / Math.max(2, t.left) * 2.2 * danger + (kill ? k.drain * 2.5 * danger : 0); if (k.kind === "variant") g.asks.forEach(function (a) { if (!a.done && (g.index[t.id] || {})[a.id] && !helpers(g, a.id).length) v += hit * 0.35; }); }
      return v - (f.hit - hit) * 0.35 - (price || 0) * 0.55;
    };
    var see = function (o) { if (!best || o.v > best.v) best = o; };
    if (!g.built && g.C[g.build].cost <= g.focus && g.turn >= 5) see({ v: 9, a: "build" });
    g.hand.forEach(function (h) {
      var c = g.C[h.id], k = cost(g, h.id); if (k > g.focus) return;
      if (c.kind === "basic") { if (g.bench.length < R.bench) see({ v: 6 + c.power * 1.2 + (g.bench.length ? 0 : 8) - (R.days - g.turn < 2 ? 5 : 0), a: "play", uid: h.uid }); }
      else ts.forEach(function (t) { var v = val(h.id, t, k); if (v > 1) see({ v: v, a: "play", uid: h.uid, on: t.uid }); });
    });
    g.bench.forEach(function (h) { if (h.ready) ts.forEach(function (t) { see({ v: Math.max(0.01, val(h.id, t)), a: "work", uid: h.uid, on: t.uid }); }); });
    return best;
  }
  function act(g, m) { return m.a === "build" ? build(g) : m.a === "play" ? play(g, m.uid, m.on) : work(g, m.uid, m.on); }
  function auto(g) { for (var i = 0; i < 400 && !g.over; i++) { var m = advise(g); if (!m || act(g, m)) end(g); } return g; }
  return { R: R, FX: FX, start: start, build: build, play: play, work: work, end: end, advise: advise, act: act, auto: auto, cost: cost, force: force, targets: targets, helpers: helpers, open: open, find: find, rng: rng, shuffle: shuffle };
})();
if (typeof module !== "undefined") module.exports = Engine;
