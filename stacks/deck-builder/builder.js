// The Deck Builder in a browser: the same questions and the same deck as deck_builder_agent.py. test_deck_builder.py holds the two together.
// Builder.run(["answer", ...]) plays every answer again from the start, so going back is only leaving the last one out.
var Builder = (function () {
  var VAGUE = /^((i guess|i think|maybe|probably|hopefully|um|well)[, ]+)*(it |this |that |it'?s |they |(the|my|our) \w+ (\w+ )?)?(just )?((works?|is|are|looks?|feels?|gets?|runs?|tastes?|will be) ?)?((much|a lot|really|very|all) )?(better|good|right|well|nicer|fine|fixed|improved?|great|ok|no (bugs|problems))?( now| again)?([, ]+(i guess|i think|maybe|probably|hopefully))*[.!]?$/i;
  var NAMELESS = /^(to |i want to )*((get|be|do|make|become|improve)( \w+){0,2} better( at)?( \w+)?|improve|something|anything|(a |my )?(deck|improvement))[.!]?$/i;
  var DONE = /^((ok|okay|no|nope|yes|yeah|well|um)[, ]+)*((i'?m|i am|we'?re|it'?s) )?(all )?(done|finished?|no more|nothing( else| more)?|none|skip|no|nope|that'?s (all|it|everything|enough))( for now| i have| i'?ve got)?([, ]+(i'?m )?(all )?(done|finished|thanks|thank you|for now))*[.!]*$/i, UNSURE = /^((um|well|er|hm+|no|honestly)[, ]+)*((i'?m )?not (really )?sure|(i )?(don'?t|do not) (really )?know|dunno|no idea)\b/i, FREE = /\b(nobody|no one|no-one|none)\b.*\b(yes|ask|say)\b/i, ASKS = /\b(ask(ing)?|check with|permission|allowed)\b|\b(some(body|one)|they|he|she|must|has to|have to|needs? to)\b.*\b(say|says|agree|yes|ok)\b/i, SELF = /\b(i can|i could|i'?ll|now|myself|me|my own|just (do|get|start)|go ahead|start)\b/i;
  var WHEN = /[0-9]|yesterday|today|tonight|last|week|month|year|monday|tuesday|wednesday|thursday|friday|saturday|sunday|spring|summer|autumn|fall|winter|january|february|march|april|may|june|july|august|september|october|november|december|christmas|when|once|ago/i;
  // id, picture, name, the question, answers to start from, the shortest answer, why it is asked
  var Q = {
    title: ["🎯", "What Is It For?", "What do you want to get better? Give it a short name.", ["Our school newsletter", "The booking page", "My morning routine"], 3, "One thing. A deck about everything is about nothing."],
    about: ["💬", "In One Line", "What is it, and who is it for?", ["Parents read it on Fridays", "Guests book a table with it", "We grow food for four people"], 12, ""],
    wrong: ["👀", "What Did You See?", "Name one thing that is wrong. Say what you saw, not what you think causes it.", ["The date is at the bottom and people miss it", "It says “error 12” when the table is taken", "Somebody always looks for a shoe"], 15, "Go and look now if you can. A card from memory is often about something already fixed."],
    place: ["📍", "Where Is It?", "Where exactly? Somewhere another person could find.", ["Page 1, the last line", "The bed by the fence", "src/booking.py:41"], 3, "A fix without a place is a guess."],
    fix: ["🔧", "What Would You Change?", "What is the one change?", ["Put the date under the title", "Say “that table is taken” and offer the next one", "Shoes go in one box, the night before"], 10, "One change. A second idea is a second card."],
    test: ["🔴", "How Would Anybody Know?", "How would somebody else see that it worked? It must be able to fail.", ["Three people find the date in five seconds", "Book a taken table: the next free one is offered", "Five mornings in a row, nobody looks for a shoe"], 12, "“It works better” can't fail, so it proves nothing."],
    harm: ["⚖️", "What If You Leave It?", "How bad is it to leave this one? Say 3, 2 or 1.", ["3: it costs data, money or trust", "2: it gets in the way", "1: it is only untidy"], 1, ""],
    who: ["🤝", "Who Must Say Yes?", "Can you start on it now, or does somebody have to say yes first?", ["I can start now", "Somebody has to say yes"], 3, "Money, publishing, deleting and other people's things always need a yes."],
    oops: ["💥", "What Went Wrong Before?", "Name one thing that really went wrong once. What happened, and when?", ["On 3 May the newsletter went out with last month's date", "Last summer two families got the same table"], 15, "Ghost plays this card. It must be true. If you know of nothing, ask somebody who was there."],
    keep: ["🔒", "What Must Stay?", "What must nobody touch, even to improve it? Or say: nothing.", ["The drawing on the front page", "Nothing"], 3, ""],
    help: ["🧰", "Who Or What Helps You?", "Name one tool, person or habit that really helps with this, and what it does. Or say: done.", ["Spell check: finds the small mistakes", "Rosa: reads it like a stranger", "Done"], 3, "Each one becomes a card in your hand."]
  };
  var MIN = 3, MOST = 20, SLOTS = ["s-look", "s-parallel", "s-learn", "s-threads", "s-gate", "m-one-slice", "s-judge", "s-swarm", "m-same-questions", "m-red", "m-show", "m-used"];   // the starter cards your own ones take over, best first
  function slug(t, used) { var s = String(t).toLowerCase().normalize("NFKD").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").split("-").slice(0, 4).join("-") || "card", n = s, i = 2; while (used[n]) n = s + "-" + i++; used[n] = 1; return n; }
  function short(t, n) { t = String(t).replace(/\s+/g, " ").trim().replace(/[.!]+$/, ""); if (t.length <= n) return t; t = t.slice(0, n).replace(/\s+\S*$/, "").replace(/\s+(a|an|the|and|or|of|to|in|on|at|is|with|for|by|from|says?|when)$/i, ""); return t + "…"; }
  function score(a) {   // 3, 2 or 1 out of "ok, 3 then"; 0 when it is none of them, or more than one
    var got = (a.split(":")[0].match(/\b(?:[0-9]+|one|two|three)\b/gi) || []).map(function (x) { return { one: "1", two: "2", three: "3" }[x.toLowerCase()] || x; }).filter(function (x, i, l) { return l.indexOf(x) === i; });
    return got.length === 1 && /^[123]$/.test(got[0]) ? +got[0] : 0;
  }
  function who(a) { return FREE.test(a) ? "now" : ASKS.test(a) ? "ask" : SELF.test(a) ? "now" : ""; }
  function no(step, a, n) {   // why this answer does not count yet, or ""
    if (step === "harm") return score(a) ? "" : "say 3, 2 or 1.";
    if (step === "who") return who(a) ? "" : "can you start now, or must somebody say yes?";
    if (UNSURE.test(a)) return "that's fine. Go and look, or ask somebody, and tell me then.";
    if (step === "title" && NAMELESS.test(a)) return "what is it that should get better?";
    if (step === "title" && a.length > 60) return "that is more than a name. A few words will do.";
    if (DONE.test(a)) { if (step === "keep" || step === "help" || step === "oops" && n.oops || step === "wrong" && n.cards >= MIN) return ""; if (step === "wrong") return "a deck needs at least " + MIN + " things. You have " + n.cards + "."; if (step === "oops") return "Ghost needs one true card. What went wrong once?"; }
    if (/^(wrong|fix|test|oops|help)$/.test(step) && Q[step][3].indexOf(a) >= 0) return "that one is my example. What is yours?";
    if (a.length < Q[step][4]) return "say a little more.";
    if (/^(wrong|fix|test)$/.test(step) && VAGUE.test(a)) return step === "test" ? "that can't fail. What would a person do, and what would they see?" : "that is a wish. What exactly?";
    if (step === "oops" && !WHEN.test(a)) return "when was that? A day, a month or a season will do.";
    return "";
  }
  function next(s) {   // which question comes after everything answered so far
    if (!s.title) return "title"; if (!s.about) return "about";
    var c = s.open; if (c) return ["wrong", "place", "fix", "test", "harm", "who"].find(function (q) { return c[q] == null; });
    if (!s.enough) return "wrong"; if (!s.sure) return "oops"; if (s.keep == null) return "keep"; return s.ready ? null : "help";
  }
  function take(s, q, a) {
    var end = DONE.test(a);
    if (q === "title" || q === "about") s[q] = a;
    else if (q === "wrong" && end) s.enough = true;
    else if (q === "oops") { if (end) s.sure = true; else { s.oops.push(a); if (s.oops.length >= 6) s.sure = true; } }
    else if (q === "keep") s.keep = end ? "" : a;
    else if (q === "help") { if (end) s.ready = true; else { s.help.push(a); if (s.help.length >= SLOTS.length) s.ready = true; } }
    else { if (q === "wrong") s.open = {}; s.open[q] = q === "harm" ? score(a) : q === "who" ? who(a) : a;
      if (q === "who") { s.cards.push(s.open); s.open = null; if (s.cards.length >= MOST) s.enough = true; } }
  }
  function deck(s) {
    var used = { now: 1, ask: 1, all: 1, "final": 1, build: 1 }, fx = ["ask", "nap", "drop", "grow", "focus", "tired"];
    var hand = s.help.map(function (h, i) { var m = h.match(/^([^:–—]{2,40})\s*[:–—]\s*(.+)$/), name = short(m ? m[1] : h, 34); return { "in": SLOTS[i], id: slug("my-" + name, used), name: name, what: m ? m[2] : h, mark: "🧰" }; });
    return { deck: "ghost-deck/1", title: s.title, by: "", about: s.about, groups: [{ id: "now", name: "Can start now", line: "Nothing to ask first." }, { id: "ask", name: "Needs a yes", line: "Ask before touching it." }], left_out: s.keep ? [s.keep] : [],
      parts: [{ id: "all", name: "The Whole Thing", size: 4, what: s.about }], hand: hand,
      improve: s.cards.map(function (c) { return { id: slug(c.wrong, used), name: short(c.fix, 40), part: "all", who: c.who, size: 2, harm: c.harm, wrong: c.wrong, better: "What was seen is gone.", fix: c.fix, test: c.test, place: c.place }; }),
      mistakes: s.oops.map(function (o, i) { return { id: slug("was-" + o, used), name: short(o, 40), mark: "💥", size: 3 + i % 4, effect: fx[i % fx.length], what: "It went wrong once, so it can again.", seen: o }; }) };
  }
  function run(answers) {   // {ask, no, had, deck, s}
    var s = { cards: [], oops: [], help: [], open: null }, had = [], q = next(s), out = {};
    for (var i = 0; i < answers.length && q; i++) {
      var a = String(answers[i]).replace(/\s+/g, " ").trim().slice(0, 600), why = no(q, a, { cards: s.cards.length, oops: s.oops.length });
      if (why) { out.no = why; break; }
      had.push(a); take(s, q, a);
      q = next(s);
    }
    out.had = had; out.s = s;
    if (!q) { out.deck = deck(s); return out; }
    var c = Q[q], many = /^(wrong|oops|help)$/.test(q), n = q === "wrong" ? s.cards.length : q === "oops" ? s.oops.length : s.help.length, like = c[3].slice();
    if (many && (q === "wrong" ? n >= MIN : q === "oops" && n > 0)) like = ["Done"].concat(like);
    out.ask = { of: s.open && q !== "wrong" ? s.open.wrong : "", id: q, mark: c[0], name: c[1], ask: many && n ? (q === "help" ? "Who or what else helps? Or say: done." : (q === "wrong" ? "What else is wrong?" : "What else really went wrong, and when?") + (q === "wrong" && n < MIN ? "" : " Or say: done.")) : c[2], like: like, why: c[5],
      at: s.open || q === "wrong" ? "thing " + (s.cards.length + 1) + (s.cards.length < MIN ? " of at least " + MIN : "") : q === "oops" ? "Ghost's side" : q === "help" ? "your hand" : "the start" };
    return out;
  }
  return { run: run, MIN: MIN, SLOTS: SLOTS, Q: Q };
})();
if (typeof module !== "undefined") module.exports = Builder;
