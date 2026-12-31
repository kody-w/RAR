/* RAR's one answer to "What do you need done?"

   Find.load(data) reads api/v1/find.json once. Find.ask(index, words) answers with one of seven honest kinds:
     rar       a question about RAR itself: is it free, is it safe, how do I take a skill out again
     does      a card in RAR does this
     maybe     something close: up to three names and a question, no claim
     already   any AI does this by itself: just ask it
     not_yet   nobody has made this yet
     stuck     somebody made it, but it can't run in today's Brainstem
     unsure    nothing fits well enough to say so
   It runs in the page and in the tests (node). There is no server, and nothing typed leaves the page. */
(function (root) {
  "use strict";
  var STOP = {};
  ("a an the and or for to of in on with that this it its is are be as by from at into via when which their them all any " +
   "based each one other than then they i me my we us our you your he she his her can could will would should may might must do does did " +
   "am was were been being have has had just so if there here what who how why where not no yes please need needs want wants like help " +
   "get got let make makes made making give gives use using able about up out over under some something someone somebody anything thing things " +
   "every really very also too more most much many lot now again only own ai agent agents tool app way go going keep im ive id dont cant wont doesnt isnt " +
   "thats whats theres lets").split(" ").forEach(function (w) { STOP[w] = 1; });

  var POINTS = { "this": 1, it: 1, these: 1, them: 1, you: 1, your: 1, rar: 1, here: 1 };
  var MAKE = { make: 1, build: 1, create: 1, write: 1 };
  var TASK = /^\W*((please|can you|could you|help me|i want to|i need to|i have to|let me)\W+)*(make|build|create|write|check|scan|test|fix my)\b/i;   // "write this up" and "check this file" are work, "who wrote this" is a question about RAR

  /* Words that mean the same to somebody who asks. The first one stands for all of them. */
  var SAME = {};
  ("slides slide deck decks powerpoint ppt pptx presentation presentations keynote|excel spreadsheet spreadsheets xlsx xls|invoice invoices|" +
   "resume cv|picture pictures photo photos image images pic pics|email emails mail mails inbox|chat chats conversation conversations|customer customers client clients|" +
   "employee employees staff|bug bugs error errors|video videos film films movie movies clip clips|summary summaries summarize summarise summarized summarizing summarising recap|" +
   "contract contracts agreement agreements|website websites site sites webpage webpages|document documents doc docs|write wrote written writes writing|buy bought|spend spent spending|" +
   "say said|send sent|find found|speak spoke spoken speaking speech|teach taught teaching|child children kid kids|remember remembers remembering remembered memory memories|" +
   "color colour colors colours|check cheque|program programme|center centre|holiday holidays vacation|test tests testing tested exam exams quiz|news|apply applies applied applying").split("|").forEach(function (row) {
    row = row.split(" "); row.forEach(function (w) { SAME[w] = row[0]; });
  });

  /* The same word in its usual forms: plan, planned and planning are one word, and plane is another. Small on purpose. */
  function stem(w) {
    if (SAME[w]) return SAME[w];
    if (w.length < 3 || /\d/.test(w)) return w;
    if (w.length > 3) {
      w = w.replace(/([^aeiou].*)ies$/, "$1y").replace(/(ss|sh|ch|x|z)es$/, "$1").replace(/([^su])s$/, "$1").replace(/is(e|ed|ing|ation)$/, "iz$1");
      var m = /^(.*[aeiouy].*)(ing|ed)$/.exec(w);
      if (m && m[1].length > 2) {
        w = m[1];
        if (/..([bdfgmnprt])\1$/.test(w)) w = w.slice(0, -1);
        else if (SHORT.test(w)) w += "e";   // timed is time, not Tim
      }
      w = w.replace(/ization$/, "ize").replace(/(...)ation$/, "$1ate").replace(/(...)ly$/, "$1");
      if (!SHORT.test(w.slice(0, -1))) w = w.replace(/e$/, "");
    }
    return w.replace(/([^aeiou])y$/, "$1i");
  }
  var SHORT = /^[^aeiou]*[aeiouy][^aeiouwxy]$/;   // plan, win, car, not: with an e behind it, a word like this is another word
  function tokens(text) { return String(text || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[\u2019']/g, "")
    .replace(/\bwont\b/g, "will not").replace(/\bcan(t|not)\b/g, "can not").replace(/\b(do|does|did|is|are|was|has|have|would|could)nt\b/g, "$1 not").replace(/\bits not\b/g, "it is not").match(/[a-z0-9]+/g) || []; }
  function words(text, not) { return tokens(text).filter(function (w) { return (not && w === "not") || (!STOP[w] && w.length > 1); }).map(stem); }
  /* One slip of the finger apart: a letter missing, added, changed, or two swapped. */
  function slip(a, b) {
    if (a === b || Math.abs(a.length - b.length) > 1) return a === b;
    var i = 0, j = 0; while (i < a.length && a[i] === b[i]) i++;
    while (j < a.length - i && j < b.length - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++;
    var x = a.length - i - j, y = b.length - i - j;
    return (x <= 1 && y <= 1) || (x === 2 && y === 2 && a[i] === b[i + 1] && a[i + 1] === b[i]);
  }
  function set(list) { var s = {}; list.forEach(function (w) { s[w] = 1; }); return Object.keys(s); }

  /* data.say is the bridge from the catalog's words to everyday ones: { "refund": ["money back", "reimburse"] }. */
  function load(data) {
    var index = { cards: [], exact: {}, shared: {}, about: data.rar && load({ cards: data.rar, not: 1 }), known: {}, means: {}, P: { via: .8, strange: 1, body: .55, lone: .6, sure: .3, plain: .55, firm: .7, like: .8, missed: .25, close: .8, same: .6, away: .95, made: .85, extra: .98 } };
    data.cards.forEach(function (c) { Object.assign(c, (data.words || {})[c.name]); });
    index.cards = data.cards.map(function (c) { return { card: c, kind: c.stuck ? "stuck" : "does" }; })
      .concat((data.already || []).map(function (c) { return { card: c, kind: "already" }; }), (data.not_yet || []).map(function (c) { return { card: c, kind: "not_yet" }; }));
    index.cards.forEach(function (c) {
      var k = c.card, said = {}, title = words(k.title);
      (k.asks || []).concat(k.title || []).forEach(function (a) { var key = set(tokens(a)).sort().join(" "); if (index.exact[key] && index.exact[key] !== k) index.shared[key] = 1; index.exact[key] = index.exact[key] || k; });
      c.lines = (k.asks || []).concat(k.say || k.what || [], (k.words || "").split(" ")).map(function (a) { return set(words(a, data.not)); })
        .concat((k.asks_it || []).map(function (a) { var l = set(words(a, data.not)); l.it = tokens(a).indexOf("it") >= 0 ? "it" : "this"; return l; }));
      c.lines.forEach(function (l) { l.forEach(function (w) { said[w] = 1; }); });
      /* Egg Hatcher has nothing to do with eggs: a word that stands only in the title counts for less. */
      c.lines.push(set(title.filter(function (w) { return said[w]; })));
      c.has = {};
      words((k.does || "") + " " + (k.tags || []).join(" ")).concat(title).forEach(function (w) { c.has[w] = index.P.body; });
      c.lines.forEach(function (l) { l.forEach(function (w) { c.has[w] = 1; }); });
      Object.keys(c.has).forEach(function (w) { index.known[w] = (index.known[w] || 0) + 1; });
    });
    Object.keys(data.say || {}).forEach(function (word) {
      var to = stem(word);
      data.say[word].forEach(function (phrase) {
        var key = tokens(phrase).map(function (w) { return STOP[w] ? w : stem(w); }).join(" ");
        if (key !== to) (index.means[key] = index.means[key] || {})[to] = 1;
      });
    });
    index.cards.forEach(function (c) {
      c.lines = c.lines.map(function (l) { return { it: l.it, has: l.reduce(function (h, w) { h[w] = 1; return h; }, {}), size: Math.sqrt(l.reduce(function (n, w) { return n + Math.pow(rare(index, w), 2); }, 0)) }; });
    });
    if (index.about) index.about.whole = index;   // "contracts" is a word of its own here, not "contact" with a slip
    return index;
  }
  function rare(index, w) { return Math.log(1 + index.cards.length / (1 + (index.known[w] || 0))); }

  /* What was said, as the things it is about. "He wants his money back" is one thing, refund, and not also money. */
  function parts(index, text) {
    var seq = tokens(text).map(function (w) { return STOP[w] ? w : stem(w); }), out = [], i = 0;
    while (i < seq.length) {
      var n = 3, key = "";
      for (; n > 0; n--) { key = seq.slice(i, i + n).join(" "); if (i + n <= seq.length && index.means[key] && (n > 1 || !STOP[key])) break; }
      if (n < 2) {
        n = 1; key = seq[i];
        if ((STOP[key] && !(index.whole && key === "not")) || key.length < 2) { i++; continue; }
        if (!index.known[key] && !index.means[key] && key.length > 4 && !(index.whole && index.whole.known[key])) key = nearest(index, key);
      }
      var own = key.split(" ").filter(function (w) { return !STOP[w] || (index.whole && key === "not"); }), to = Object.keys(index.means[key] || {});
      /* A word weighs what it weighs itself. A phrase weighs what it means: "money back" is as rare as refund. */
      var known = function (w) { return index.known[w]; }, mine = own.filter(known);
      var weight = Math.max.apply(null, (n === 1 && mine.length ? mine : own.concat(to).filter(known)).map(function (w) { return rare(index, w); }).concat(0));
      out.push({ own: own, to: to, weight: weight || index.P.strange });
      i += n;
    }
    out = out.filter(function (p, k) { return out.findIndex(function (q) { return q.own.join() === p.own.join() && q.to.join() === p.to.join(); }) === k; });
    // A word that somebody used stands for itself only: in "play a game", "learn by playing" isn't also the game.
    out.forEach(function (p) { p.to = p.to.filter(function (w) { return !out.some(function (q) { return q !== p && q.own.indexOf(w) >= 0; }); }); });
    return out;
  }
  function nearest(index, w) {
    var near = Object.keys(index.known).filter(function (k) { return k.length > 3 && k[0] === w[0] && slip(k, w); });
    return near.sort(function (a, b) { return index.known[b] - index.known[a]; })[0] || w;
  }
  /* How surely this thing is in there: said outright, or by an everyday word for it. */
  function match(index, part, has) {
    var all = 0, own = 0, via = 0;   // "business loan" met only by business is met by little: each word counts for what it weighs
    part.own.forEach(function (w) { var r = index.known[w] ? rare(index, w) : index.P.strange; all += r; own += r * (has[w] || 0); });
    own = all ? own / all : 0;
    part.to.forEach(function (w) { via = Math.max(via, has[w] || 0); });
    return Math.max(own, via * index.P.via);
  }

  /* Three looks that count the same. near: how much the ask is like one thing people say for this card. hold: how much of the
     ask stands in that one sentence. cover: how much of it the card knows at all.
     away, extra: of two that fit equally well, the one that can be taken right here, and the one that needs nothing else, comes first. */
  function rank(index, text, hide) {
    var P = index.P, ask = parts(index, text), all = 0, size = 0;
    var it = {}; tokens(text).forEach(function (t) { it[t] = 1; });   // asks_it: "can it spend my money" is about RAR, "spend less money" isn't
    ask.forEach(function (p) { all += p.weight; size += p.weight * p.weight; });
    if (!all) return [];
    size = Math.sqrt(size);
    return index.cards.map(function (c, i) {
      var near = 0, hold = 0, cover = 0, met = 0, missed = 0, has = c.has;
      if (index.whole) { has = {}; c.lines.forEach(function (l) { if (!l.it || it[l.it]) Object.assign(has, l.has); }); }
      if (hide && hide.card === i) { has = Object.assign({}, c.has); Object.keys(c.lines[hide.line].has).forEach(function (w) { if (!c.lines.some(function (l, j) { return j !== hide.line && l.has[w]; })) delete has[w]; }); }
      c.lines.forEach(function (l, j) {
        if (!l.size || (l.it && !it[l.it]) || (hide && hide.card === i && hide.line === j)) return;
        var both = 0, share = 0;
        ask.forEach(function (p) { var m = match(index, p, l.has); both += p.weight * p.weight * m; share += p.weight * m / all; });
        near = Math.max(near, both / (l.size * size)); hold = Math.max(hold, share);
      });
      ask.forEach(function (p) { var m = match(index, p, has); cover += p.weight * m / all; met += m > .3; missed += m < .5 ? p.weight / all : 0; });
      near = Math.min(1, near);
      if (ask.length === 1) { hold *= Math.min(1, near * 1.5); cover *= Math.min(1, near * 1.5); }   // one word: it has to be what the sentence is about
      var score = (near + hold + cover) / 3 * (met < 2 && ask.length > 1 ? P.lone : 1);   // one thing in common is not enough
      return { kind: c.kind, card: c.card, near: near, missed: missed, score: score * (c.card.made_up ? P.made : c.card.elsewhere ? P.away : c.card.needs ? P.extra : 1) };
    }).filter(function (h) { return h.score > 0; }).sort(function (a, b) { return b.score - a.score; });
  }

  /* Somebody who types its name gets it, or hears that it can't run. "To Do" is only little words, so letter by letter counts too.
     The words of a name may come in any form and order, but "do I need an account" is not Accounting: one word has to be that very word. */
  function named(index, text) {
    var said = String(text || "").trim().toLowerCase(), it = form(said);
    return said ? index.cards.filter(function (c) {
      if (c.kind !== "does" && c.kind !== "stuck") return false;
      c.names = c.names || [c.card.title, c.card.name, String(c.card.name).split("/").pop()].map(function (n) { return [n.toLowerCase(), form(n)]; });
      return c.names.some(function (n) { return n[0] === said || (it && n[1] === it); });
    }) : [];
  }
  function form(name) { var w = set(words(name)); return (w.length > 1 ? w.sort() : tokens(name).filter(function (t) { return !STOP[t]; })).join(); }

  /* A question about RAR itself. Its answers are a small list of their own, so they change nothing about the skills.
     "Is this private" points at the page, "is this email private" at an email: small words like this and it count for RAR,
     and any word its answers don't know counts against. What somebody already asks a skill, word for word, stays with that skill,
     and "make me a website" asks for a website, not what this one is. */
  function itself(index, text, best) {
    var said = set(tokens(text)).sort(), key = said.join(" "), one = function (list) { return said.some(function (w) { return list[w]; }); }, points = one(POINTS);
    if (!said.length || !index.about || index.exact[key] || (!index.about.exact[key] && (TASK.test(String(text)) || (one(MAKE) && !points)))) return null;
    var hit = index.about.exact[key] ? { card: index.about.exact[key], score: 1 } : words(text).length ? rank(index.about, text)[0] : { card: index.about.cards[0].card, score: 1 };
    /* "My heating isn't working" names a thing that RAR's own answers never speak of, so it is about that thing. */
    if (!index.about.exact[key] && /\b(my|our|this|the|a)\b/i.test(text) && parts(index.about, text).some(function (p) {
      return !p.to.length && !p.own.some(function (w) { return index.about.known[w]; }) && p.own.some(function (w) { return index.known[w]; }); })) return null;
    return hit && hit.score >= 0.6 && hit.score + (points ? 0.3 : 0) >= best ? { kind: "rar", card: hit.card, cards: [] } : null;
  }

  /* A wrong "Get it" costs more than one press. So a card is a fit only when the ask is really like one thing people say for it:
     on the bench 18 of 18 such answers are right. Not when the card knows nothing of a quarter of what was said ("get a small
     business loan" is not Business starter), and not with one word to go by: of 129 everyday words, 86 had a sure answer, and 25
     of those were about something else. */
  function fits(index, text, h) {
    var P = index.P;
    return h.score >= P.firm && h.near >= P.like && h.missed <= P.missed && parts(index, text).length > 1;
  }

  /* Where the thing is says nothing about what to do with it: an address, or "in my Documents folder". */
  var WHERE = /https?:\/\/\S+|\b(that is |thats |that's )?(in|from|on|inside) (my|the) (documents|downloads|desktop)( folder)?\b/gi;

  function ask(index, text) {
    var whole = String(text || ""), bare = whole.replace(WHERE, " ").trim();
    if (words(bare).length > 1) text = bare;   // "find something in my documents" is about the documents
    var own = named(index, text), able = own.filter(function (c) { return c.kind === "does"; });
    if (able.length) return { kind: "does", named: true, cards: able.slice(0, 3).map(function (c) { return { kind: "does", card: c.card, near: 1, score: 1 }; }) };
    if (own.length) return { kind: "stuck", named: true, card: own[0].card, cards: [] };
    var hits = rank(index, text), P = index.P, about = itself(index, text, hits[0] ? hits[0].score : 0);
    if (about) return about;
    // Word for word what is listed for one of them and for no other: that one is meant. "Talk to me" has one word that counts, and many cards know it.
    var key = set(tokens(text)).sort().join(" "), very = index.shared[key] ? null : index.cards.filter(function (c) { return c.card === index.exact[key]; })[0];
    if (very) hits = [{ kind: very.kind, card: very.card, near: 1, missed: 0, score: 1, very: 1 }].concat(hits.filter(function (h) { return h.card !== very.card; }));
    var runs = hits.filter(function (h) { return h.kind !== "stuck"; });
    // Made, but it can't run: something else that surely does it comes first.
    if (parts(index, text).length < 2 && !very) hits = runs;   // one word is not enough to say so
    else if (runs[0] && runs[0].score >= (runs[0].kind === "already" ? P.plain : P.firm) && runs[0].missed <= P.missed) hits = runs;
    var top = hits[0], does = hits.filter(function (h) { return h.kind === "does"; });
    // "Any AI does that" has to be meant: "mow my lawn" isn't, though any AI knows about gardens.
    if (!top || top.score < (top.kind === "already" ? P.plain : P.sure)) return { kind: "unsure", cards: [], near: does.filter(function (h) { return h.score >= P.sure; }).slice(0, 3) };
    if (top.kind === "does" && !top.very && !fits(index, text, top)) return { kind: "maybe", cards: does.filter(function (h) { return h.score >= top.score * P.same; }).slice(0, 3) };
    var sure = does.filter(function (h) { return h.score >= P.sure && h.score >= top.score * P.close; }).slice(0, 3);
    return top.kind === "does" ? { kind: "does", cards: sure } : { kind: top.kind, card: top.card, cards: sure };
  }

  var Find = { words: words, load: load, parts: parts, rank: rank, fits: fits, ask: ask };
  if (typeof module === "object" && module.exports) module.exports = Find; else root.RarFind = Find;
})(typeof self === "object" ? self : this);
