// Checks card.js against tests/rar_card_vectors.json. Run by tests/test_rar_card.py, under node (full, with
// WebCrypto) or macOS JavaScriptCore (everything but the final AES-GCM step, which the Python test then does).
function checkCard(RarCard, V, sdkSource) {
  var out = [], hasCrypto = typeof crypto !== "undefined" && !!crypto.subtle;
  function ok(name, cond, detail) { out.push({ name: name, ok: !!cond, detail: cond ? undefined : String(detail) }); }
  function raises(name, f) { try { f(); ok(name, false, "no error"); } catch (e) { ok(name, true); } }
  ok("word list refused before it's loaded", (function () { try { RarCard.chantOf(1); return false; } catch (e) { return true; } })());
  raises("a wrong word list is refused", function () { RarCard.setWords(["A", "B"]); });
  RarCard.setWords(sdkSource);
  V.chants.forEach(function (c) {
    ok("chant " + c.seed, RarCard.chantOf(c.seed).join(" ") === c.chant, RarCard.chantOf(c.seed).join(" "));
    ok("seed " + c.chant, String(RarCard.seedOf(c.chant)) === c.seed, RarCard.seedOf(c.chant));
  });
  V.read.forEach(function (r) { ok("read " + r.said, RarCard.readChant(r.said).join(" ") === r.chant); });
  V.bad_chants.forEach(function (b) { raises("refuse " + b, function () { RarCard.seedOf(b); }); });
  V.public_seeds.forEach(function (p) {
    ok("public seed " + p.kind + " " + p.name, String(RarCard.publicSeed(p.kind, p.name, p.catalog)) === p.seed);
  });
  V.links.forEach(function (l) {
    var r = RarCard.parseLink(l.link);
    ok("parse " + l.link, r.kind === l.kind && String(r.seed) === l.seed && (!l.catalog || r.catalog === l.catalog) && (r.face || null) === (l.face || null),
       JSON.stringify(r, function (k, v) { return typeof v === "bigint" ? String(v) : v; }));
    if (!l.legacy) ok("make " + l.link, RarCard.publicLink(l.seed, l.catalog, l.face) === l.link);
  });
  V.sha256.forEach(function (h) {
    var b = unescape(encodeURIComponent(h.utf8)), u = new Uint8Array(b.length);
    for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
    ok("sha256 " + h.utf8.slice(0, 20), RarCard.hex(RarCard.sha256(u)) === h.hex);
  });
  var keys = [];
  V.locks.forEach(function (l) {
    var r = RarCard.parseLink(l.link);
    ok("sealed link " + l.title, r.kind === "sealed" && r.chant.join(" ") === l.chant && r.title === l.title && RarCard.b64url(r.lock) === l.lock);
    var enc = unescape(encodeURIComponent(l.chant)), pw = new Uint8Array(enc.length);
    for (var i = 0; i < enc.length; i++) pw[i] = enc.charCodeAt(i);
    var k = RarCard.hex(RarCard.scrypt(pw, r.lock.slice(0, 16), 131072, 8, 1, 32));
    ok("scrypt key " + l.title, k === l.scrypt_key, k);
    keys.push(k);
  });
  raises("damaged sealed link", function () { RarCard.parseLink("c#s/SAGE-ZAP-SENTINEL-PIVOT-CRUX-EXTINGUISH-BIND/AAAA/x"); });
  raises("not a card", function () { RarCard.parseLink("https://example.com/#hello"); });
  raises("a face name is lowercase words", function () { RarCard.parseLink("cards/#p/" + V.chants[3].chant.split(" ").join("-") + "/Not<a>face"); });
  if (!hasCrypto) return out;   // engines without WebCrypto: the caller finishes the AES-GCM step
  var l0 = V.locks[0], lock = RarCard.parseLink(l0.link).lock;
  var card = { seed: V.chants[7].seed, seed_aliases: [], files: { "a.txt": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad" } };
  var abc = new Uint8Array([97, 98, 99]), wrong = new Uint8Array([97]);
  return RarCard.unlock(lock, l0.chant.toLowerCase().split(" ").join("-")).then(function (raw) {
    ok("unlock with the chant", RarCard.hex(raw) === l0.secret);
    return RarCard.unlock(lock, V.locks[1].chant).then(function () { ok("wrong chant refused", false); }, function () { ok("wrong chant refused", true); });
  }).then(function () {
    return RarCard.provePublic(card, V.chants[7].chant, function () { return abc; });
  }).then(function (r) {
    ok("public proof", r.ok, r.why);
    return RarCard.provePublic(card, V.chants[7].chant, function () { return wrong; });
  }).then(function (r) {
    ok("tampered file fails proof", !r.ok && r.bad && r.bad[0] === "a.txt");
    return RarCard.provePublic(card, V.chants[6].chant, function () { return abc; });
  }).then(function (r) {
    ok("other card's chant fails proof", !r.ok);
    return RarCard.provePublic({ seed: card.seed, files: {} }, V.chants[7].chant, function () { return abc; });
  }).then(function (r) { ok("a card with no files is never proven", !r.ok); return out; });
}
if (typeof module !== "undefined") module.exports = checkCard;
