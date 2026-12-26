// card.js: RAR Cards v2 in the browser (CARDS.md is the contract; rar_card.py is the reference).
// No dependencies and no network: the page that embeds it decides what, if anything, to fetch.
// Checked against tests/rar_card_vectors.json by tests/test_rar_card.py (node, or JavaScriptCore on a Mac).
var RarCard = (function () {
  "use strict";
  var WORDLIST_SHA256 = "b0c95bc1a1264ab2e3173c38a0c2c21815523009e609d4274c5fe28c94989fed";
  var SEED_BITS = 70n, PAGE = "https://kody-w.github.io/RAR/cards/";
  var SCRYPT_N = 131072, SCRYPT_R = 8, SCRYPT_P = 1;
  var WORDS = null, INDEX = null;

  // ── SHA-256, HMAC, PBKDF2 (one round), scrypt (RFC 7914) ─────────────────────────────────────
  var K = new Uint32Array([0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,
    0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,
    0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,
    0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,
    0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2]);
  function sha256(msg) {
    var h = new Uint32Array([0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]);
    var l = msg.length, bl = ((l + 9 + 63) >> 6) << 6, p = new Uint8Array(bl);
    p.set(msg); p[l] = 0x80; var bits = l * 8;
    p[bl - 4] = bits >>> 24; p[bl - 3] = bits >>> 16; p[bl - 2] = bits >>> 8; p[bl - 1] = bits;
    p[bl - 5] = Math.floor(bits / 4294967296);
    var w = new Uint32Array(64);
    for (var o = 0; o < bl; o += 64) {
      for (var i = 0; i < 16; i++) w[i] = (p[o+4*i] << 24) | (p[o+4*i+1] << 16) | (p[o+4*i+2] << 8) | p[o+4*i+3];
      for (i = 16; i < 64; i++) {
        var a = w[i-15], b = w[i-2];
        var s0 = ((a >>> 7) | (a << 25)) ^ ((a >>> 18) | (a << 14)) ^ (a >>> 3);
        var s1 = ((b >>> 17) | (b << 15)) ^ ((b >>> 19) | (b << 13)) ^ (b >>> 10);
        w[i] = (w[i-16] + s0 + w[i-7] + s1) | 0;
      }
      var A = h[0], B = h[1], C = h[2], D = h[3], E = h[4], F = h[5], G = h[6], H = h[7];
      for (i = 0; i < 64; i++) {
        var S1 = ((E >>> 6) | (E << 26)) ^ ((E >>> 11) | (E << 21)) ^ ((E >>> 25) | (E << 7));
        var t1 = (H + S1 + ((E & F) ^ (~E & G)) + K[i] + w[i]) | 0;
        var S0 = ((A >>> 2) | (A << 30)) ^ ((A >>> 13) | (A << 19)) ^ ((A >>> 22) | (A << 10));
        var t2 = (S0 + ((A & B) ^ (A & C) ^ (B & C))) | 0;
        H = G; G = F; F = E; E = (D + t1) | 0; D = C; C = B; B = A; A = (t1 + t2) | 0;
      }
      h[0] += A; h[1] += B; h[2] += C; h[3] += D; h[4] += E; h[5] += F; h[6] += G; h[7] += H;
    }
    var out = new Uint8Array(32);
    for (i = 0; i < 8; i++) { out[4*i] = h[i] >>> 24; out[4*i+1] = h[i] >>> 16; out[4*i+2] = h[i] >>> 8; out[4*i+3] = h[i]; }
    return out;
  }
  function concat(a, b) { var c = new Uint8Array(a.length + b.length); c.set(a); c.set(b, a.length); return c; }
  function hmac(key, msg) {
    if (key.length > 64) key = sha256(key);
    var k = new Uint8Array(64); k.set(key);
    var ip = new Uint8Array(64), op = new Uint8Array(64);
    for (var i = 0; i < 64; i++) { ip[i] = k[i] ^ 0x36; op[i] = k[i] ^ 0x5c; }
    return sha256(concat(op, sha256(concat(ip, msg))));
  }
  function pbkdf2(pw, salt, dkLen) {  // one iteration, as scrypt uses it
    var out = new Uint8Array(dkLen), blocks = Math.ceil(dkLen / 32);
    for (var i = 1; i <= blocks; i++) {
      var u = hmac(pw, concat(salt, new Uint8Array([i >>> 24, i >>> 16, i >>> 8, i])));
      out.set(u.subarray(0, Math.min(32, dkLen - (i - 1) * 32)), (i - 1) * 32);
    }
    return out;
  }
  // Salsa20/8 core and BlockMix on flat word arrays, with no allocation in the hot loop.
  function salsaXor(T, Bi, X, xo) {  // X[xo..xo+16] ^= T[Bi..Bi+16], then Salsa20/8 in place
    var j0 = X[xo] ^= T[Bi], j1 = X[xo+1] ^= T[Bi+1], j2 = X[xo+2] ^= T[Bi+2], j3 = X[xo+3] ^= T[Bi+3],
        j4 = X[xo+4] ^= T[Bi+4], j5 = X[xo+5] ^= T[Bi+5], j6 = X[xo+6] ^= T[Bi+6], j7 = X[xo+7] ^= T[Bi+7],
        j8 = X[xo+8] ^= T[Bi+8], j9 = X[xo+9] ^= T[Bi+9], j10 = X[xo+10] ^= T[Bi+10], j11 = X[xo+11] ^= T[Bi+11],
        j12 = X[xo+12] ^= T[Bi+12], j13 = X[xo+13] ^= T[Bi+13], j14 = X[xo+14] ^= T[Bi+14], j15 = X[xo+15] ^= T[Bi+15];
    var x0=j0,x1=j1,x2=j2,x3=j3,x4=j4,x5=j5,x6=j6,x7=j7,x8=j8,x9=j9,x10=j10,x11=j11,x12=j12,x13=j13,x14=j14,x15=j15,u;
    for (var i = 0; i < 8; i += 2) {
      u=x0+x12; x4^=u<<7|u>>>25; u=x4+x0; x8^=u<<9|u>>>23; u=x8+x4; x12^=u<<13|u>>>19; u=x12+x8; x0^=u<<18|u>>>14;
      u=x5+x1; x9^=u<<7|u>>>25; u=x9+x5; x13^=u<<9|u>>>23; u=x13+x9; x1^=u<<13|u>>>19; u=x1+x13; x5^=u<<18|u>>>14;
      u=x10+x6; x14^=u<<7|u>>>25; u=x14+x10; x2^=u<<9|u>>>23; u=x2+x14; x6^=u<<13|u>>>19; u=x6+x2; x10^=u<<18|u>>>14;
      u=x15+x11; x3^=u<<7|u>>>25; u=x3+x15; x7^=u<<9|u>>>23; u=x7+x3; x11^=u<<13|u>>>19; u=x11+x7; x15^=u<<18|u>>>14;
      u=x0+x3; x1^=u<<7|u>>>25; u=x1+x0; x2^=u<<9|u>>>23; u=x2+x1; x3^=u<<13|u>>>19; u=x3+x2; x0^=u<<18|u>>>14;
      u=x5+x4; x6^=u<<7|u>>>25; u=x6+x5; x7^=u<<9|u>>>23; u=x7+x6; x4^=u<<13|u>>>19; u=x4+x7; x5^=u<<18|u>>>14;
      u=x10+x9; x11^=u<<7|u>>>25; u=x11+x10; x8^=u<<9|u>>>23; u=x8+x11; x9^=u<<13|u>>>19; u=x9+x8; x10^=u<<18|u>>>14;
      u=x15+x14; x12^=u<<7|u>>>25; u=x12+x15; x13^=u<<9|u>>>23; u=x13+x12; x14^=u<<13|u>>>19; u=x14+x13; x15^=u<<18|u>>>14;
    }
    X[xo]=x0+j0; X[xo+1]=x1+j1; X[xo+2]=x2+j2; X[xo+3]=x3+j3; X[xo+4]=x4+j4; X[xo+5]=x5+j5; X[xo+6]=x6+j6; X[xo+7]=x7+j7;
    X[xo+8]=x8+j8; X[xo+9]=x9+j9; X[xo+10]=x10+j10; X[xo+11]=x11+j11; X[xo+12]=x12+j12; X[xo+13]=x13+j13; X[xo+14]=x14+j14; X[xo+15]=x15+j15;
  }
  // BlockMix: reads B (2r blocks), writes Y in the scrypt shuffle order, using a 16-word scratch S
  function blockMix(B, Y, S, r) {
    var last = (2 * r - 1) * 16;
    for (var j = 0; j < 16; j++) S[j] = B[last + j];
    for (var i = 0; i < 2 * r; i++) {
      salsaXor(B, i * 16, S, 0);
      var d = (i % 2 ? r + (i >> 1) : (i >> 1)) * 16;
      for (j = 0; j < 16; j++) Y[d + j] = S[j];
    }
  }
  function derive(password, salt, N, r, p, dkLen, onProgress) {
    var B = pbkdf2(password, salt, p * 128 * r), n32 = 32 * r;
    var V = new Uint32Array(n32 * N), X = new Uint32Array(n32), Y = new Uint32Array(n32), S = new Uint32Array(16), q, i, t;
    for (var k = 0; k < p; k++) {
      var off = k * 128 * r;
      for (i = 0; i < n32; i++) { q = off + 4 * i; X[i] = B[q] | (B[q+1] << 8) | (B[q+2] << 16) | (B[q+3] << 24); }
      for (i = 0; i < N; i++) {
        V.set(X, i * n32); blockMix(X, Y, S, r); t = X; X = Y; Y = t;
        if (onProgress && !(i & 8191)) onProgress(i / (2 * N));
      }
      for (i = 0; i < N; i++) {
        var vo = (X[(2 * r - 1) * 16] & (N - 1)) * n32;
        for (t = 0; t < n32; t++) X[t] ^= V[vo + t];
        blockMix(X, Y, S, r); t = X; X = Y; Y = t;
        if (onProgress && !(i & 8191)) onProgress(0.5 + i / (2 * N));
      }
      for (i = 0; i < n32; i++) { q = off + 4 * i; B[q] = X[i]; B[q+1] = X[i] >>> 8; B[q+2] = X[i] >>> 16; B[q+3] = X[i] >>> 24; }
    }
    return pbkdf2(password, B, dkLen);
  }
  // The same scrypt, in slices of about 40 ms, so the page keeps painting and can show progress.
  function deriveAsync(password, salt, N, r, p, dkLen, onProgress) {
    return new Promise(function (resolve, reject) {
      var B, n32 = 32 * r, V, X, Y, S, k = 0, phase = 0, i = 0, off = 0, t, q, c;
      try { B = pbkdf2(password, salt, p * 128 * r); V = new Uint32Array(n32 * N); X = new Uint32Array(n32); Y = new Uint32Array(n32); S = new Uint32Array(16); }
      catch (e) { reject(e); return; }
      function step() {
        try {
          var until = Date.now() + 40;
          while (Date.now() < until) {
            if (k >= p) { resolve(pbkdf2(password, B, dkLen)); return; }
            if (phase === 0) {
              off = k * 128 * r;
              for (i = 0; i < n32; i++) { q = off + 4 * i; X[i] = B[q] | (B[q+1] << 8) | (B[q+2] << 16) | (B[q+3] << 24); }
              i = 0; phase = 1;
            } else if (phase === 1) {
              for (c = 0; c < 1024 && i < N; c++, i++) { V.set(X, i * n32); blockMix(X, Y, S, r); t = X; X = Y; Y = t; }
              if (i === N) { i = 0; phase = 2; }
            } else {
              for (c = 0; c < 1024 && i < N; c++, i++) {
                var vo = (X[(2 * r - 1) * 16] & (N - 1)) * n32;
                for (t = 0; t < n32; t++) X[t] ^= V[vo + t];
                blockMix(X, Y, S, r); t = X; X = Y; Y = t;
              }
              if (i === N) {
                for (i = 0; i < n32; i++) { q = off + 4 * i; B[q] = X[i]; B[q+1] = X[i] >>> 8; B[q+2] = X[i] >>> 16; B[q+3] = X[i] >>> 24; }
                k++; phase = 0;
              }
            }
          }
          if (onProgress) onProgress((k + (phase === 1 ? i / (2 * N) : phase === 2 ? 0.5 + i / (2 * N) : 0)) / p);
          setTimeout(step, 0);
        } catch (e) { reject(e); }
      }
      step();
    });
  }

  function utf8(s) {   // no TextEncoder needed, so this runs in any JavaScript engine
    var b = unescape(encodeURIComponent(s)), out = new Uint8Array(b.length);
    for (var i = 0; i < b.length; i++) out[i] = b.charCodeAt(i);
    return out;
  }
  function hex(b) { var h = ""; for (var i = 0; i < b.length; i++) h += ("0" + b[i].toString(16)).slice(-2); return h; }
  function first70(bytes) { return BigInt("0x" + hex(sha256(bytes))) >> (256n - SEED_BITS); }

  // ── words ────────────────────────────────────────────────────────────────────────────────────
  // The list is rapp_sdk.MNEMONIC_WORDS. Pass rapp_sdk.py's text (or the list); it's refused unless its
  // fingerprint matches, because the word list is the protocol.
  function setWords(srcOrList) {
    var list = srcOrList;
    if (typeof srcOrList === "string") {
      var m = srcOrList.match(/MNEMONIC_WORDS = """([\s\S]*?)"""/);
      if (!m) throw new Error("no chant word list in that file");
      list = m[1].trim().split(/\s+/);
    }
    if (hex(sha256(utf8(list.join("\n") + "\n"))) !== WORDLIST_SHA256) throw new Error("the chant word list doesn't match RAR's");
    WORDS = list.slice(); INDEX = {};
    for (var i = 0; i < WORDS.length; i++) INDEX[WORDS[i]] = i;
  }
  function needWords() { if (!WORDS) throw new Error("load the chant word list first (setWords)"); }

  // Seven words, any case, separated by spaces, hyphens, dots or commas. Without the word list loaded (a sealed
  // card never loads it) this only normalizes; with it, unknown words are refused. Nothing is guessed.
  function readChant(text) {
    var w = (Array.isArray(text) ? text.join(" ") : String(text)).toUpperCase().split(/[\s,.\-]+/).filter(Boolean);
    if (w.length !== 7) throw new Error("a card answers to exactly seven words, not " + w.length);
    if (INDEX) { var bad = w.filter(function (x) { return !(x in INDEX); }); if (bad.length) throw new Error("not words that cards use: " + bad.join(", ")); }
    return w;
  }
  function chantOf(seed) {
    needWords();
    var s = BigInt(seed), out = [];
    if (s < 0n || s >= (1n << SEED_BITS)) throw new Error("a seed is an integer in [0, 2^70)");
    for (var i = 0; i < 7; i++) { out.push(WORDS[Number(s & 1023n)]); s >>= 10n; }
    return out;
  }
  function seedOf(text) {
    needWords();
    var w = readChant(text), s = 0n;
    for (var i = 0; i < 7; i++) s |= BigInt(INDEX[w[i]]) << BigInt(10 * i);
    return s;
  }
  function publicSeed(kind, name, catalog) {
    return catalog ? first70(utf8("rar/2 team\0" + catalog + "\0" + kind + "\0" + name))
                   : first70(utf8("rar/2 public\0" + kind + "\0" + name));
  }

  // A made card (CARDS.md §9) is anyone's: its seed is a fingerprint of its own record, files included, so its
  // seven words name exactly that content and anyone can check it with no catalog.
  var MADE_FIELDS = ["card", "kind", "name", "title", "what", "by", "version", "made", "stamp", "files"];
  function madeSeed(card) {
    var core = {};
    MADE_FIELDS.forEach(function (k) { if (card[k] !== undefined) core[k] = card[k]; });
    return first70(utf8("rar/2 made\0" + canonical(core)));
  }
  function slug(s) { return String(s).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 48) || "card"; }
  // fields: {title, what, by, made (YYYY-MM-DD)}; files: {path: Uint8Array}. -> the card record.
  function mint(fields, files) {
    var title = String(fields.title || "").trim(), what = String(fields.what || "").trim(), by = String(fields.by || "").trim();
    if (!title || title.length > 80 || what.length > 300 || !by || by.length > 80) throw new Error("a made card has a title (up to 80 characters), a line about it and a maker");
    var paths = Object.keys(files).sort();
    if (!paths.length) throw new Error("a made card holds at least one file");
    var c = { card: "rar/2", kind: "made", name: slug(title), title: title, what: what, by: by, version: "1",
              made: String(fields.made || new Date().toISOString().slice(0, 10)), files: {} };
    if (fields.stamp) {   // where its art was cut from: {sheet, n, of, cut}, all strings
      var st = fields.stamp;
      if (!/^[0-9a-f]{64}$/.test(st.sheet) || !/^[1-9]\d{0,3}$/.test(st.n) || !/^[1-9]\d{0,3}$/.test(st.of) || +st.n > +st.of || !/^\d+,\d+,\d+,\d+$/.test(st.cut))
        throw new Error("not a stamp");
      c.stamp = { sheet: st.sheet, n: st.n, of: st.of, cut: st.cut };
    }
    paths.forEach(function (p) {
      if (!/^[A-Za-z0-9._-]+(\/[A-Za-z0-9._@-]+)*$/.test(p) || p.indexOf("..") >= 0) throw new Error("not a file name: " + p);
      c.files[p] = hex(sha256(files[p]));
    });
    var seed = madeSeed(c);
    c.seed = String(seed); c.chant = chantOf(seed).join(" "); c.seed_aliases = []; c.verified = false;
    return c;
  }

  // ── links ────────────────────────────────────────────────────────────────────────────────────
  var B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
  function b64url(bytes) {
    var out = "";
    for (var i = 0; i < bytes.length; i += 3) {
      var n = (bytes[i] << 16) | ((bytes[i + 1] || 0) << 8) | (bytes[i + 2] || 0), k = Math.min(3, bytes.length - i);
      for (var j = 0; j <= k; j++) out += B64[(n >> (18 - 6 * j)) & 63];
    }
    return out;
  }
  function unb64url(t) {
    if (!/^[A-Za-z0-9_-]*$/.test(t) || t.length % 4 === 1) throw new Error("not base64url");
    var out = new Uint8Array(Math.floor(t.length * 3 / 4)), o = 0, n = 0, bits = 0;
    for (var i = 0; i < t.length; i++) {
      n = (n << 6) | B64.indexOf(t[i]); bits += 6;
      if (bits >= 8) { bits -= 8; out[o++] = (n >> bits) & 255; }
    }
    return out;
  }
  // A link may name a face (CARDS.md §8) after the chant. A reader that doesn't know faces shows the card plainly.
  function publicLink(seed, catalog, face) {
    var w = chantOf(seed).join("-") + (face ? "/" + face : "");
    return catalog ? PAGE + "#t/" + catalog + "/" + w : PAGE + "#p/" + w;
  }
  var FACE_ID = /^[a-z0-9]+(-[a-z0-9]+)*$/;
  function faceOf(x) { if (x === undefined) return null; if (!FACE_ID.test(x)) throw new Error("not a face name: " + x); return x; }
  // -> {kind: "public"|"team"|"sealed", ...}. Takes a full link or its fragment; old s.html links too.
  function parseLink(link) {
    var at = link.indexOf("#"), page = at < 0 ? "" : link.slice(0, at), frag = at < 0 ? link : link.slice(at + 1);
    if (/s\.html$/.test(page) || /^(\d+|stack=.+|chant=.+)$/.test(frag)) {
      if (/^\d+$/.test(frag)) return { kind: "public", seed: BigInt(frag), legacy: true };
      if (frag.indexOf("chant=") === 0) return { kind: "public", seed: seedOf(decodeURIComponent(frag.slice(6))), legacy: true };
      if (frag.indexOf("stack=") === 0) return { kind: "public", stack: decodeURIComponent(frag.slice(6)), legacy: true };
    }
    var slash = frag.indexOf("/"), head = frag.slice(0, slash), rest = frag.slice(slash + 1), p = rest.split("/");
    if (slash > 0 && head === "p" && p.length <= 2) return { kind: "public", seed: seedOf(p[0]), face: faceOf(p[1]) };
    if (slash > 0 && head === "t" && (p.length === 3 || p.length === 4)) return { kind: "team", catalog: p[0] + "/" + p[1], seed: seedOf(p[2]), face: faceOf(p[3]) };
    if (slash > 0 && head === "s" && p.length >= 3) {
      var lock = unb64url(p[1]);
      if (lock.length !== 76) throw new Error("this sealed card's lock is damaged");
      return { kind: "sealed", chant: readChant(p[0]), lock: lock, title: decodeURIComponent(p.slice(2).join("/")) };
    }
    throw new Error("not a RAR card link");
  }

  // ── proof ────────────────────────────────────────────────────────────────────────────────────
  function subtle() { var c = (typeof crypto !== "undefined" && crypto.subtle) ? crypto : null;
    if (!c) throw new Error("this browser can't check fingerprints (no WebCrypto)"); return c.subtle; }
  // A public card is proven only if the words decode to its seed (or an alias) AND every file matches.
  // fetchBytes(path) -> Promise<ArrayBuffer|Uint8Array>. onFile(done, total) is optional.
  function provePublic(card, said, fetchBytes, onFile) {
    var seed;
    try { seed = seedOf(said); } catch (e) { return Promise.resolve({ ok: false, why: e.message }); }
    var ids = [card.seed].concat(card.seed_aliases || []).map(function (x) { return BigInt(x); });
    if (!ids.some(function (x) { return x === seed; })) return Promise.resolve({ ok: false, why: "those words are a different card" });
    if (card.kind === "made" && madeSeed(card) !== BigInt(card.seed)) return Promise.resolve({ ok: false, why: "this card's record was changed after it was made" });
    var paths = Object.keys(card.files || {}), done = 0;
    if (!paths.length) return Promise.resolve({ ok: false, why: "this card lists no files to check" });
    return Promise.all(paths.map(function (p) {
      return Promise.resolve(fetchBytes(p)).then(function (b) { return subtle().digest("SHA-256", b); }).then(function (h) {
        if (onFile) onFile(++done, paths.length);
        return hex(new Uint8Array(h)) === card.files[p] ? null : p;
      }, function () { return p; });
    })).then(function (bad) {
      bad = bad.filter(Boolean);
      return bad.length ? { ok: false, why: "doesn't match RAR's fingerprint: " + bad.join(", "), bad: bad }
                        : { ok: true, files: paths.length };
    });
  }
  // A sealed card is proven only if the chant unlocks its lock. -> Promise<Uint8Array(32)>, or rejects.
  function unlock(lock, said, onProgress) {
    var words;
    try { words = readChant(said); } catch (e) { return Promise.reject(e); }
    return deriveAsync(utf8(words.join(" ")), lock.slice(0, 16), SCRYPT_N, SCRYPT_R, SCRYPT_P, 32, onProgress).then(null, function (e) {
      throw e instanceof RangeError ? new Error("not enough memory on this device to check") : e;
    }).then(function (key) { return subtle().importKey("raw", key, "AES-GCM", false, ["decrypt"]); }).then(function (k) {
      return subtle().decrypt({ name: "AES-GCM", iv: lock.slice(16, 28), additionalData: utf8("rar/2 lock") }, k, lock.slice(28));
    }).then(function (raw) { return new Uint8Array(raw); }, function () { throw new Error("these seven words don't open this card"); });
  }

  // ── rapp-html/1 helpers, for exporting a card as an offline cartridge (CARDS.md §7) ───────────────────
  // canonical(): RFC 8785 JCS for the values a card holds (strings, booleans, null, arrays, objects; no numbers).
  function canonical(v) {
    if (v === null || typeof v === "boolean" || typeof v === "string") return JSON.stringify(v);
    if (Array.isArray(v)) return "[" + v.map(canonical).join(",") + "]";
    if (typeof v === "object") return "{" + Object.keys(v).sort().map(function (k) { return JSON.stringify(k) + ":" + canonical(v[k]); }).join(",") + "}";
    throw new Error("a card holds no numbers: carry them as strings");
  }
  function b64(bytes) {   // RFC 4648 §4, padded, one line
    var s = b64url(bytes).replace(/-/g, "+").replace(/_/g, "/");
    while (s.length % 4) s += "=";
    return s;
  }
  function hb(octets) {   // rapp/1 Hb("rapp/1:egg", octets): SHA-256 over the tag, a line feed, then the octets
    var tag = utf8("rapp/1:egg\n"), all = new Uint8Array(tag.length + octets.length);
    all.set(tag); all.set(octets, tag.length);
    return hex(sha256(all));
  }

  // The cartridge (CARDS.md §7): byte for byte what rar_card.cartridge() makes. A pure function, so it is tested
  // against the Python reference. The rapp-html/1 tags and marks are assembled from pieces, because a page that
  // carries this code must not hold them outside its region, and "</" + "script>" would end the script.
  var SC = "<" + "script", ESC = "</" + "script>";
  var T = { manifest: SC + ' type="application/json" id="rapp-html-' + 'manifest">',
            orientation: SC + ' type="text/plain" id="rapp-html-' + 'orientation">',
            file: SC + ' type="application/octet-stream" id="rapp-html-' + 'file-',
            begin: "<" + "!--rapp-html/1 in-place: begin--" + ">", end: "<" + "!--rapp-html/1 in-place: end--" + ">" };
  var MEDIA = { ".py": "text/x-python", ".md": "text/markdown", ".json": "application/json", ".agentcard": "application/json",
    ".txt": "text/plain", ".html": "text/html", ".csv": "text/csv", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".gif": "image/gif", ".webp": "image/webp", ".svg": "image/svg+xml", ".mp4": "video/mp4", ".webm": "video/webm",
    ".mov": "video/quicktime", ".mp3": "audio/mpeg", ".wav": "audio/wav", ".m4a": "audio/mp4", ".ogg": "audio/ogg" };
  var CARTRIDGE_UNUSED = ["kody-w.github.io", "raw.githubusercontent.com"];
  function mediaType(path) { var d = path.lastIndexOf("."); return MEDIA[d >= 0 ? path.slice(d) : ""] || "application/octet-stream"; }
  function byUtf8(a, b) { var x = utf8(a), y = utf8(b); for (var i = 0; i < x.length && i < y.length; i++) if (x[i] !== y[i]) return x[i] - y[i]; return x.length - y.length; }
  function dataJson(v) { return canonical(v).replace(/</g, "\\u003c"); }
  // pageText: the card page's own source. files: {catalog path: Uint8Array}. orientation: rapp-html/1's fixed text.
  // face: the bytes of one face file (api/v1/faces/<pack>/<card>.json), or nothing: the card travels with its art.
  // The card as plain HTML, readable with no script (rar_card.card_text, CARDS.md §7.2).
  function textEsc(t) { return t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function textPaths(card) {
    return Object.keys(card.files).filter(function (p) { return /\.(py|md)$/.test(p); })
      .sort(function (a, b) { var x = hex(utf8(a)), y = hex(utf8(b)); return x < y ? -1 : x > y ? 1 : 0; });
  }
  // The pictures a made card shows in its text: the fingerprinted files themselves (rar_card.card_pictures, the same).
  var PICTURES = { png: "image/png", jpg: "image/jpeg", jpeg: "image/jpeg", webp: "image/webp" }, PICTURE_MAX = 400000;
  function cardPictures(card, files) {
    if (card.kind !== "made") return [];
    return Object.keys(card.files).filter(function (p) { var m = /\.([^.]*)$/.exec(p); return m && Object.prototype.hasOwnProperty.call(PICTURES, m[1]) && files[p].length <= PICTURE_MAX; })
      .sort(function (a, b) { var x = hex(utf8(a)), y = hex(utf8(b)); return x < y ? -1 : x > y ? 1 : 0; })
      .map(function (p) {
        return "<" + 'img data-file="' + textEsc(p) + '" data-sha256="' + card.files[p] + '" alt="' + textEsc(p) + '" src="data:' +
          PICTURES[/\.([^.]*)$/.exec(p)[1]] + ";base64," + b64(files[p]) + '">';
      });
  }
  function cardText(card, files, f) {
    var out = ["<" + 'section id="rar-card-text" aria-label="This card as text">', "<h2>" + textEsc(card.title) + "</h2>"].concat(cardPictures(card, files), [
               '<pre class="robot">' + textEsc(asciiRobot(card.name || card.title).map(function (l) { return l.replace(/\s+$/, ""); }).join("\n")) + "</pre>",
               "<pre>" + textEsc(asciiCard(card, f)) + "</pre>",
               "<p>Below is every file this card carries that reads as text, exactly as it runs. Each one is checked against " +
               "the card's own sha256 fingerprint, and a card file whose text and code differ is refused.</p>"]);
    textPaths(card).forEach(function (p) {
      out.push("<h3>" + textEsc(p) + "</h3>");
      out.push('<pre data-file="' + textEsc(p) + '" data-sha256="' + card.files[p] + '">' + textEsc(utf8dec(files[p])) + "</pre>");
    });
    return out.concat(["</section>"]).join("\n") + "\n";
  }
  // rapp_html.sites (rapp-html/1 SPEC §13.3): the sites a page names in its text. The offline card contacts none of them.
  var NAMED = /(?<![A-Za-z0-9])(?=(?:(?:https?|wss?):\\?\/\\?\/|(?:stuns?|turns?):)([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*)(:[0-9]+)?)/g;
  var NAMESPACES = ["http://www.w3.org/1998/Math/MathML", "http://www.w3.org/1999/xhtml", "http://www.w3.org/1999/xlink",
                    "http://www.w3.org/2000/svg", "http://www.w3.org/2000/xmlns/", "http://www.w3.org/XML/1998/namespace"];
  var SITE = /^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)*(?::([1-9][0-9]{0,4}))?$/;
  function pageSites(text) {
    var found = {}, m;
    NAMED.lastIndex = 0;
    while ((m = NAMED.exec(text))) {
      var at = m.index;
      NAMED.lastIndex = at + 1;
      if (NAMESPACES.some(function (plain) {
        return [plain, plain.replace(/\//g, "\\/")].some(function (name) {
          return text.substr(at, name.length) === name && !/[A-Za-z0-9\/_.-]/.test(text.charAt(at + name.length));
        });
      })) continue;
      var host = m[1].toLowerCase(), port = m[2] || "", site = host + port, ok = site.length <= 255 && SITE.exec(site);
      if (ok && (!ok[1] || +ok[1] <= 65535) && (host.indexOf(".") >= 0 || host === "localhost")) found[site] = 1;
    }
    return Object.keys(found).sort(byUtf8);
  }
  function cartridge(pageText, card, files, orientation, face, egg) {
    var online = "connect-src 'self' " + "https://raw.githubusercontent.com", at = SC + ">\n// ── card.js ──";   // in pieces: the page holds each once
    if (pageText.split(online).length !== 2 || pageText.split(at).length !== 2) throw new Error("not the RAR card page");
    var paths = Object.keys(card.files);
    if (Object.keys(files).length !== paths.length) throw new Error("the files don't match the card");
    paths.forEach(function (p) { if (!files[p] || hex(sha256(files[p])) !== card.files[p]) throw new Error("the files don't match the card's fingerprints"); });
    if (!card.title || /</.test(card.title)) throw new Error("a card title can't hold '<'");
    var fd = face ? JSON.parse(utf8dec(face)) : (files["face.json"] ? JSON.parse(utf8dec(files["face.json"])) : null);
    var page = pageText.replace(online, "connect-src 'none'").replace(at, cardText(card, files, fd) +
      SC + ' type="application/json" id="rar-card">' + dataJson(card) + ESC + "\n" +
      SC + ' type="application/json" id="rar-words">' + dataJson(WORDS) + ESC + "\n" + at);
    var fe0 = face ? JSON.parse(utf8dec(face)).egg : null;
    if (fe0 && egg) {   // this card's live face may run here: its own scripts and styles, by hash, and blob: (§8.16)
      var fh = faceCspHashes(checkCardEgg(egg, card, fe0).files["ui.html"]);
      var mm = /<meta http-equiv="Content-Security-Policy" content="([^"]*)">/.exec(page), csp = mm ? mm[1] : "", img = "img-src 'self' data:;";
      var k = /script-src ('sha256-[A-Za-z0-9+\/=]+'); style-src ('sha256-[A-Za-z0-9+\/=]+'); /.exec(csp);
      if (!k || csp.split(img).length !== 2) throw new Error("not the RAR card page");
      var csp2 = csp.replace(k[0], "script-src " + [k[1]].concat(fh[0], ["blob:"]).join(" ") + "; style-src " + [k[2]].concat(fh[1]).join(" ") + "; ")
                    .replace(img, "img-src 'self' data: blob:;");
      var at1 = mm.index + mm[0].indexOf(csp);
      page = page.slice(0, at1) + csp2 + page.slice(at1 + csp.length);
    }
    var pageBytes = utf8(page), label = { schema: "rapp-application/1.0", id: "rar_card", name: card.title, ui: "index.html" }, parts = [];
    var py = card.kind === "agent" || card.kind === "made" ? paths.filter(function (p) { return /\.py$/.test(p); }) : [];
    var fe = face ? JSON.parse(utf8dec(face)).egg : null;
    var pyNames = py.map(function (p) { return p.split("/").pop(); });
    if (pyNames.some(function (n, i) { return pyNames.indexOf(n) !== i; })) throw new Error("two of its agent files have the same name");
    if (py.length === 1) label.agent = pyNames[0];
    py.slice().sort(function (a, b) { return a < b ? -1 : a > b ? 1 : 0; }).forEach(function (p) {   // each agent, its own `agent` part
      var one = {}; one[p.split("/").pop()] = files[p]; parts.push(["agent", card.title, one]);
    });
    if (files["SKILL.md"]) parts.push(["skill", card.title, { "SKILL.md": files["SKILL.md"] }]);   // a card's skill
    if (fe) {   // the card's egg (§8.14) rides beside its agent
      if (!egg) throw new Error("this face pins an egg: bring it");
      checkCardEgg(egg, card, fe);
      var eg = {}; eg[fe.file.split("/").pop()] = egg; parts.push(["egg", card.title, eg]);
    } else if (egg) throw new Error("this face pins no egg");
    var app = {};
    app["rar_card/manifest.json"] = utf8(canonical(label));
    var unused = CARTRIDGE_UNUSED.slice(); pageSites(page).forEach(function (x) { if (unused.indexOf(x) < 0) unused.push(x); });
    app["page.json"] = utf8(canonical({ hash: hb(pageBytes), network: [], peers: false, unused: unused.sort(byUtf8) }));   // every site it names: never contacted
    paths.forEach(function (p) { app["rar_card/files/" + p] = files[p]; });
    if (face && !(files["face.json"] && hex(sha256(files["face.json"])) === hex(sha256(face)))) app["rar_card/face.json"] = face;   // a made card's face is already one of its files
    parts.unshift(["application", card.title, app]);
    var orient = {}; orient["orientation.txt"] = orientation;
    parts.push(["orientation", "For an AI reading this file", orient]);
    var entries = [], blocks = [];
    parts.forEach(function (part, pi) {
      var rows = Object.keys(part[2]).sort(byUtf8).map(function (path, fi) {
        blocks.push(T.file + pi + "-" + fi + '">' + b64(part[2][path]) + ESC);
        return { path: path, hash: hb(part[2][path]), media_type: mediaType(path), encoding: "base64" };
      });
      entries.push({ kind: part[0], name: part[1], files: rows });
    });
    var otext = ""; for (var i = 0; i < orientation.length; i++) otext += String.fromCharCode(orientation[i]);   // ASCII by rule
    var region = [T.begin, T.orientation + otext + ESC, T.manifest + canonical({ schema: "rapp-html/1", title: card.title, parts: entries }) + ESC]
      .concat(blocks, [T.end]).join("\n");
    var cut = page.lastIndexOf("</body>");
    return page.slice(0, cut) + region + page.slice(cut);
  }
  // Whether a cartridge is read to its end: every file its manifest names is there, and something after the last one.
  function allHere(doc) {
    var m = doc.getElementById("rapp-html-" + "manifest"), man;
    try { man = JSON.parse(m.textContent); } catch (e) { return false; }
    var last = null, all = man.parts.every(function (part, pi) {
      return part.files.every(function (f, fi) { last = doc.getElementById("rapp-html-file-" + pi + "-" + fi); return !!last; });
    });
    return all && !!last && !!last.nextSibling;
  }
  // In a cartridge: the files it carries, each checked against the manifest's fingerprint. {path: Uint8Array};
  // its face, if it carries one, is under the key "" + "rar_card/face.json" in carried.face.
  function carried(doc) {
    var m = doc.getElementById("rapp-html-" + "manifest");
    if (!m) return null;
    var man = JSON.parse(m.textContent), out = {}, face = null;
    man.parts.forEach(function (part, pi) {
      if (part.kind === "egg") {   // the card's egg: checked against this file's manifest, then kept by its rapp/1 address
        part.files.forEach(function (f, fi) {
          var et = doc.getElementById("rapp-html-file-" + pi + "-" + fi).textContent;   // a card's egg's ceiling, before it's decoded or read
          if (et.length > Math.ceil(EGG_MAX / 3) * 4 + 4) throw new Error("a card's egg is at most " + EGG_MAX + " bytes");
          var eb = unb64url(et.replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_"));
          if (eb.length > EGG_MAX) throw new Error("a card's egg is at most " + EGG_MAX + " bytes");
          if (hb(eb) !== f.hash) throw new Error(f.path + " doesn't match this file's own manifest");
          CARRIED_EGGS[readEgg(eb).eggHash] = eb;
        });
        return;
      }
      if (part.kind !== "application") return;
      part.files.forEach(function (f, fi) {
        if (f.path === "rar_card/proofs.json") {   // signed proofs ride with the card (§8.11); each is checked before it shows
          var pb = unb64url(doc.getElementById("rapp-html-file-" + pi + "-" + fi).textContent.replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_"));
          if (hb(pb) !== f.hash) throw new Error(f.path + " doesn't match this file's own manifest");
          JSON.parse(new TextDecoder().decode(pb)).forEach(addProof);
          return;
        }
        if (f.path !== "rar_card/face.json" && f.path.indexOf("rar_card/files/") !== 0) return;
        var el = doc.getElementById("rapp-html-file-" + pi + "-" + fi), bytes = unb64url(el.textContent.replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_"));
        if (hb(bytes) !== f.hash) throw new Error(f.path + " doesn't match this file's own manifest");
        if (f.path === "rar_card/face.json") face = bytes; else out[f.path.slice("rar_card/files/".length)] = bytes;
      });
    });
    return { files: out, face: face || out["face.json"] || null };
  }

  // ── QR code (ISO/IEC 18004), byte mode, drawn on this device ──────────────────────────────────────────
  // A card's link (and a sealed card's key) never goes to a QR service. Checked module for module against
  // the Python qrcode library in tests/test_rar_card.py.
  var QR_ECC = { L: [7,10,15,20,26,18,20,24,30,18,20,24,26,30,22,24,28,30,28,28,28,28,30,30,26,28,30,30,30,30,30,30,30,30,30,30,30,30,30,30],
                 M: [10,16,26,18,24,16,18,22,22,26,30,22,22,24,24,28,28,26,26,26,26,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28],
                 Q: [13,22,18,26,18,24,18,22,20,24,28,26,24,20,30,24,28,28,26,30,28,30,30,30,30,28,30,30,30,30,30,30,30,30,30,30,30,30,30,30],
                 H: [17,28,22,16,22,28,26,26,24,28,24,28,22,24,24,30,28,28,26,28,30,24,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30] };
  var QR_BLOCKS = { L: [1,1,1,1,1,2,2,2,2,4,4,4,4,4,6,6,6,6,7,8,8,9,9,10,12,12,12,13,14,15,16,17,18,19,19,20,21,22,24,25],
                    M: [1,1,1,2,2,4,4,4,5,5,5,8,9,9,10,10,11,13,14,16,17,17,18,20,21,23,25,26,28,29,31,33,35,37,38,40,43,45,47,49],
                    Q: [1,1,2,2,4,4,6,6,8,8,8,10,12,16,12,17,16,18,21,20,23,23,25,27,29,34,34,35,38,40,43,45,48,51,53,56,59,62,65,68],
                    H: [1,1,2,4,4,4,5,6,8,8,11,11,16,16,18,16,19,21,25,25,25,34,30,32,35,37,40,42,45,48,51,54,57,60,63,66,70,74,77,81] };
  var QR_FORMAT = { L: 1, M: 0, Q: 3, H: 2 };
  function qrRawModules(v) {
    var n = (16 * v + 128) * v + 64;
    if (v >= 2) { var a = Math.floor(v / 7) + 2; n -= (25 * a - 10) * a - 55; if (v >= 7) n -= 36; }
    return n;
  }
  function qrDataCodewords(v, ecl) { return Math.floor(qrRawModules(v) / 8) - QR_ECC[ecl][v - 1] * QR_BLOCKS[ecl][v - 1]; }
  function rsMul(x, y) { var z = 0; for (var i = 7; i >= 0; i--) { z = (z << 1) ^ ((z >>> 7) * 0x11D); z ^= ((y >>> i) & 1) * x; } return z & 255; }
  function rsDivisor(deg) {
    var r = []; for (var i = 0; i < deg - 1; i++) r.push(0); r.push(1);
    var root = 1;
    for (i = 0; i < deg; i++) {
      for (var j = 0; j < r.length; j++) { r[j] = rsMul(r[j], root); if (j + 1 < r.length) r[j] ^= r[j + 1]; }
      root = rsMul(root, 2);
    }
    return r;
  }
  function rsRemainder(data, div) {
    var r = div.map(function () { return 0; });
    data.forEach(function (b) {
      var f = b ^ r.shift(); r.push(0);
      div.forEach(function (c, i) { r[i] ^= rsMul(c, f); });
    });
    return r;
  }
  function qrAlign(v) {
    if (v === 1) return [];
    var num = Math.floor(v / 7) + 2, step = (v === 32) ? 26 : Math.ceil((v * 4 + 4) / (num * 2 - 2)) * 2, out = [6];
    for (var pos = v * 4 + 10; out.length < num; pos -= step) out.splice(1, 0, pos);
    return out;
  }
  // -> {size, dark(x, y)}. ecl: "L" | "M" | "Q" | "H"; mask: 0-7, or omit to pick the best.
  function qr(text, ecl, mask) {
    ecl = ecl || "M";
    var data = utf8(text), v, cap;
    for (v = 1; v <= 40; v++) { cap = qrDataCodewords(v, ecl) * 8; if (4 + (v < 10 ? 8 : 16) + data.length * 8 <= cap) break; }
    if (v > 40) throw new Error("too long for a QR code");
    var bits = [];
    function put(val, n) { for (var i = n - 1; i >= 0; i--) bits.push((val >>> i) & 1); }
    put(4, 4); put(data.length, v < 10 ? 8 : 16); for (var i = 0; i < data.length; i++) put(data[i], 8);
    put(0, Math.min(4, cap - bits.length)); put(0, (8 - bits.length % 8) % 8);
    for (var pad = 0xEC; bits.length < cap; pad ^= 0xEC ^ 0x11) put(pad, 8);
    var bytes = []; for (i = 0; i < bits.length; i += 8) { var b = 0; for (var k = 0; k < 8; k++) b = (b << 1) | bits[i + k]; bytes.push(b); }
    // blocks, error correction, interleave
    var nb = QR_BLOCKS[ecl][v - 1], ecLen = QR_ECC[ecl][v - 1], raw = Math.floor(qrRawModules(v) / 8);
    var nShort = nb - raw % nb, shortLen = Math.floor(raw / nb), div = rsDivisor(ecLen), blocks = [];
    for (i = 0, k = 0; i < nb; i++) {
      var d = bytes.slice(k, k + shortLen - ecLen + (i < nShort ? 0 : 1)); k += d.length;
      var e = rsRemainder(d, div); if (i < nShort) d.push(-1);   // a placeholder keeps the columns aligned
      blocks.push(d.concat(e));
    }
    var words = [];
    for (i = 0; i < blocks[0].length; i++) blocks.forEach(function (bl, j) { if (i !== shortLen - ecLen || j >= nShort) words.push(bl[i]); });
    // the grid
    var size = v * 4 + 17, mod = [], fn = [];
    for (i = 0; i < size; i++) { mod.push(new Array(size).fill(false)); fn.push(new Array(size).fill(false)); }
    function set(x, y, dark) { mod[y][x] = dark; fn[y][x] = true; }
    for (i = 0; i < size; i++) { set(6, i, i % 2 === 0); set(i, 6, i % 2 === 0); }
    [[3, 3], [size - 4, 3], [3, size - 4]].forEach(function (c) {
      for (var dy = -4; dy <= 4; dy++) for (var dx = -4; dx <= 4; dx++) {
        var dist = Math.max(Math.abs(dx), Math.abs(dy)), x = c[0] + dx, y = c[1] + dy;
        if (x >= 0 && x < size && y >= 0 && y < size) set(x, y, dist !== 2 && dist !== 4);
      }
    });
    var al = qrAlign(v);
    al.forEach(function (ax, ii) { al.forEach(function (ay, jj) {
      if ((ii === 0 && jj === 0) || (ii === 0 && jj === al.length - 1) || (ii === al.length - 1 && jj === 0)) return;
      for (var dy = -2; dy <= 2; dy++) for (var dx = -2; dx <= 2; dx++) set(ax + dx, ay + dy, Math.max(Math.abs(dx), Math.abs(dy)) !== 1);
    }); });
    function drawFormat(m) {
      var data5 = QR_FORMAT[ecl] << 3 | m, rem = data5;
      for (var i = 0; i < 10; i++) rem = (rem << 1) ^ ((rem >>> 9) * 0x537);
      var f = (data5 << 10 | rem) ^ 0x5412;
      function bit(i) { return ((f >>> i) & 1) !== 0; }
      for (i = 0; i <= 5; i++) set(8, i, bit(i));
      set(8, 7, bit(6)); set(8, 8, bit(7)); set(7, 8, bit(8));
      for (i = 9; i < 15; i++) set(14 - i, 8, bit(i));
      for (i = 0; i < 8; i++) set(size - 1 - i, 8, bit(i));
      for (i = 8; i < 15; i++) set(8, size - 15 + i, bit(i));
      set(8, size - 8, true);
    }
    drawFormat(0);
    if (v >= 7) {
      var rem = v; for (i = 0; i < 12; i++) rem = (rem << 1) ^ ((rem >>> 11) * 0x1F25);
      var vb = v << 12 | rem;
      for (i = 0; i < 18; i++) { var dk = ((vb >>> i) & 1) !== 0, a = size - 11 + i % 3, bb = Math.floor(i / 3); set(a, bb, dk); set(bb, a, dk); }
    }
    // data, in the zigzag
    var bi = 0, total = words.length * 8;
    for (var right = size - 1; right >= 1; right -= 2) {
      if (right === 6) right = 5;
      for (var vert = 0; vert < size; vert++) for (var j = 0; j < 2; j++) {
        var x = right - j, up = ((right + 1) & 2) === 0, y = up ? size - 1 - vert : vert;
        if (!fn[y][x] && bi < total) { mod[y][x] = ((words[bi >>> 3] >>> (7 - (bi & 7))) & 1) !== 0; bi++; }
      }
    }
    function applyMask(m) {
      for (var y = 0; y < size; y++) for (var x = 0; x < size; x++) {
        if (fn[y][x]) continue;
        var inv = [(x + y) % 2 === 0, y % 2 === 0, x % 3 === 0, (x + y) % 3 === 0, (Math.floor(x / 3) + Math.floor(y / 2)) % 2 === 0,
                   x * y % 2 + x * y % 3 === 0, (x * y % 2 + x * y % 3) % 2 === 0, ((x + y) % 2 + x * y % 3) % 2 === 0][m];
        if (inv) mod[y][x] = !mod[y][x];
      }
    }
    function penalty() {   // the standard's four rules, enough to pick a good mask
      var p = 0, dark = 0, x, y;
      for (y = 0; y < size; y++) for (x = 0; x < size; x++) {
        if (mod[y][x]) dark++;
        if (x < size - 1 && y < size - 1 && mod[y][x] === mod[y][x + 1] && mod[y][x] === mod[y + 1][x] && mod[y][x] === mod[y + 1][x + 1]) p += 3;
      }
      for (var pass = 0; pass < 2; pass++) for (y = 0; y < size; y++) {
        var run = 1, line = [];
        for (x = 0; x < size; x++) line.push(pass ? mod[x][y] : mod[y][x]);
        for (x = 1; x <= size; x++) {
          if (x < size && line[x] === line[x - 1]) run++; else { if (run >= 5) p += run - 2; run = 1; }
        }
        var s = line.map(function (q) { return q ? "1" : "0"; }).join("");
        p += 40 * ((s.match(/(?=10111010000|00001011101)/g) || []).length);
      }
      return p + Math.floor(Math.abs(dark * 20 - size * size * 10) / (size * size)) * 10;
    }
    if (mask === undefined || mask < 0) {
      var best = 0, bestP = Infinity;
      for (var m = 0; m < 8; m++) { applyMask(m); drawFormat(m); var pp = penalty(); if (pp < bestP) { bestP = pp; best = m; } applyMask(m); }
      mask = best;
    }
    applyMask(mask); drawFormat(mask);
    return { size: size, mask: mask, version: v, dark: function (x, y) { return mod[y][x]; } };
  }
  // An SVG of a QR code (quiet zone included) as text, for an <img src="data:image/svg+xml,...">.
  function qrSvg(text, dark, light) {
    var q = qr(text, "M"), d = "";
    for (var y = 0; y < q.size; y++) for (var x = 0; x < q.size; x++) if (q.dark(x, y)) d += "M" + (x + 4) + "," + (y + 4) + "h1v1h-1z";
    var n = q.size + 8;
    return "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 " + n + " " + n + "' shape-rendering='crispEdges'>" +
      "<rect width='" + n + "' height='" + n + "' fill='" + (light || "#fff") + "'/><path d='" + d + "' fill='" + (dark || "#000") + "'/></svg>";
  }


  // ── Faces, drawn (CARDS.md §8). This page draws the card's real title, the QR (made here, to this card) and
  // everything around the card; a face only dresses it. Art is shown only as an <img>.
  var FRAMES = { plain: 1, gilt: 1, holo: 1, ink: 1, full: 1 }, FOILS = { none: 1, holo: 1, shimmer: 1 }, HEX = /^#[0-9a-fA-F]{6}$/;
  var SVG_BANNED = /<script|<foreignObject|<iframe|<object|<embed|\bon[a-z]+\s*=|(?:href|src)\s*=\s*["']?\s*(?!#)[a-z]+:|url\(\s*["']?\s*(?!#)[a-z]+:|@import/i;
  function esc(s) { return String(s).replace(/[&<>"']/g, function (ch) { return "&#" + ch.charCodeAt(0) + ";"; }); }
  function str(v) { return typeof v === "string" ? v : ""; }
  function cardId(c) { return c.kind + "__" + c.name.replace(/^@/, "").replace(/\//g, "__"); }
  function artUrl(art) {
    if (!art || typeof art !== "object") return null;
    if (typeof art.svg === "string") return /^\s*<svg/.test(art.svg) && !SVG_BANNED.test(art.svg) ? "data:image/svg+xml;base64," + b64(utf8(art.svg)) : null;
    var k = ["png", "jpeg", "webp"].filter(function (t) { return typeof art[t] === "string" && /^[A-Za-z0-9+\/=]+$/.test(art[t]); })[0];
    return k ? "data:image/" + k + ";base64," + art[k] : null;
  }

  // ── Hologram art: every card's front picture is the store's hologram (store.html genCreativeArt, copied as is:
  // category colours, a seeded glow frame and the semantic glyphs for what the agent does). Same name, same picture,
  // in the store and on the card. Nothing is fetched; it only changes how a card looks.
  var holoArt = (function () {
const CAT_COLORS = {
  core: { border: '#ffd700', bg: '#2a2000', primary: '#ffd700' },
  integrations: { border: '#42a5f5', bg: '#0a1a2e', primary: '#42a5f5' },
  productivity: { border: '#4caf50', bg: '#0a1e0a', primary: '#4caf50' },
  devtools: { border: '#f44336', bg: '#2a0a0a', primary: '#f44336' },
  pipeline: { border: '#ab47bc', bg: '#1a0a2e', primary: '#ab47bc' },
  general: { border: '#78909c', bg: '#1a1a1a', primary: '#90a4ae' },
};

function getCatColor(cat) {
  return CAT_COLORS[cat] || CAT_COLORS.general;
}
function seedHash(str) {
  let h = 0;
  for (let i = 0; i < str.length; i++) h = ((h << 5) - h + str.charCodeAt(i)) | 0;
  return h >>> 0; // unsigned 32-bit
}
function mulberry32(seed) {
  let s = seed | 0;
  return function() {
    s = (s + 0x6D2B79F5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
// Get the art config for an agent — merges manifest card_art with defaults
function getArtConfig(agent) {
  const ca = (agent.card_art || agent.__card_art) || {};
  const cc = getCatColor(agent.category);
  const seedStr = ca.seed != null ? String(ca.seed) : agent.name;
  const rng = mulberry32(seedHash(seedStr));
  return {
    rng,
    seed: seedStr,
    primary: ca.primary || cc.primary,
    bg: ca.bg || cc.bg,
    border: ca.border || cc.border,
    glyphs: ca.glyphs || null,           // array of glyph names to force
    positions: ca.positions || null,      // array of [x,y] to force glyph positions
    background: ca.background || null,    // 'dots' | 'scanlines' | 'corners' | 'none'
    opacity: ca.opacity != null ? ca.opacity : 1.0,
    scale: ca.scale != null ? ca.scale : 1.0,
    svg: ca.svg || null,                  // raw SVG string to inject
    flowLines: ca.flow_lines !== false,   // connecting lines between glyphs (default true)
    accentDots: ca.accent_dots !== false,  // accent dots (default true)
  };
}
const SEMANTIC_GLYPHS = {
  // Data/Storage
  database: (p, x, y) => `<ellipse cx="${x}" cy="${y-8}" rx="16" ry="6" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.5"/><path d="M${x-16},${y-8} v16 a16,6 0 0,0 32,0 v-16" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><ellipse cx="${x}" cy="${y+8}" rx="16" ry="6" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.3"/>`,
  memory: (p, x, y) => `<ellipse cx="${x}" cy="${y}" rx="18" ry="14" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/><path d="M${x-8},${y+2} Q${x-4},${y-10} ${x},${y-2} T${x+8},${y+2}" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.5"/><circle cx="${x}" cy="${y}" r="3" fill="${p}" opacity="0.3"/>`,
  // People/Communication
  person: (p, x, y) => `<circle cx="${x}" cy="${y-8}" r="5" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><path d="M${x-10},${y+8} Q${x-10},${y-2} ${x},${y-2} Q${x+10},${y-2} ${x+10},${y+8}" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/>`,
  email: (p, x, y) => `<rect x="${x-14}" y="${y-8}" width="28" height="18" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><polyline points="${x-14},${y-8} ${x},${y+2} ${x+14},${y-8}" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/>`,
  // Connectivity/API
  api: (p, x, y) => `<circle cx="${x-12}" cy="${y}" r="6" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><circle cx="${x+12}" cy="${y}" r="6" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><line x1="${x-6}" y1="${y}" x2="${x+6}" y2="${y}" stroke="${p}" stroke-width="2" opacity="0.5"/><circle cx="${x-12}" cy="${y}" r="2" fill="${p}" opacity="0.3"/><circle cx="${x+12}" cy="${y}" r="2" fill="${p}" opacity="0.3"/>`,
  cloud: (p, x, y) => `<path d="M${x-12},${y+4} a8,8 0 0,1 4,-12 a10,10 0 0,1 16,0 a8,8 0 0,1 4,12 Z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/>`,
  // Tools/Build
  gear: (p, x, y) => `<circle cx="${x}" cy="${y}" r="8" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><circle cx="${x}" cy="${y}" r="3" fill="${p}" opacity="0.25"/>${[0,60,120,180,240,300].map(a=>{const r=Math.PI*a/180;return`<line x1="${x+8*Math.cos(r)}" y1="${y+8*Math.sin(r)}" x2="${x+12*Math.cos(r)}" y2="${y+12*Math.sin(r)}" stroke="${p}" stroke-width="2.5" stroke-linecap="round" opacity="0.35"/>`}).join('')}`,
  code: (p, x, y) => `<text x="${x-10}" y="${y+4}" fill="${p}" font-size="14" font-family="monospace" opacity="0.45">&lt;/&gt;</text>`,
  wrench: (p, x, y) => `<path d="M${x-6},${y+8} L${x+4},${y-2} L${x+8},${y+2} L${x-2},${y+12} Z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><circle cx="${x+6}" cy="${y-6}" r="6" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.3"/>`,
  // Flow/Pipeline
  pipeline: (p, x, y) => `<rect x="${x-20}" y="${y-4}" width="12" height="8" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/><rect x="${x-3}" y="${y-4}" width="12" height="8" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><rect x="${x+14}" y="${y-4}" width="12" height="8" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/><line x1="${x-8}" y1="${y}" x2="${x-3}" y2="${y}" stroke="${p}" stroke-width="1" opacity="0.3"/><line x1="${x+9}" y1="${y}" x2="${x+14}" y2="${y}" stroke="${p}" stroke-width="1" opacity="0.3"/>`,
  arrow: (p, x, y) => `<line x1="${x-14}" y1="${y}" x2="${x+10}" y2="${y}" stroke="${p}" stroke-width="1.5" opacity="0.4"/><polyline points="${x+6},${y-4} ${x+14},${y} ${x+6},${y+4}" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/>`,
  // Domain specific
  chart: (p, x, y) => `<polyline points="${x-14},${y+8} ${x-8},${y-2} ${x-2},${y+4} ${x+4},${y-8} ${x+14},${y-4}" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><line x1="${x-16}" y1="${y+10}" x2="${x+16}" y2="${y+10}" stroke="${p}" stroke-width="1" opacity="0.2"/>`,
  shield: (p, x, y) => `<path d="M${x},${y-12} L${x+14},${y-6} L${x+12},${y+6} L${x},${y+14} L${x-12},${y+6} L${x-14},${y-6} Z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><polyline points="${x-4},${y+2} ${x-1},${y+5} ${x+6},${y-4}" fill="none" stroke="${p}" stroke-width="2" opacity="0.35"/>`,
  heart: (p, x, y) => `<path d="M${x},${y+8} C${x-16},${y-4} ${x-8},${y-14} ${x},${y-4} C${x+8},${y-14} ${x+16},${y-4} ${x},${y+8} Z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/>`,
  money: (p, x, y) => `<circle cx="${x}" cy="${y}" r="12" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/><text x="${x-4}" y="${y+5}" fill="${p}" font-size="14" font-weight="700" opacity="0.4">$</text>`,
  factory: (p, x, y) => `<rect x="${x-16}" y="${y-2}" width="32" height="16" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/><rect x="${x-12}" y="${y-10}" width="6" height="8" fill="none" stroke="${p}" stroke-width="1" opacity="0.3"/><rect x="${x-2}" y="${y-10}" width="6" height="8" fill="none" stroke="${p}" stroke-width="1" opacity="0.3"/><rect x="${x+8}" y="${y-10}" width="6" height="8" fill="none" stroke="${p}" stroke-width="1" opacity="0.3"/>`,
  lightning: (p, x, y) => `<polyline points="${x-2},${y-14} ${x-6},${y} ${x+2},${y} ${x-2},${y+14}" fill="none" stroke="${p}" stroke-width="2" stroke-linejoin="round" opacity="0.5"/>`,
  building: (p, x, y) => `<rect x="${x-10}" y="${y-14}" width="20" height="28" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/>${[0,1,2].map(r=>[0,1].map(c=>`<rect x="${x-6+c*8}" y="${y-10+r*8}" width="4" height="4" fill="${p}" opacity="0.2"/>`).join('')).join('')}`,
  document: (p, x, y) => `<rect x="${x-10}" y="${y-12}" width="20" height="24" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/><line x1="${x-6}" y1="${y-6}" x2="${x+6}" y2="${y-6}" stroke="${p}" stroke-width="1" opacity="0.25"/><line x1="${x-6}" y1="${y-1}" x2="${x+6}" y2="${y-1}" stroke="${p}" stroke-width="1" opacity="0.25"/><line x1="${x-6}" y1="${y+4}" x2="${x+2}" y2="${y+4}" stroke="${p}" stroke-width="1" opacity="0.25"/>`,
  brain: (p, x, y) => `<ellipse cx="${x}" cy="${y}" rx="16" ry="14" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/><path d="M${x},${y-14} v28" fill="none" stroke="${p}" stroke-width="1" opacity="0.2"/><path d="M${x-8},${y-4} Q${x-2},${y-8} ${x},${y-4} T${x+8},${y-4}" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.3"/><path d="M${x-6},${y+4} Q${x},${y} ${x+6},${y+4}" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.3"/>`,
};

// ── UI Icon Glyphs — Howard-style SVG art for UI elements (no emojis) ──
const UI_GLYPHS = {
  search: (p, x, y) => `<circle cx="${x-3}" cy="${y-3}" r="6" fill="none" stroke="${p}" stroke-width="2" opacity="0.6"/><line x1="${x+1}" y1="${y+1}" x2="${x+7}" y2="${y+7}" stroke="${p}" stroke-width="2.5" stroke-linecap="round" opacity="0.5"/>`,
  cart: (p, x, y) => `<path d="M${x-10},${y-8} l2,0 l3,14 h12 l3,-10 h-15" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.5" stroke-linejoin="round"/><circle cx="${x-3}" cy="${y+9}" r="2" fill="${p}" opacity="0.4"/><circle cx="${x+8}" cy="${y+9}" r="2" fill="${p}" opacity="0.4"/>`,
  globe: (p, x, y) => `<circle cx="${x}" cy="${y}" r="10" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><ellipse cx="${x}" cy="${y}" rx="5" ry="10" fill="none" stroke="${p}" stroke-width="1" opacity="0.3"/><line x1="${x-10}" y1="${y}" x2="${x+10}" y2="${y}" stroke="${p}" stroke-width="1" opacity="0.25"/>`,
  pencil: (p, x, y) => `<path d="M${x-6},${y+8} l10,-14 l4,3 l-10,14 z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><line x1="${x-6}" y1="${y+8}" x2="${x-3}" y2="${y+11}" stroke="${p}" stroke-width="1.5" opacity="0.35"/>`,
  trash: (p, x, y) => `<rect x="${x-7}" y="${y-3}" width="14" height="14" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><line x1="${x-9}" y1="${y-3}" x2="${x+9}" y2="${y-3}" stroke="${p}" stroke-width="1.5" opacity="0.45"/><rect x="${x-3}" y="${y-7}" width="6" height="4" rx="1" fill="none" stroke="${p}" stroke-width="1.2" opacity="0.35"/>`,
  link: (p, x, y) => `<path d="M${x-4},${y-2} l4,-4 a4,4 0 0,1 6,6 l-4,4" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><path d="M${x+4},${y+2} l-4,4 a4,4 0 0,1 -6,-6 l4,-4" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/>`,
  trophy: (p, x, y) => `<path d="M${x-6},${y-10} h12 l-2,12 h-8 z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><path d="M${x-6},${y-8} h-4 a4,4 0 0,0 4,8" fill="none" stroke="${p}" stroke-width="1.2" opacity="0.3"/><path d="M${x+6},${y-8} h4 a4,4 0 0,1 -4,8" fill="none" stroke="${p}" stroke-width="1.2" opacity="0.3"/><rect x="${x-3}" y="${y+2}" width="6" height="3" fill="none" stroke="${p}" stroke-width="1" opacity="0.35"/><line x1="${x-5}" y1="${y+5}" x2="${x+5}" y2="${y+5}" stroke="${p}" stroke-width="1.5" opacity="0.4"/>`,
  confetti: (p, x, y) => `<line x1="${x}" y1="${y-10}" x2="${x+1}" y2="${y-4}" stroke="${p}" stroke-width="2" opacity="0.5"/><line x1="${x-8}" y1="${y-6}" x2="${x-4}" y2="${y-1}" stroke="${p}" stroke-width="1.5" opacity="0.4"/><line x1="${x+8}" y1="${y-6}" x2="${x+4}" y2="${y-1}" stroke="${p}" stroke-width="1.5" opacity="0.4"/><circle cx="${x-6}" cy="${y+4}" r="1.5" fill="${p}" opacity="0.3"/><circle cx="${x+6}" cy="${y+4}" r="1.5" fill="${p}" opacity="0.3"/><circle cx="${x}" cy="${y+8}" r="1.5" fill="${p}" opacity="0.25"/>`,
  book: (p, x, y) => `<rect x="${x-10}" y="${y-10}" width="20" height="22" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><line x1="${x}" y1="${y-10}" x2="${x}" y2="${y+12}" stroke="${p}" stroke-width="1" opacity="0.25"/><line x1="${x-6}" y1="${y-4}" x2="${x-2}" y2="${y-4}" stroke="${p}" stroke-width="1" opacity="0.25"/><line x1="${x+2}" y1="${y-4}" x2="${x+6}" y2="${y-4}" stroke="${p}" stroke-width="1" opacity="0.25"/>`,
  crown: (p, x, y) => `<path d="M${x-10},${y+4} l3,-12 l5,6 l5,-8 l5,6 l3,-4 l-2,12 z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/>`,
  crystal: (p, x, y) => `<circle cx="${x}" cy="${y-2}" r="10" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><ellipse cx="${x}" cy="${y-2}" rx="10" ry="6" fill="none" stroke="${p}" stroke-width="0.8" opacity="0.25"/><path d="M${x-4},${y+8} l-3,5 h14 l-3,-5" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/>`,
  flask: (p, x, y) => `<path d="M${x-3},${y-10} v6 l-7,12 a2,2 0 0,0 2,2 h16 a2,2 0 0,0 2,-2 l-7,-12 v-6" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><line x1="${x-4}" y1="${y-10}" x2="${x+4}" y2="${y-10}" stroke="${p}" stroke-width="1.5" opacity="0.4"/><circle cx="${x-2}" cy="${y+4}" r="1.5" fill="${p}" opacity="0.3"/><circle cx="${x+2}" cy="${y+2}" r="1" fill="${p}" opacity="0.25"/>`,
  flame: (p, x, y) => `<path d="M${x},${y-12} C${x+8},${y-4} ${x+10},${y+2} ${x+6},${y+8} C${x+4},${y+12} ${x-4},${y+12} ${x-6},${y+8} C${x-10},${y+2} ${x-8},${y-4} ${x},${y-12} Z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.5"/><path d="M${x},${y-4} C${x+4},${y} ${x+4},${y+4} ${x+2},${y+8} C${x},${y+10} ${x-2},${y+8} ${x-2},${y+6} C${x-4},${y+4} ${x-4},${y} ${x},${y-4} Z" fill="none" stroke="${p}" stroke-width="1" opacity="0.3"/>`,
  speech: (p, x, y) => `<rect x="${x-12}" y="${y-10}" width="24" height="16" rx="4" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><path d="M${x-4},${y+6} l-2,6 l6,-4" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/>`,
  memo: (p, x, y) => `<rect x="${x-10}" y="${y-12}" width="20" height="24" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><line x1="${x-6}" y1="${y-6}" x2="${x+6}" y2="${y-6}" stroke="${p}" stroke-width="1" opacity="0.25"/><line x1="${x-6}" y1="${y-1}" x2="${x+6}" y2="${y-1}" stroke="${p}" stroke-width="1" opacity="0.25"/><line x1="${x-6}" y1="${y+4}" x2="${x+6}" y2="${y+4}" stroke="${p}" stroke-width="1" opacity="0.25"/><line x1="${x-6}" y1="${y+9}" x2="${x+2}" y2="${y+9}" stroke="${p}" stroke-width="1" opacity="0.25"/>`,
  bag: (p, x, y) => `<rect x="${x-8}" y="${y-2}" width="16" height="14" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><path d="M${x-4},${y-2} v-4 a4,4 0 0,1 8,0 v4" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.35"/>`,
  handshake: (p, x, y) => `<path d="M${x-12},${y} h6 l4,-4 l4,4 h6" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><path d="M${x-12},${y+4} l6,-4" fill="none" stroke="${p}" stroke-width="1.2" opacity="0.3"/><path d="M${x+12},${y+4} l-6,-4" fill="none" stroke="${p}" stroke-width="1.2" opacity="0.3"/>`,
  desktop: (p, x, y) => `<rect x="${x-14}" y="${y-10}" width="28" height="18" rx="2" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.4"/><line x1="${x-4}" y1="${y+8}" x2="${x+4}" y2="${y+8}" stroke="${p}" stroke-width="1" opacity="0.3"/><line x1="${x}" y1="${y+8}" x2="${x}" y2="${y+12}" stroke="${p}" stroke-width="1.5" opacity="0.35"/><line x1="${x-6}" y1="${y+12}" x2="${x+6}" y2="${y+12}" stroke="${p}" stroke-width="1.5" opacity="0.35"/>`,
  sparkle: (p, x, y) => `<path d="M${x},${y-10} l2,6 l6,2 l-6,2 l-2,6 l-2,-6 l-6,-2 l6,-2 z" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.5"/><circle cx="${x+8}" cy="${y-6}" r="1.5" fill="${p}" opacity="0.3"/><circle cx="${x-7}" cy="${y+7}" r="1" fill="${p}" opacity="0.25"/>`,
  lock: (p, x, y) => `<rect x="${x-7}" y="${y-2}" width="14" height="11" rx="2" fill="none" stroke="${p}" stroke-width="1.6" opacity="0.55"/><path d="M${x-4},${y-2} v-4 a4,4 0 0,1 8,0 v4" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.45"/><circle cx="${x}" cy="${y+3}" r="1.5" fill="${p}" opacity="0.5"/><line x1="${x}" y1="${y+3}" x2="${x}" y2="${y+6}" stroke="${p}" stroke-width="1.5" opacity="0.5"/>`,
};

// Render any glyph as an inline SVG icon — no emojis needed
function svgIcon(name, color, size) {
  const fn = UI_GLYPHS[name] || SEMANTIC_GLYPHS[name];
  if (!fn) return '';
  const s = size || 20;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${s}" height="${s}" viewBox="0 0 ${s} ${s}" style="display:inline-block;vertical-align:middle">${fn(color || '#fff', s/2, s/2)}</svg>`;
}

// Category → glyph name mapping (replaces emoji mapping)
const CAT_TO_GLYPH = {
  core: 'brain', integrations: 'api', productivity: 'sparkle', devtools: 'code',
  pipeline: 'pipeline', general: 'gear', b2b_sales: 'handshake', b2c_sales: 'bag',
  healthcare: 'heart', financial_services: 'money', manufacturing: 'factory',
  energy: 'lightning', federal_government: 'building', slg_government: 'building',
  human_resources: 'person', it_management: 'desktop', professional_services: 'document',
  retail_cpg: 'chart', software_digital_products: 'code',
};

function catIcon(category, color, size) {
  return svgIcon(CAT_TO_GLYPH[category] || 'gear', color || '#fff', size || 20);
}

// Map categories/keywords to glyph compositions
const SEMANTIC_COMPOSITIONS = {
  core: ['brain', 'gear', 'arrow'],
  integrations: ['api', 'cloud', 'arrow'],
  productivity: ['document', 'gear', 'arrow'],
  devtools: ['code', 'wrench', 'gear'],
  pipeline: ['pipeline', 'arrow', 'gear'],
  general: ['gear', 'arrow', 'code'],
  b2b_sales: ['person', 'chart', 'money'],
  b2c_sales: ['person', 'chart', 'money'],
  healthcare: ['heart', 'shield', 'person'],
  financial_services: ['money', 'chart', 'shield'],
  manufacturing: ['factory', 'gear', 'pipeline'],
  energy: ['lightning', 'chart', 'factory'],
  federal_government: ['building', 'shield', 'document'],
  slg_government: ['building', 'shield', 'document'],
  human_resources: ['person', 'document', 'gear'],
  it_management: ['gear', 'cloud', 'code'],
  professional_services: ['person', 'document', 'chart'],
  retail_cpg: ['money', 'chart', 'person'],
  software_digital_products: ['code', 'cloud', 'gear'],
};

// Keyword detection from agent name/description/tags for extra glyphs
const KEYWORD_GLYPHS = [
  [/crm|customer|account|contact/i, 'person'],
  [/database|data|sql|crud/i, 'database'],
  [/memory|recall|context/i, 'memory'],
  [/email|mail|outlook/i, 'email'],
  [/api|endpoint|rest|http/i, 'api'],
  [/cloud|azure|aws/i, 'cloud'],
  [/code|script|python|dev/i, 'code'],
  [/build|compile|deploy/i, 'wrench'],
  [/pipeline|flow|process/i, 'pipeline'],
  [/chart|report|analyt/i, 'chart'],
  [/secur|auth|encrypt/i, 'shield'],
  [/health|patient|medical/i, 'heart'],
  [/financ|money|payment|invoice/i, 'money'],
  [/manufactur|production/i, 'factory'],
  [/energy|power|grid/i, 'lightning'],
  [/government|compliance|policy/i, 'building'],
  [/document|pdf|word|file/i, 'document'],
];

// ── ASCII Terminal Card Helpers ──
function genCreativeArt(agent) {
  const ac = getArtConfig(agent);
  const rng = ac.rng;
  const p = ac.primary;

  // If artist injected raw SVG, just wrap it
  if (ac.svg) return `<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><rect width="200" height="200" fill="${ac.bg}"/>${ac.svg}</svg>`;

  // Derive a unique ID suffix so filter/gradient IDs don't collide
  const uid = 'g' + seedHash(agent.name).toString(36).slice(0, 6);

  // Pick color palette: primary + derived secondary
  const hexToRgb = h => { const n = parseInt(h.replace('#',''),16); return [(n>>16)&255,(n>>8)&255,n&255]; };
  const [r,g,b] = hexToRgb(p);
  const darken = (r,g,b,f) => '#' + [r,g,b].map(c => Math.round(c*f).toString(16).padStart(2,'0')).join('');
  const bgDeep = darken(r, g, b, 0.08);
  const bgMid = darken(r, g, b, 0.15);

  // Pick glyphs
  let glyphs;
  if (ac.glyphs && ac.glyphs.length) {
    glyphs = ac.glyphs.filter(gl => SEMANTIC_GLYPHS[gl]);
  } else {
    glyphs = [...(SEMANTIC_COMPOSITIONS[agent.category] || SEMANTIC_COMPOSITIONS.general)];
    const searchText = `${agent.name} ${agent.description || ''} ${(agent.tags || []).join(' ')}`;
    for (const [rx, glyph] of KEYWORD_GLYPHS) {
      if (rx.test(searchText) && !glyphs.includes(glyph)) {
        glyphs.unshift(glyph);
        if (glyphs.length > 4) glyphs.pop();
      }
    }
  }

  // ── Build SVG with Howard-quality defs ──
  let svg = `<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">`;
  svg += `<defs>`;
  svg += `<radialGradient id="bg-${uid}"><stop offset="0%" stop-color="${bgMid}"/><stop offset="100%" stop-color="${bgDeep}"/></radialGradient>`;
  svg += `<filter id="glow-${uid}"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`;
  svg += `<filter id="glow2-${uid}"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`;
  svg += `</defs>`;

  // Background
  svg += `<rect width="200" height="200" fill="url(#bg-${uid})"/>`;

  // Ambient glow at center
  svg += `<ellipse cx="100" cy="95" rx="60" ry="50" fill="${p}" opacity="0.06"/>`;

  // ── Geometric frame: orbital rings/arcs unique per agent ──
  const frameStyle = Math.floor(rng() * 5);
  const frameGroup = [];
  if (frameStyle === 0) {
    // Concentric circles
    frameGroup.push(`<circle cx="100" cy="95" r="65" fill="none" stroke="${p}" stroke-width="1" opacity="0.15"/>`);
    frameGroup.push(`<circle cx="100" cy="95" r="45" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.2"/>`);
    frameGroup.push(`<circle cx="100" cy="95" r="25" fill="${p}" opacity="0.06"/>`);
  } else if (frameStyle === 1) {
    // Diamond frame
    frameGroup.push(`<polygon points="100,30 170,95 100,160 30,95" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.2"/>`);
    frameGroup.push(`<polygon points="100,50 150,95 100,140 50,95" fill="none" stroke="${p}" stroke-width="1" opacity="0.12"/>`);
  } else if (frameStyle === 2) {
    // Hexagon
    const hex = (cx,cy,rr) => {
      const pts = [];
      for (let i=0;i<6;i++) { const a=Math.PI/3*i-Math.PI/6; pts.push(`${cx+rr*Math.cos(a)},${cy+rr*Math.sin(a)}`); }
      return pts.join(' ');
    };
    frameGroup.push(`<polygon points="${hex(100,95,60)}" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.2"/>`);
    frameGroup.push(`<polygon points="${hex(100,95,40)}" fill="none" stroke="${p}" stroke-width="1" opacity="0.12"/>`);
  } else if (frameStyle === 3) {
    // Orbital ellipses (like ContextMemory)
    frameGroup.push(`<ellipse cx="100" cy="95" rx="60" ry="30" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.25"/>`);
    frameGroup.push(`<ellipse cx="100" cy="95" rx="60" ry="30" fill="none" stroke="${p}" stroke-width="1" opacity="0.15" transform="rotate(90 100 95)"/>`);
    frameGroup.push(`<ellipse cx="100" cy="95" rx="60" ry="30" fill="none" stroke="${p}" stroke-width="0.8" opacity="0.1" transform="rotate(45 100 95)"/>`);
  } else {
    // Square/tech frame
    frameGroup.push(`<rect x="40" y="40" width="120" height="110" rx="6" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.18"/>`);
    frameGroup.push(`<rect x="55" y="55" width="90" height="80" rx="3" fill="none" stroke="${p}" stroke-width="1" opacity="0.12"/>`);
    // Crosshair lines
    frameGroup.push(`<line x1="40" y1="95" x2="160" y2="95" stroke="${p}" stroke-width="0.5" opacity="0.1"/>`);
    frameGroup.push(`<line x1="100" y1="40" x2="100" y2="150" stroke="${p}" stroke-width="0.5" opacity="0.1"/>`);
  }
  svg += `<g filter="url(#glow-${uid})">${frameGroup.join('')}</g>`;

  // ── Hero glyph: large, centered, glowing ──
  const heroGlyph = glyphs[0];
  const heroFn = SEMANTIC_GLYPHS[heroGlyph];
  if (heroFn) {
    // Render hero glyph at 2.5x scale, centered
    svg += `<g filter="url(#glow2-${uid})" transform="translate(100,95) scale(2.5) translate(-100,-95)" opacity="0.8">${heroFn(p, 100, 95)}</g>`;
    // Filled center dot for presence
    svg += `<circle cx="100" cy="95" r="4" fill="${p}" opacity="0.5"/>`;
  }

  // ── Supporting glyphs: smaller, positioned around the hero ──
  const supportPositions = [
    [45, 45], [155, 45], [45, 145], [155, 145],  // corners
  ];
  for (let i = 1; i < glyphs.length && i < 4; i++) {
    const fn = SEMANTIC_GLYPHS[glyphs[i]];
    if (!fn) continue;
    const [sx, sy] = supportPositions[i - 1];
    const ox = Math.floor(rng() * 12) - 6;
    const oy = Math.floor(rng() * 12) - 6;
    svg += `<g opacity="0.35" transform="translate(${sx+ox},${sy+oy}) scale(0.9) translate(${-(sx+ox)},${-(sy+oy)})">${fn(p, sx + ox, sy + oy)}</g>`;
  }

  // ── Accent dots: small glowing nodes at deterministic positions ──
  const dotCount = 4 + Math.floor(rng() * 5);
  for (let i = 0; i < dotCount; i++) {
    const dx = 20 + Math.floor(rng() * 160);
    const dy = 20 + Math.floor(rng() * 160);
    const dr = 1 + rng() * 2;
    svg += `<circle cx="${dx}" cy="${dy}" r="${dr}" fill="${p}" opacity="${0.15 + rng() * 0.2}"/>`;
  }

  // ── Connecting lines between hero and supports ──
  if (ac.flowLines && glyphs.length > 1) {
    for (let i = 1; i < glyphs.length && i < 4; i++) {
      const [sx, sy] = supportPositions[i - 1];
      svg += `<line x1="100" y1="95" x2="${sx}" y2="${sy}" stroke="${p}" stroke-width="0.8" opacity="0.1" stroke-dasharray="3,4"/>`;
    }
  }

  // ── Corner tech marks ──
  svg += `<path d="M8,24 L8,8 L24,8" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.2"/>`;
  svg += `<path d="M176,8 L192,8 L192,24" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.2"/>`;
  svg += `<path d="M8,176 L8,192 L24,192" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.2"/>`;
  svg += `<path d="M176,192 L192,192 L192,176" fill="none" stroke="${p}" stroke-width="1.5" opacity="0.2"/>`;

  svg += `</svg>`;
  return svg;
}

    return function (c, f) {   // the face carries the agent's category and tags (catalog.json), as the store has them
      return genCreativeArt({ name: str(c.name), category: (f && f.category) || c.category, description: str(c.what), tags: (f && f.tags) || c.tags });
    };
  })();
  function holoUrl(c, f) {
    try { var sv = holoArt(c, f); return artUrl({ svg: sv }); } catch (e) { return null; }
  }
  // Painted art (a photo or a generated picture: png, jpeg, webp) is off unless turned on (kept as `rar.painted`).
  // Drawn art (svg: the store's own avatar art) always shows; with no drawn art the card shows the store's hologram.
  var PAINTED = "rar.painted";
  function paintedOn() { return ls(PAINTED) === "on"; }
  function paintedSet(on) { ls(PAINTED, on ? "on" : null); }
  function frontArt(c, f, art) {
    if (art && typeof art.svg === "string") return artUrl(art);
    if (art && paintedOn()) return artUrl(art);
    return null;
  }

  // ── The print (CARDS.md §8.2): like a real printed card, each card has small quirks of its own — a miscut, a
  // tilt, the ink a touch heavy or light, and rarely a named misprint. They come from the card's seed by fixed
  // rules, so every copy of a card shows the same ones and nobody can choose them. They change only how it looks.
  function print(seed) {
    // Nothing here is ever drawn: a card always looks perfect. These are what an appraisal measures (CARDS.md §8.2).
    var h = sha256(utf8("rar/2 print\0" + String(seed))), i = 0;
    function u() { var v = h[i] / 255; i++; return v; }     // one byte, 0..1
    function pm(max) { return Math.round((u() * 2 - 1) * max * 10) / 10; }
    function sub(v) { return v < 0.06 ? 8.5 : v < 0.2 ? 9 : v < 0.45 ? 9.5 : 10; }
    var p = { lr: Math.round((50 + pm(9)) * 10) / 10, tb: Math.round((50 + pm(9)) * 10) / 10,
              ink: Math.round((0.98 + u() * 0.04) * 1000) / 1000, corners: sub(u()), edges: sub(u()), surface: sub(u()), misprint: null };
    var roll = h[i++] * 256 + h[i++];                     // 0..65535
    if (roll < 655) { p.misprint = "miscut"; p.lr = Math.round((50 + (u() < 0.5 ? -1 : 1) * (15 + u() * 12)) * 10) / 10; }   // about 1 in 100
    else if (roll < 983) { p.misprint = "ink flood"; p.ink = 1.12; }                      // about 1 in 200
    else if (roll < 1147) { p.misprint = "foil shift"; }                                  // about 1 in 400
    else if (roll < 1163) { p.misprint = "inverted back"; }                               // about 1 in 4,000: an error card
    return p;
  }
  // ── Appraisal (CARDS.md §8.7): the grade of a card's print, from its seed. Only an appraisal shows it.
  var GRADES = { 10: "GEM MINT", 9: "MINT", 8: "NM-MT", 7: "NEAR MINT", 6: "EX-MT", 5: "EXCELLENT" };
  function appraise(seed) {
    var p = print(seed), worst = Math.max(p.lr, 100 - p.lr, p.tb, 100 - p.tb);
    var cg = worst <= 55 ? 10 : worst <= 60 ? 9 : worst <= 65 ? 8 : worst <= 70 ? 7 : worst <= 75 ? 6 : 5;
    var grade = Math.floor(Math.min(cg, p.corners, p.edges, p.surface));
    if (p.misprint === "ink flood") grade = Math.min(grade, 8);
    if (p.misprint === "foil shift") grade = Math.min(grade, 9);
    return { grade: grade, label: GRADES[grade], cert: hex(sha256(utf8("rar/2 appraisal\0" + String(seed)))).slice(0, 10).toUpperCase(),
             centering: { lr: [p.lr, Math.round((100 - p.lr) * 10) / 10], tb: [p.tb, Math.round((100 - p.tb) * 10) / 10], grade: cg },
             corners: p.corners, edges: p.edges, surface: p.surface, ink: p.ink, misprint: p.misprint, error: p.misprint === "inverted back" };
  }

  // ── Editions (CARDS.md §8.3): a face may carry an edition, signed with one of RAR's edition keys. Only the
  // keys' holder can make one; the page draws the edition's seal itself, and only when the signature checks.
  var EDITION_KEYS = [{ id: "rar-1st-0ba60433", name: "1st", title: "1st Edition",
                        rappid: "rappid:@kody-w/rar-1st-edition:3d0bf002a885180b91ed3efc0198734deb74602520149b04ccc668cd758f17a7",
                        spki: "MCowBQYDK2VwAyEAJd2xcJp8MNy3iVhS1-NUM-awKD05FmQRNTcKeeslNeM",
                        pq: "OR9cbWdoaSPvUvgP9014W_0svqnngKwb6Wg3LaNK8ZNItwS4AVYLU9pwD_9y8dmAQ-RznEAVHAC7Cw4RII4T57zD5k2eZlsndGKCn30UiuvBHIqN5IigXQl_wjLbXsUheF505I_Yi28_LXOQPLDFi5HGvh_G6QAEUbmJCMxruqW83KyAUaYbnIs-ATaUxHUFmQcYuzqBTszZTGZP8BKSicceyVgA1_X-5olbz9PWFmfcQcVHG-XlEi7jWAa7Ux5jOXYwXSiel-sYIem1IIkMVM39WNJOYNwejE95-pfCl__tfmJPpfF7mgqvdW_ip6SK6-6EbHXvlDBrklLufxDl155-7BHqoiiGmVL9w4p_lcHMxdwFuNgA7yddCEN1CtPp5xvi6fRIC7PxkCPsEzwcGFaXEZV28uNZyG_7ifxNXADgRFT_cIxvM9vj5chOybsxcynF6Jjlnh8RWSFApUNT-1Y2UPRGa7knuVcUVR2rhi0tqG7nJnlD7i_s2pE3oPZ-orQ9Kbl95-gT-GPqD4SZfq0PUNYTRo_YKTO-Tjx8MdzykpUzFhz90Bt2SYsbHPD4CCjLszedsJAGPLfZQ3iLIQXtyY5OR9ZTkt5SrBUCAQ1yQf_rz7yc7i9996tKmZpOe2-aWke175lR15gIlLp_M2Nx2Vomj66GFGIQ-2bUSmR0aDtr7XR93w3jXUCHhSkCKLkrzzapoYKuIvG3N-t7PbwvtqlUc8zpEwNdubQqToggzvb_4KHZ69_bR3MP0Yfom75cbayZQbRzuL97-339ZAh2UUhBtQawrJAz6vSuAP_AnOGCCARqqseYG6nyX_FrBh7jdYUsM84DXxQQLHi5uOQZvbi9B4ZU5vwbyPSHMrPaf5RzzSL6J3tHH-Stu3RKzNgZqp_RvFYCmA1QLbsNYO6Usehq7ib3zGWnCyYyX7FGPU4t6_CgQ5xM63iAUgLISrLmzIF64U57IHlWDQhjhXBmCSDy_b7hvdm7PbbPgmT0D1DcDOOpOawQqUyw4BojCXncRAlw7hHqW2tWR1MmBd9zsCEr0wLZJVTXMvrtCk5C0VCRZbkokdzhN7tLcbTD6kS5JaVFB_I8aFA8Tbpvz2arky5iLGKuLdlkmXW1C29K0PCiGjgLG0IOvM13eQWsXxOJ99INoKbVWgdNrlo-P33sz2Czac-G1dNM2i5Eezbm9BBHPnKLYH0rrBW_PRMYQU5cCJOgUnH56cWYfQPPtI2GVZmJZVPJxOJmnlW-iL4ZPj2sHk0Vq6ipI3fA5mys6pUX1VZPxURdTIawSIbak-vShetumjZZEyINxFyMzDx0jnxPQmZTdgIIABVcrbMfLd6C5mFpIENGqx2MGbjn551et1DdVMaEA4m1ORfgoBkiYrId51AXjzR-aFS6fkhq1wsvyNtk_0X3Pevoor64aaqrLluXWzUlBkR3PAMSL96mTnunrNSBA8o2jBu0PSkCJn_ANYumMWLsILGcy0M19pJRYwfYJZsMp4smcoJBv6CF-RrsrNSOUlpkhvd8AQqCujWmElXznUCkc02muKGhdCOQgV68AI7528FudK5pKpVN6k9C_fz90SSAmcxCSr64pRR_voT3znockwNRaKE-ZilvcOqfPjEn-obw2f_O9z41dda1mg9Yqm44l1JqmvSFM1GXRA3s8G7e2nKMWVj5GJHBD8Wx7mi6FyZ97wp4XG-XZR-vokojHmINeK8-S3u4KCdn-bOJcBZQU95I9IoUjc2vkkkzoNItzCnvR0JuAQ6yRuXvSqxqVVUOO28wmGD5IoZDivwI3-LO0YzjCpCQHPFjUT4Kt89HVWGirS621f6xzn72qDbIyjX3H-A5OOhnku4HTHGL92cJeZWCRUwi0Q4WVDJ_v7-O_-kPxKtEInhMTxQFYge9Tvf8sgMmhC0zwsRAWurE6IUMxWufTYgxUfgIPLvsIzz5cKf2sTtwh3b3cj3xGscD767nPsAjXe5t9T5l7zeA7Uom2aBCGR8U6ljauDjBoU4Kr_xBk1wTuLZkq70y1Z1cPQhfDBI0j8RmxVX07yoOSGiUBHMH8V_D73ru5yWktoDh2dNvDXRkGc6Vob61F9_8p8_s8GAgBvYcIt0_iNqkKTjsIkx6IZzoWzDFtB6fo4iwWLpH450jz-9KVaVSV5qXrWqgYAZ5qEgn6QmgJkLhPy2F53gPGt57o5Zcl-j2T7eqfnomJNW_dE-mXWg8VjGpp4oSECqLExbL3yur2OBgtCSDV2zUW6rt73Fdt4KdLbFLkl04JD7Z3wHGSARmr3Wo73qg_nyckHJqvou6kw4dnAENDjmohAoN-16HNpCUUl9EGTfLmAB6C_QwsmK_vMkXyxnIvmFM6k1MKCFOvRrJCIN2_s94tEHqFCisQc3s0JKaF2ljvzRiVb3MQiEYDTo7c3skaDESgd55oVi9OUc4Tq7KPsbsxYRnPDezCcYGQYqpNvmunv3ItFL5cXeYjPY0fsvx1vzR-XkLSLMfKAHErVeG5nwQylJeStauzjVWlQ3vltsgEN1EqLjm-5_s9V4acH8ucrI4fRcw_1NtOts8pJjE-sdUsvyg4bhzbkJOl0be2x_mvpeSwrM" }];   // = cards/editions.json
  function editionValue(seed, face) {
    var body = {}, ed = {};
    Object.keys(face).forEach(function (k) { if (k !== "edition") body[k] = face[k]; });
    Object.keys(face.edition).forEach(function (k) { if (k !== "sig" && k !== "pqsig") ed[k] = face.edition[k]; });
    body.edition = ed;
    return { seed: String(seed), face: body };
  }
  // -> Promise<the key's record (with quantumSafe), or null>. Never rejects.
  function checkEdition(seed, face) {
    var ed = face && face.edition, key = ed && EDITION_KEYS.filter(function (k) { return k.id === ed.key && k.name === ed.name; })[0];
    if (!key || typeof ed.sig !== "string" || (key.pq && typeof ed.pqsig !== "string")) return Promise.resolve(null);
    try {
      return verifySigned(editionValue(seed, face), ed.sig, key.spki, key.rappid, key.pq || null, ed.pqsig || null).then(function (ok) {
        return ok ? Object.assign({}, key, { quantumSafe: ok === true && !!key.pq }) : null;
      });
    } catch (e) { return Promise.resolve(null); }
  }

  // ── A base card (CARDS.md §0), drawn as a card: title and points on top, its mark as the art, its series and tier,
  // its line, and its serial. Its story waits for the pointer, like every card's words in a grid.
  var TIER_COLORS = ["#8b949e", "#56d364", "#58a6ff", "#bc8cff", "#ff7b72", "#f0b72f"];
  function baseCard(box, d, x, held, onOpen) {
    var ti = Math.max(0, (d.tiers || []).indexOf(x.tier)), col = TIER_COLORS[Math.min(ti, 5)];
    var series = (d.series || {})[x.series] || x.series;
    box.classList.add("cardcell");
    box.innerHTML = "<div class='bcard tier-" + Math.min(ti, 5) + (held ? " held" : "") + "' role='button' tabindex='0' style='--tc:" + col + "' aria-label='" + esc(x.title) + "'>" +
      "<div class='bhead'><div><div class='btitle2'>" + esc(x.title) + "</div><div class='bseries'>" + esc(series) + "</div></div>" +
      "<div class='bpts' title='points'>" + esc(x.points) + "</div></div>" +
      "<div class='bartw'><div class='bmark2'>" + esc(x.mark || "\u2605") + "</div>" + (held ? "<div class='bheld'>EARNED \u2713</div>" : "") + "</div>" +
      "<div class='btype'>" + esc(series) + " \u2014 <b>" + esc(x.tier) + "</b></div>" +
      "<div class='bline'>" + esc(x.line) + "</div>" +
      (x.story ? "<div class='finfo bstory'>" + esc(x.story) + "</div>" : "") +
      "<div class='bfoot'><span>" + esc(x.serial || "") + " \u00b7 " + esc(d.title) + "</span><span class='bptsbox'>" + esc(x.points) + " pts</span></div></div>";
    var el = box.querySelector(".bcard");
    light(el, { on: false });
    if (onOpen) { el.onclick = onOpen; el.onkeydown = function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); onOpen(); } }; }
    return el;
  }

  // ── The card as text (CARDS.md §8.13): for terminals and anywhere a picture can't go. rar_card.py ascii_card draws
  // the same characters, line for line. W is the inside width.
  var ASCII_W = 38;
  function wrapText(t, w) {
    var out = [], line = "";
    String(t || "").split(/\s+/).filter(Boolean).forEach(function (word) {
      while (word.length > w) { if (line) { out.push(line); line = ""; } out.push(word.slice(0, w)); word = word.slice(w); }
      if (!word) return;
      if (!line) line = word; else if (line.length + 1 + word.length <= w) line += " " + word; else { out.push(line); line = word; }
    });
    if (line) out.push(line);
    return out;
  }
  // The card's robot (store.html genAsciiArt and ASCII_PARTS, copied as is): six lines picked from the agent's name.
  var ASCII_PARTS = {
    heads:  ["  .---.", "  /===\\", "  {===}", "  <===>", "  [===]", "  (===)", "  |===|", "  #===#"],
    eyes:   [" |o  o|", " |*  *|", " |@  @|", " |>  <|", " |^  ^|", " |-  -|", " |.  .|", " |0  0|"],
    mouths: [" | -- |", " | \\/ |", " | .. |", " | == |", " | <> |", " | ~~ |", " | :: |", " | ## |"],
    bodies: [" |####|", " |/\\/\\|", " |++++|", " |~~~~|", " |::::|", " |<><>|", " |%%%%|", " |xxxx|"],
    legs:   ["  /||\\", "  /  \\", "  |  |", "  \\  /", "  _/\\_", "  ][  ", "  {  }", "  \\||/"],
    bases:  [" /    \\", " ======", " ------", " ~~~~~~", " ######", " ||||||", " <<<>>>", " ......"]
  };
  function asciiRobot(name) {
    var h = Math.abs(Array.from(String(name)).reduce(function (acc, ch) { return ((acc << 5) - acc + ch.charCodeAt(0)) | 0; }, 0));
    return ["heads", "eyes", "mouths", "bodies", "legs", "bases"].map(function (k, i) { var arr = ASCII_PARTS[k]; return arr[Math.abs((h * (i + 4)) % arr.length)]; });
  }
  function asciiCard(c, f) {
    var W = ASCII_W, rows = [], front = (f && f.front) || {}, st = front.stats && typeof front.stats === "object" ? front.stats : {};
    function pad(t) { t = String(t); while (t.length < W) t += " "; return t; }
    function row(t) { rows.push("\u2502 " + pad(t).slice(0, W) + " \u2502"); }
    function both(l, r) { l = String(l); r = String(r || ""); if (l.length + 1 + r.length > W) l = l.slice(0, Math.max(0, W - r.length - 2)) + "\u2026"; while (l.length + r.length < W) l += " "; row(l + r); }
    function rule() { rows.push("\u251c" + new Array(W + 3).join("\u2500") + "\u2524"); }
    rows.push("\u256d" + new Array(W + 3).join("\u2500") + "\u256e");
    both(c.title, st.hp ? "HP " + st.hp : "");
    if (front.subtitle) row(front.subtitle);
    if (st.evolves) row("Evolves from " + st.evolves);
    rule();
    var mid = [];
    if (front.type_line) mid.push(front.type_line);
    try { if (f && f.painted) { var r = species(conditions(c.seed, f.painted.layers.moment, f.painted.layers.weather)); mid.push("\u2116" + r.no + " " + r.name + " \u00b7 " + rarType(f.genre).toUpperCase()); } } catch (e) {}
    mid.forEach(function (t) { wrapText(t, W).forEach(row); });
    if (mid.length) rule();
    var text = Array.isArray(front.text) ? front.text : [];
    if (!f) text = [{ keyword: "", text: c.what || "" }];
    text.slice(0, 4).forEach(function (t) { wrapText((t && t.keyword ? t.keyword + ": " : "") + ((t && t.text) || ""), W).forEach(row); });
    if (front.flavor) wrapText("\u201c" + String(front.flavor).replace(/^["\u201c\u201d]+|["\u201c\u201d]+$/g, "") + "\u201d", W).forEach(row);
    if (Array.isArray(st.needs) && st.needs.length) wrapText("Needs " + st.needs.slice(0, 3).join(", "), W).forEach(row);
    rule();
    var foot = [];
    if (f && typeof f.number === "string") foot.push(f.number);
    if (f && f.parallel && f.parallel.serial) foot.push(f.parallel.name + " " + f.parallel.serial);
    foot = foot.concat(Array.isArray(front.badges) ? front.badges.slice(0, 4) : []);
    if (!f) foot.push("#" + BigInt(c.seed).toString(16).slice(0, 7));
    both(foot.join(" \u00b7 "), front.corner || "");
    rows.push("\u2570" + new Array(W + 3).join("\u2500") + "\u256f");
    return rows.join("\n");
  }

  // ── A card in 3D (CARDS.md §8.14). rar_card.py ar_scene, wear, check_glb and fingerprint are the same functions.
  function arScene(seed) {
    var h = sha256(utf8("rar/ar-scene\n" + String(seed)));
    var ex = 80 + Math.floor(h[1] * 60 / 255), sh = 40 + Math.floor(h[2] * 50 / 255), yaw = Math.floor(h[0] * 360 / 256);
    function two(n) { return ("0" + n).slice(-2); }
    return { yaw: yaw + "deg", orbit: yaw + "deg " + (60 + h[3] % 25) + "deg auto", exposure: Math.floor(ex / 100) + "." + two(ex % 100),
             shadow: "0." + two(sh), spin: (h[4] & 1) ? "-" : "", light: (h[5] & 1) ? "legacy" : "neutral" };
  }
  function wear(proofs) {
    var n = 0;
    (proofs || []).forEach(function (p) {
      if (p && p.kind === "game-used") { var b = p.body || {}; if (typeof b.passed === "string" && /^\d+$/.test(b.passed)) n += parseInt(b.passed, 10); }
    });
    return n >= 50 ? 3 : n >= 10 ? 2 : n >= 1 ? 1 : 0;
  }
  var MODEL_MAX = 24 * 1024 * 1024, EGG_MAX = 24 * 1024 * 1024, UI_MAX = 4 * 1024 * 1024;
  // Before parsing: nesting and number tokens bounded, read the same in every reader (rar_card._glb_json_shape).
  var GLB_JSON_DEPTH = 64, GLB_JSON_NUMBER = 100;
  function glbJsonShape(text) {
    var depth = 0, run = 0, inside = false, esc = false, over = false;
    for (var i = 0; i < text.length && !over; i++) {
      var ch = text[i];
      if (inside) { if (esc) esc = false; else if (ch === "\\") esc = true; else if (ch === '"') inside = false; continue; }
      if (ch === '"') { inside = true; run = 0; }
      else if (ch === "[" || ch === "{") { depth++; run = 0; over = depth > GLB_JSON_DEPTH; }
      else if (ch === "]" || ch === "}") { depth--; run = 0; }
      else if ("0123456789+-.eE".indexOf(ch) >= 0) { run++; over = run > GLB_JSON_NUMBER; }
      else run = 0;
    }
    if (over) throw new Error("a GLB's JSON nests at most " + GLB_JSON_DEPTH + " deep, with numbers of at most " + GLB_JSON_NUMBER + " characters");
  }
  function checkGlb(b) {   // rar_card.check_glb, reason for reason -> its glTF JSON: glTF 2.0, one file, nothing fetched from outside it
    function u32(i) { return (b[i] | (b[i + 1] << 8) | (b[i + 2] << 16)) + b[i + 3] * 16777216; }
    if (b.length > MODEL_MAX || b.length < 20 || b[0] !== 0x67 || b[1] !== 0x6c || b[2] !== 0x54 || b[3] !== 0x46) throw new Error("not a GLB (binary glTF)");
    if (u32(4) !== 2 || u32(8) !== b.length) throw new Error("a GLB is glTF 2.0, and its length is its own");
    var chunks = [], at = 12, n, g, own = Object.prototype.hasOwnProperty;
    while (at < b.length) {   // the whole file: one JSON chunk, then at most one BIN chunk, each whole, nothing after
      if (at + 8 > b.length) throw new Error("a GLB is its chunks, whole, and nothing after them");
      n = u32(at);
      if (n % 4 || at + 8 + n > b.length) throw new Error("a GLB is its chunks, whole, and nothing after them");
      if (u32(at + 4) !== [0x4E4F534A, 0x004E4942][Math.min(chunks.length, 1)] || chunks.length > 1) {
        if (!chunks.length) throw new Error("a GLB starts with its JSON");
        throw new Error("a GLB is one JSON chunk, then at most one BIN chunk: nothing else");
      }
      chunks.push(b.subarray(at + 8, at + 8 + n)); at += 8 + n;
    }
    var text;
    try { text = utf8dec(chunks[0]); } catch (x) { throw new Error("a GLB's JSON chunk is not JSON"); }
    glbJsonShape(text);
    try { g = JSON.parse(text); } catch (x) { throw new Error("a GLB's JSON chunk is not JSON"); }
    if (!isObj(g) || !own.call(g, "asset") || !isObj(g.asset) || g.asset.version !== "2.0") throw new Error("glTF 2.0 only");
    ["buffers", "images"].forEach(function (k) {
      if (!own.call(g, k)) return;
      if (!Array.isArray(g[k])) throw new Error("a card's model's " + k + " are a list of objects");
      g[k].forEach(function (x) {
        if (!isObj(x)) throw new Error("a card's model's " + k + " are a list of objects");
        if (own.call(x, "uri")) throw new Error("a card's model holds all its " + k + " inside it: no uri");
      });
    });
    return g;
  }
  function checkModelBytes(bytes, sha) {   // the file a face pinned, and a model a card may carry
    if (hex(sha256(bytes)) !== sha) throw new Error("not the model this face signed");
    return checkGlb(bytes);
  }

  // ── A card's egg (CARDS.md §8.14): rapp/1 §9, read and checked in the browser. readEgg is rapp.py verify_egg_static
  // with read_egg; checkCardEgg is rar_card.py check_card_egg. Same rules, same order, same reasons; the tests hold them
  // to it. Of the §9.2 variant rules only those of the eggs a card can hold (rapplication, and organism and session)
  // are here: an egg of any other variant is never a card's, and checkCardEgg refuses it.
  function utf8dec(u) {   // strict, and a leading U+FEFF is kept, as Python's bytes.decode("utf-8") keeps it
    if (typeof TextDecoder !== "undefined") return new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(u);
    var s = ""; for (var i = 0; i < u.length; i++) s += String.fromCharCode(u[i]);
    return decodeURIComponent(escape(s));
  }
  function fail(why) { throw new Error(why); }
  function isObj(v) { return v !== null && typeof v === "object" && !Array.isArray(v); }
  function hasKeys(o, ks) { var k = Object.keys(o); return k.length === ks.length && ks.every(function (x) { return Object.prototype.hasOwnProperty.call(o, x); }); }
  function sameBytes(a, b) { if (a.length !== b.length) return false; for (var i = 0; i < a.length; i++) if (a[i] !== b[i]) return false; return true; }
  function pyStr(x) { return typeof x === "string" ? x : x === null || x === undefined ? "None" : x === true ? "True" : x === false ? "False" : typeof x === "number" ? String(x) : JSON.stringify(x); }
  function istr(s) {   // rapp.py _ijson_string: a §4 string or member name in JCS form; no surrogate, no noncharacter (§4 (b))
    if (/[\ud800-\udfff﷐-﷯￾￿]/.test(s)) for (var i = 0; i < s.length; i++) {
      var c = s.charCodeAt(i), d = s.charCodeAt(i + 1);
      if (c >= 0xD800 && c <= 0xDBFF && d >= 0xDC00 && d <= 0xDFFF) { c = (c - 0xD800) * 1024 + (d - 0xDC00) + 0x10000; i++; }
      if ((c >= 0xD800 && c <= 0xDFFF) || (c >= 0xFDD0 && c <= 0xFDEF) || (c & 0xFFFE) === 0xFFFE) {
        var h = c.toString(16).toUpperCase(); while (h.length < 4) h = "0" + h;
        fail("string holds U+" + h + ", a surrogate or noncharacter outside I-JSON (§4 (b))");
      }
    }
    return JSON.stringify(s);
  }
  function ijson(v) {   // rapp.py canonical(): RFC 8785 JCS over the §4 domain, numbers included (a manifest may hold them)
    if (typeof v === "number") { if (!isFinite(v)) fail("NaN and infinities are outside the §4 domain"); return v === 0 ? "0" : String(v); }
    if (typeof v === "string") return istr(v);
    if (Array.isArray(v)) return "[" + v.map(ijson).join(",") + "]";
    if (isObj(v)) return "{" + Object.keys(v).sort().map(function (k) { return istr(k) + ":" + ijson(v[k]); }).join(",") + "}";
    return JSON.stringify(v);
  }
  function decimalOf(t) {   // a JSON number token, or Number::toString's digits, as its exact value: "<sign><digits>e<exponent>"
    var m = /^(-?)([0-9]+)(?:\.([0-9]+))?(?:[eE]([+-]?[0-9]+))?$/.exec(t), f = m[3] || "", d = (m[2] + f).replace(/^0+/, ""), e = parseInt(m[4] || "0", 10) - f.length;
    if (!d) return "0";
    var z = /0*$/.exec(d)[0].length;
    return m[1] + d.slice(0, d.length - z) + "e" + (e + z);
  }
  function jsonNumber(t) {   // rapp.py _json_number: §4 (c), the token is the value of its nearest binary64, exactly (0.1 yes, 0.10000000000000001 no)
    var d = Number(t);
    if (!isFinite(d)) return "number token " + t.slice(0, 40) + " is not a finite binary64 value (§4 (c))";
    if (decimalOf(t) !== decimalOf(d === 0 ? "0" : String(d))) return "number token " + t.slice(0, 40) + " does not survive the binary64 round trip (§4 (c))";
    return null;
  }
  function strictJson(u) {   // rapp.py _strict_json: one §4 JSON text, or throws
    if (u.length > 64 * 1024 * 1024) fail("JSON text exceeds the 64 MiB input guard");
    if (u[0] === 0xEF && u[1] === 0xBB && u[2] === 0xBF) fail("JSON text starts with a byte-order mark; §4 refuses it (never strips it)");
    var t; try { t = utf8dec(u); } catch (x) { fail("JSON text is not well-formed UTF-8 (§4)"); }
    var v = JSON.parse(t), stack = [], deep = 0, bad = null, i, j, o, k;
    for (i = 0; i < t.length; i++) {   // JSON.parse keeps the last of two same-named members, and rounds every number: §4 refuses both, so look
      var c = t[i], top = stack[stack.length - 1];   // the first fault in the text, as Python's parser meets them
      if (c === '"') {
        for (j = i + 1; t[j] !== '"'; j += t[j] === "\\" ? 2 : 1);
        if (top && top.keys && top.want) {
          k = JSON.parse(t.slice(i, j + 1)); top.want = false;
          if (top.keys.has(k)) { if (top.dup === null) top.dup = k; } else top.keys.add(k);
        }
        i = j;
      } else if (c === "-" || (c >= "0" && c <= "9")) {
        for (j = i + 1; j < t.length && /[0-9eE.+-]/.test(t[j]); j++);
        if (bad === null) bad = jsonNumber(t.slice(i, j));
        i = j - 1;
      } else if (c === "{" || c === "[") { stack.push(c === "{" ? { keys: new Set(), want: true, dup: null } : {}); deep = Math.max(deep, stack.length); }
      else if (c === "}" || c === "]") {
        o = stack.pop();
        if (o.keys && o.dup !== null && bad === null) bad = "duplicate JSON member: " + o.dup;
      } else if (c === "," && top && top.keys) top.want = true;
    }
    if (bad !== null) fail(bad);
    if (deep > 64) fail("JSON nesting depth exceeds 64 (§4 (d))");
    if (utf8(ijson(v)).length > 1024 * 1024) fail("canonical JSON exceeds the 1 MiB ceiling (§4 (d))");
    return v;
  }
  var CRC_T = null;
  function crc32(b) {
    if (!CRC_T) { CRC_T = []; for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; CRC_T[n] = c >>> 0; } }
    var r = 0xFFFFFFFF; for (var i = 0; i < b.length; i++) r = CRC_T[(r ^ b[i]) & 255] ^ (r >>> 8);
    return (r ^ 0xFFFFFFFF) >>> 0;
  }
  function zipUnpack(b) {   // rapp.py _zip_unpack: the §9.1 container, read field by field (stored, never deflated) -> [[name, octets]]
    function u16(i) { return b[i] | (b[i + 1] << 8); }
    function u32(i) { return (b[i] | (b[i + 1] << 8) | (b[i + 2] << 16)) + b[i + 3] * 16777216; }
    function sig(i, c, d) { return b[i] === 0x50 && b[i + 1] === 0x4b && b[i + 2] === c && b[i + 3] === d; }
    var end = b.length - 22, i;
    if (end < 0 || !sig(end, 5, 6)) {
      for (i = b.length - 4; i >= 0; i--) if (sig(i, 5, 6)) fail("ZIP end record has a comment or octets follow it");
      fail("ZIP end-of-central-directory record is missing");
    }
    var total = u16(end + 10), dsize = u32(end + 12), doff = u32(end + 16);
    if (u16(end + 20)) fail("ZIP archive comment MUST be empty");
    if (u16(end + 4) || u16(end + 6)) fail("ZIP end record disk numbers MUST be 0");
    if (u16(end + 8) !== total) fail("ZIP end record entry counts MUST be equal");
    if (total === 0xFFFF || dsize === 0xFFFFFFFF || doff === 0xFFFFFFFF) fail("ZIP64 records are not a §9.1 container");
    if (doff + dsize !== end) {
      if (end >= 20 && sig(end - 20, 6, 7)) fail("ZIP64 records are not a §9.1 container");
      fail("ZIP central directory MUST end at the end record");
    }
    var out = [], cur = 0, at = doff;
    for (var e = 0; e < total; e++) {
      if (at + 46 > end || !sig(at, 1, 2)) fail("ZIP central directory header is malformed");
      var needed = u16(at + 6), flags = u16(at + 8), method = u16(at + 10), time = u16(at + 12), date = u16(at + 14), crc = u32(at + 16),
          csize = u32(at + 20), size = u32(at + 24), nl = u16(at + 28), xl = u16(at + 30), cl = u16(at + 32), disk = u16(at + 34), off = u32(at + 42);
      var nameB = b.subarray(at + 46, at + 46 + nl);
      at += 46 + nl + xl + cl;
      if (at > end) fail("ZIP central directory header overruns the directory");
      if (flags !== 0x0800) fail("ZIP flags MUST be exactly 0x0800 (UTF-8 name; no data descriptor, no encryption)");
      if (method !== 0) fail("ZIP entries MUST use stored compression (method 0)");
      if (time !== 0 || date !== 0x0021) fail("ZIP entry timestamp MUST be 1980-01-01 00:00:00 (time 0x0000, date 0x0021)");
      if (xl) fail("ZIP entry extra fields MUST be empty");
      if (cl) fail("ZIP file comments MUST be empty");
      if (disk) fail("ZIP disk number start MUST be 0");
      if (csize === 0xFFFFFFFF || size === 0xFFFFFFFF || off === 0xFFFFFFFF) fail("ZIP64 records are not a §9.1 container");
      if (csize !== size) fail("stored ZIP entry sizes differ");
      if (off !== cur) fail("ZIP local records MUST be contiguous, in entry order, from octet 0");
      if (cur + 30 > b.length || !sig(cur, 3, 4)) fail("ZIP local file header is malformed");
      if (u16(cur + 4) !== needed || u16(cur + 6) !== flags || u16(cur + 8) !== method || u16(cur + 10) !== time || u16(cur + 12) !== date ||
          u32(cur + 14) !== crc || u32(cur + 18) !== csize || u32(cur + 22) !== size || u16(cur + 26) !== nl || u16(cur + 28) !== xl)
        fail("ZIP local and central headers MUST hold the same values");
      var start = cur + 30 + nl;
      if (!sameBytes(b.subarray(cur + 30, start), nameB)) fail("ZIP local and central file names differ");
      var data = b.subarray(start, start + size);
      cur = start + size;
      if (cur > doff) fail("ZIP local record overruns the central directory");
      if (crc32(data) !== crc) fail("ZIP entry CRC-32 mismatch");
      var name; try { name = utf8dec(nameB); } catch (x) { fail("ZIP entry name is not UTF-8"); }
      out.push([name, data]);
    }
    if (at !== end) fail("ZIP central directory holds octets beyond its entries");
    if (cur !== doff) fail("ZIP local records MUST end at the central directory");
    return out;
  }
  function eggParts(b) {   // rapp.py read_egg -> [manifest, files]
    if (b[0] !== 0x50 || b[1] !== 0x4b) {
      var jm = strictJson(b);
      if (!sameBytes(b, utf8(ijson(jm)))) fail("JSON egg bytes MUST equal canonical(manifest)");
      return [jm, Object.create(null)];
    }
    var es = zipUnpack(b), names = es.map(function (x) { return x[0]; });
    if (new Set(names).size !== names.length) fail("duplicate ZIP entry");
    if (!names.length || names[0] !== "manifest.json") fail("manifest.json MUST be the first ZIP entry");
    var man = strictJson(es[0][1]);
    if (!sameBytes(es[0][1], utf8(ijson(man)))) fail("manifest.json bytes MUST equal canonical(manifest)");
    var cs = isObj(man) ? man.contents : null;
    if (!Array.isArray(cs)) fail("manifest contents MUST be a list");
    if (!cs.every(function (x) { return isObj(x) && hasKeys(x, ["path", "hash"]) && typeof x.path === "string" && typeof x.hash === "string"; }))
      fail("manifest content descriptors MUST be {path,hash} strings");
    if (names.length !== cs.length + 1 || cs.some(function (x, i) { return names[i + 1] !== x.path; })) fail("ZIP entry order/set does not match manifest contents");
    var files = Object.create(null);
    es.slice(1).forEach(function (x) { files[x[0]] = x[1]; });
    return [man, files];
  }
  var WIN_RESERVED = /^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])$/;
  function pathValid(p) {   // rapp.py _path_valid
    if (typeof p !== "string" || !p || p[0] === "/" || p.indexOf("\\") >= 0 || p !== p.normalize("NFC") || /^[A-Za-z]:/.test(p)) return false;
    return p.split("/").every(function (s) {
      return !(s === "" || s === "." || s === ".." || /[ .]$/.test(s) || s.indexOf(":") >= 0 || /[\x00-\x1f]/.test(s) || WIN_RESERVED.test(s.split(".")[0].toUpperCase()));
    });
  }
  function rappidValid(s) { var m = typeof s === "string" && RAPPID.exec(s); return !!m && m[1].length <= 39 && m[2].length <= 100; }
  function utcValid(t) {   // rapp.py utc_valid (§7.4)
    var m = typeof t === "string" && t.length === 24 && /^([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2}):([0-9]{2})\.[0-9]{3}Z$/.exec(t);
    if (!m) return false;
    var y = +m[1], mo = +m[2], d = +m[3], leap = y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0);
    var days = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
    return mo >= 1 && mo <= 12 && d >= 1 && d <= days[mo - 1] && +m[4] <= 23 && +m[5] <= 59 && +m[6] <= 59;
  }
  function b64uStrict(t) {   // rapp.py _b64url_decode
    if (typeof t !== "string" || t.indexOf("=") >= 0 || !/^[A-Za-z0-9_-]*$/.test(t) || t.length % 4 === 1) fail("base64url value must be unpadded");
    var d = unb64url(t);
    if (b64url(d) !== t) fail("base64url value is not canonical");
    return d;
  }
  function parseDetachedJws(sig) {   // rapp.py parse_detached_jws: its form, never its signature
    var p = sig.split(".");
    if (p.length !== 3 || p[1] !== "") fail("JWS must use detached compact serialization");
    var ho = b64uStrict(p[0]), h = strictJson(ho);
    if (!isObj(h) || !hasKeys(h, ["alg", "b64", "crit", "kid"])) fail("JWS protected header must have exactly alg,b64,crit,kid");
    if (h.alg !== "EdDSA" && h.alg !== "ES256") fail("JWS alg must be EdDSA or ES256");
    if (h.b64 !== false || !Array.isArray(h.crit) || h.crit.length !== 1 || h.crit[0] !== "b64") fail("JWS must use b64=false with crit=['b64']");
    if (!rappidValid(h.kid)) fail("JWS kid must be a valid keyed RAPPID");
    if (!sameBytes(ho, utf8(ijson(h)))) fail("JWS protected header is not canonical");
    if (b64uStrict(p[2]).length !== 64) fail("JWS signature must be exactly 64 octets (§7.5 step 1, §10)");
  }
  function eggVariantWhy(v, m, files) {   // rapp.py _egg_variant_ok, for organism, rapplication and session eggs
    if (v === "organism" || v === "rapplication") {
      if (v === "organism" && !("rappid.json" in files && "soul.md" in files)) return "organism contents MUST include rappid.json + soul.md";
      if (v === "rapplication" && !("rappid.json" in files)) return "rapplication MUST include rappid.json";
      var id; try { id = strictJson(files["rappid.json"]); } catch (x) { return "rappid.json is invalid: " + x.message; }
      if (!isObj(id)) return "rappid.json MUST be an object";
      if ("schema" in id && id.schema !== "rapp/1") return "rappid.json schema, when present, MUST be rapp/1";
      if (id.rappid !== m.rappid) return "rappid.json identity MUST equal manifest.rappid";
      var root = Object.keys(files).filter(function (n) { return n.indexOf("/") < 0 && /\.py$/.test(n); });
      if (v === "rapplication" && (root.length !== 1 || root[0] !== "agent.py")) return "rapplication MUST have exactly one root agent.py";
    } else if (v === "session") {
      var p = m.payload;
      if (!hasKeys(p, ["runtime", "transcript"])) return "session payload MUST be {runtime, transcript}";
      if (typeof p.runtime !== "string" || !Array.isArray(p.transcript)) return "session runtime MUST be text and transcript MUST be an array";
      if (!p.transcript.every(isObj)) return "session transcript entries MUST be objects";
    }
    return null;
  }
  var EGG_VARIANTS = ["organism", "rapplication", "session", "invite", "neighborhood", "estate", "sealed"];
  function readEgg(b) {   // rapp/1 §9.3 steps (0)-(2) -> {manifest, files: {path: Uint8Array}, eggHash}, or throws "not a rapp/1 egg (<step>: <why>)"
    function no(step, why) { fail("not a rapp/1 egg (" + step + ": " + why + ")"); }
    if (b.length > EGG_MAX) fail("a card's egg is at most " + EGG_MAX + " bytes");   // before any parsing: an egg read here is a card's
    var r; try { r = eggParts(b); } catch (x) { no("parse", x.message); }
    var m = r[0], files = r[1], v, cs, paths, i;
    if (!isObj(m) || !hasKeys(m, ["schema", "variant", "rappid", "created_utc", "contents", "payload", "sig"])) no("§9.1", "manifest must have exactly the 7 members");
    if (m.schema !== "rapp/1-egg") no("§9.1", "schema != rapp/1-egg (" + pyStr(m.schema) + ")");
    v = m.variant;
    if (typeof v !== "string" || EGG_VARIANTS.indexOf(v) < 0) no("§9.2", "unknown variant " + pyStr(v));
    if (!rappidValid(m.rappid)) no("§6.1", "bad rappid " + pyStr(m.rappid));
    if (!utcValid(m.created_utc)) no("§7.4", "created_utc not the fixed millisecond form");
    if (!isObj(m.payload)) no("§9.1", "payload not an object");
    if (m.sig !== null) {
      if (typeof m.sig !== "string") no("§10", "sig MUST be null or detached JWS text");
      try { parseDetachedJws(m.sig); } catch (x) { no("§10", "sig is not a §10 detached JWS: " + x.message); }
    }
    cs = m.contents;
    if (!Array.isArray(cs)) no("§9.1", "contents not a list");
    cs.forEach(function (c) {
      if (!isObj(c) || !hasKeys(c, ["path", "hash"]) || typeof c.path !== "string" || typeof c.hash !== "string" || !/^[0-9a-f]{64}$/.test(c.hash))
        no("§9.1", "content descriptor MUST be exactly {path,hash}");
    });
    paths = cs.map(function (c) { return c.path; });
    paths.forEach(function (p) { if (!pathValid(p)) no("§9.1", "bad path grammar: " + p); });
    for (i = 1; i < paths.length; i++) if (byUtf8(paths[i - 1], paths[i]) > 0) no("§9.1", "contents not sorted by path bytes");
    var pathSet = new Set(paths);
    if (pathSet.size !== paths.length) no("§9.1", "duplicate path");
    if (pathSet.has("manifest.json")) no("§9.1", "contents MUST NOT list the root path manifest.json");
    if (v === "session" || v === "invite") {
      if (cs.length) no("§9.1", "JSON variant contents MUST be []");
      if (!sameBytes(b, utf8(ijson(m)))) no("§9.1", "JSON egg serialized form != canonical(manifest)");
    } else {
      if (b[0] !== 0x50 || b[1] !== 0x4b) no("§9.1", "a " + v + " egg MUST be a ZIP container");
      var have = Object.keys(files);
      if (have.length !== paths.length || have.some(function (p) { return !pathSet.has(p); })) no("§9.1", "archive entry set != contents");
      cs.forEach(function (c) { if (hb(files[c.path]) !== c.hash) no("§5", "content hash mismatch: " + c.path); });
    }
    var why = eggVariantWhy(v, m, files);
    if (why) no("§9.2", why);
    var bare = {}; Object.keys(m).forEach(function (k) { if (k !== "sig") bare[k] = m[k]; });
    return { manifest: m, files: files, eggHash: hex(sha256(utf8("rapp/1:egg-manifest\n" + ijson(bare)))) };
  }
  // three.js as a face may carry it (lib/three/*): = cards/vendor/three/PINS.json (a test keeps them equal)
  var THREE_PINS = {"BufferGeometryUtils.js": "7bda2a8ba836b2bcf67cb938d4b9e1bb5d1b1bc616817103ed858c0b58296ce7",
                    "GLTFLoader.js": "532ac726e120039acbcd6cf54328c57acbf7b438176afaa6951257126d11bff1",
                    "LICENSE": "8b378ebe60e2fe500158cb0ac71cb5e8b7d92953c2abcc63a0eb90499653b5bc",
                    "SkeletonUtils.js": "b1632a703206c3d830de9fcbe515696770d04b71a15ee6b50afa6d2c3298c86f",
                    "three.core.js": "613e370f76638fdef83926642bf256dc9615684922de1ce1f63a8583e5d78578",
                    "three.module.js": "104f56145899722094556490d787aae0617cc2fc3382f31df02d724ea1aee341"};
  function cardAgentPath(card) {
    var ps = Object.keys(card.files || {}).filter(function (p) { return /_agent\.py$/.test(p); });
    if (ps.length !== 1) fail("a card's egg holds its one agent: this card has " + ps.length);
    return ps[0];
  }
  function checkCardEgg(b, card, ref) {   // a card's own egg: rapp/1 §9, its pin, its card, its agent, its face, its models, its three.js
    if (b.length > EGG_MAX) fail("a card's egg is at most " + EGG_MAX + " bytes");
    var e = readEgg(b), m = e.manifest, f = e.files;
    var rar = Object.prototype.hasOwnProperty.call(m.payload, "rar") ? m.payload.rar : {};
    if (m.variant !== "rapplication" || !isObj(rar) || rar.card !== card.name) fail("a card's egg is a rapplication egg naming its card");
    if (ref && e.eggHash !== ref.egg_hash) fail("not the egg this face signed");
    if (hex(sha256(f["agent.py"])) !== card.files[cardAgentPath(card)]) fail("a card's egg holds the card's own agent, byte for byte");
    if (!("ui.html" in f) || f["ui.html"].length > UI_MAX) fail("a card's egg has its live face, ui.html, at most " + UI_MAX + " bytes");
    Object.keys(f).forEach(function (p) { if (/\.glb$/.test(p)) checkGlb(f[p]); });
    var three = Object.keys(f).filter(function (p) { return p.indexOf("lib/three/") === 0; }), pinned = Object.keys(THREE_PINS);
    if (three.length && (three.length !== pinned.length ||
        three.some(function (p) { var n = p.slice(10); return !Object.prototype.hasOwnProperty.call(THREE_PINS, n) || hex(sha256(f[p])) !== THREE_PINS[n]; })))
      fail("a face that carries three.js carries the pinned copy, whole (cards/vendor/three)");
    return e;
  }

  // ── The live face (CARDS.md §8.16, rapp-html/1 §14): the artist's ui.html in a frame sandboxed to scripts alone, so
  // it has an origin of its own and can't reach this site's storage (your keys). Its document is this CSP, then its
  // own bytes. It talks to its host as an MCP App (faceAnswer, below), and only to read its card and its egg's files.
  var LIVE_CSP = "default-src 'none'; script-src 'unsafe-inline' blob:; style-src 'unsafe-inline'; img-src data: blob:; media-src data: blob:; " +
                 "font-src data:; worker-src blob:; connect-src blob: data:; form-action 'none'; base-uri 'none'";
  var LIVE_FRAME = "<iframe class='live' sandbox='allow-scripts' referrerpolicy='no-referrer' tabindex='-1' title='the artist&#39;s live face'></iframe>";
  function faceCspHashes(ui) {   // rar_card.face_csp_hashes: a face's inline scripts and styles, as CSP hashes
    var text = utf8dec(ui), sc = {}, st = {}, m;
    function h(t) { return "'sha256-" + b64(sha256(utf8(t))) + "'"; }
    var rs = new RegExp("<" + "script(?![^>]*\\bsrc\\s*=)[^>]*>([\\s\\S]*?)<" + "/script>", "gi"), rt = /<style[^>]*>([\s\S]*?)<\/style>/gi;
    while ((m = rs.exec(text))) sc[h(m[1])] = 1;
    while ((m = rt.exec(text))) st[h(m[1])] = 1;
    function sorted(o) { return Object.keys(o).sort(function (a, b) { return a < b ? -1 : a > b ? 1 : 0; }); }
    return [sorted(sc), sorted(st)];
  }
  function liveDoc(ui) { return "<meta http-equiv=\"Content-Security-Policy\" content=\"" + LIVE_CSP + "\">" + utf8dec(ui); }
  // A card's face is an MCP App (§8.16): the host answers its JSON-RPC over postMessage. It may start (ui/initialize),
  // is told the card (ui/notifications/tool-result, structuredContent {rar: RAR_CARD v1, files: [paths]}) and reads
  // its egg's files (resources/read, rar-egg:///<path>, as base64 blobs). Nothing else: showing a card never runs its agent.
  var FACE_MCP = "2026-01-26", FACE_HIDDEN = { "agent.py": 1, "rappid.json": 1 };
  function faceCard(e, card, f, opts) {
    return { v: "1", seed: String(card.seed), title: String(card.title || ""), wear: wear(proofsOf(card.seed)),
             moment: f && f.painted ? f.painted.layers.moment : "", still: !!(opts && opts.still), neighbors: (opts && opts.neighbors) || [] };
  }
  function faceFiles(e) { return Object.keys(e.files).filter(function (p) { return !FACE_HIDDEN[p]; }).sort(byUtf8); }   // the egg's own order: UTF-8 bytes
  function faceType(p) {
    var x = (p.match(/\.([a-z0-9]+)$/) || [])[1];
    return { glb: "model/gltf-binary", gltf: "model/gltf+json", js: "text/javascript", mjs: "text/javascript", html: "text/html",
             png: "image/png", jpg: "image/jpeg", jpeg: "image/jpeg", webp: "image/webp", json: "application/json" }[x] || "application/octet-stream";
  }
  function faceAnswer(e, m, card, f, opts) {
    if (!m || typeof m !== "object" || m.jsonrpc !== "2.0" || typeof m.method !== "string") return null;
    var p = m.params && typeof m.params === "object" ? m.params : {};
    if (!Object.prototype.hasOwnProperty.call(m, "id")) {   // a notification (no id member; "id": null is still a request): once the face is ready, it is told the card
      if (m.method !== "ui/notifications/initialized") return null;
      return { jsonrpc: "2.0", method: "ui/notifications/tool-result",
               params: { content: [{ type: "text", text: String(card.title || "") }],
                         structuredContent: { rar: faceCard(e, card, f, opts), files: faceFiles(e) } } };
    }
    function ok(r) { return { jsonrpc: "2.0", id: m.id, result: r }; }
    function no(code, why) { return { jsonrpc: "2.0", id: m.id, error: { code: code, message: why } }; }
    if (m.method === "ui/initialize")
      return ok({ protocolVersion: typeof p.protocolVersion === "string" ? p.protocolVersion : FACE_MCP,
                  hostInfo: { name: "RAR cards", version: "1" }, hostCapabilities: {},
                  hostContext: { displayMode: "inline", availableDisplayModes: ["inline"], platform: "web" } });
    if (m.method === "ping") return ok({});
    if (m.method === "resources/read") {
      var uri = String(p.uri || ""), path = uri.indexOf("rar-egg:///") === 0 ? uri.slice(11) : "";
      if (!path || FACE_HIDDEN[path] || !Object.prototype.hasOwnProperty.call(e.files, path)) return no(-32602, "no such file in this card's egg");
      return ok({ contents: [{ uri: uri, mimeType: faceType(path), blob: b64(e.files[path]) }] });
    }
    return no(-32601, "a card's face can't do that");
  }
  var CARRIED_EGGS = {}, EGGS = {};
  function eggOf(win, f, c) {   // the egg a face pins: carried in this file, else from this site; checked either way
    var k = f.egg.egg_hash;
    if (!EGGS[k]) EGGS[k] = (CARRIED_EGGS[k] ? Promise.resolve(CARRIED_EGGS[k]) :
      win.fetch(f.egg.file).then(function (r) { if (!r.ok) throw new Error(f.egg.file + ": " + r.status); return r.arrayBuffer(); })
        .then(function (ab) { return new Uint8Array(ab); })).then(function (b) { return checkCardEgg(b, c, f.egg); });
    return EGGS[k];
  }
  function liveArt(win, f, c, art, grid, link, offline) {
    var frame = null, hear = null, still = !!(win.matchMedia && win.matchMedia("(prefers-reduced-motion: reduce)").matches);
    function start() {
      if (frame) return;
      eggOf(win, f, c).then(function (e) {
        if (frame || (grid && !offline && !link.forced && !art.closest(".face").matches(":hover"))) return;
        art.insertAdjacentHTML("beforeend", LIVE_FRAME); frame = art.lastChild; art.classList.add("living");
        var o = { still: still && !link.forced, neighbors: link.neighbors };
        hear = function (ev) {   // only this face's own frame is heard; an opaque origin is checked by its window
          if (!frame || ev.source !== frame.contentWindow) return;
          var r = faceAnswer(e, ev.data, c, f, o);
          if (r) frame.contentWindow.postMessage(r, "*");
        };
        win.addEventListener("message", hear);
        frame.srcdoc = liveDoc(e.files["ui.html"]);
      }, function () { art.classList.add("liveBad"); });
    }
    function stop() {
      if (hear) { win.removeEventListener("message", hear); hear = null; }
      if (frame) { frame.remove(); frame = null; art.classList.remove("living"); }
    }
    // A host plays it on its own (rapp-html/1 §14.3): in a grid, only the card under the pointer, since browsers run few
    // WebGL scenes at once. An offline card file is not a host: there it plays only when the person asks (§14.2).
    if (!offline && !still) {
      if (grid) {
        art.closest(".face").addEventListener("pointerenter", start);
        art.closest(".face").addEventListener("pointerleave", function () { if (!link.forced) stop(); });
      } else start();
    }
    return { start: start, stop: stop };
  }

  // ── Cards like this one (CARDS.md §8.15)
  var FP_DIM = 48, FP_WEIGHT = { kind: 2, by: 2, type: 3, kw: 3, badge: 1, genre: 3, rtype: 2, world: 2, weather: 2, sky: 1, parallel: 1, frame: 1, foil: 1 };
  function fpTokens(c, f) {
    f = f || {};
    var front = f.front || {}, t = ["kind:" + String(c.kind == null ? "" : c.kind), "by:" + String(c.by == null ? "" : c.by).toLowerCase()];
    (String(front.type_line || "").toLowerCase().match(/[a-z0-9]+/g) || []).forEach(function (w) { t.push("type:" + w); });
    (front.text || []).forEach(function (x) { if (x && typeof x === "object" && x.keyword) t.push("kw:" + String(x.keyword).toLowerCase()); });
    (front.badges || []).forEach(function (b) { t.push("badge:" + String(b).toLowerCase()); });
    if (f.genre) { t.push("genre:" + f.genre.split("/")[0], "genre:" + f.genre, "rtype:" + rarType(f.genre)); }
    if (f.painted) {
      var L = f.painted.layers, k = conditions(c.seed, L.moment, L.weather);
      t.push("world:" + k.world, "weather:" + k.weather, "sky:" + k.sky);
    }
    if (f.parallel && typeof f.parallel === "object") t.push("parallel:" + f.parallel.name);
    t.push("frame:" + String(f.frame || "plain"), "foil:" + String(f.foil || "none"));
    return t;
  }
  function fingerprint(c, f) {
    var v = [], i;
    for (i = 0; i < FP_DIM + 3; i++) v.push(0);
    fpTokens(c, f).forEach(function (tok) {
      var h = sha256(utf8("rar/fp\n" + tok)), w = FP_WEIGHT[tok.split(":")[0]];
      v[(h[0] * 16777216 + h[1] * 65536 + h[2] * 256 + h[3]) % FP_DIM] += w || 1;
    });
    var front = (f && f.front) || {}, st = front.stats && typeof front.stats === "object" ? front.stats : {};
    if (/^\d+$/.test(String(st.hp == null ? "" : st.hp))) v[FP_DIM] = Math.floor(parseInt(st.hp, 10) / 30);
    var m = /^(\d{1,2})\/(\d{1,2})$/.exec(String(front.corner == null ? "" : front.corner));
    if (m) { v[FP_DIM + 1] = parseInt(m[1], 10); v[FP_DIM + 2] = parseInt(m[2], 10); }
    return v;
  }
  function like(target, items, n) {   // items [[card, face]] -> [[distance, name]], nearest first
    var a = fingerprint(target[0], target[1]), out = [];
    items.forEach(function (it) {
      if (it[0].name === target[0].name) return;
      var b = fingerprint(it[0], it[1]), d = 0;
      for (var i = 0; i < a.length; i++) d += (a[i] - b[i]) * (a[i] - b[i]);
      out.push([d, it[0].name]);
    });
    out.sort(function (x, y) { return x[0] - y[0] || (x[1] < y[1] ? -1 : x[1] > y[1] ? 1 : 0); });
    return out.slice(0, n == null ? 10 : n);
  }

  // ── Scratch-off (optional, off unless turned on): a silver surface over a card's front, scratched away with a
  // finger to reveal it. The browser remembers each card once revealed, so it's only ever scratched once.
  var SCRATCH = "rar.scratch", SCRATCHED = "rar.scratched.";
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { return null; } }
  function scratchOn() { return ls(SCRATCH) === "on"; }
  function scratchSet(on) { ls(SCRATCH, on ? "on" : null); }
  function scratchCover(el, c, pr, box) {
    var state = { on: false }, credit = box.querySelector(".credit");
    if (credit) {
      credit.insertAdjacentHTML("beforeend", " \u00b7 <a href='#' class='scratchToggle'>scratch-off " + (scratchOn() ? "on" : "off") + "</a>");
      credit.querySelector(".scratchToggle").onclick = function (e) { e.preventDefault(); scratchSet(!scratchOn()); this.textContent = "scratch-off " + (scratchOn() ? "on" : "off"); };
    }
    if (!scratchOn() || ls(SCRATCHED + c.seed) || typeof el.querySelector !== "function") return state;
    var front = el.querySelector(".front"), cv = el.ownerDocument.createElement("canvas"), g = cv.getContext && cv.getContext("2d");
    if (!g) return state;
    state.on = true;
    cv.className = "scratch"; front.appendChild(cv);
    var W = 300, H = 420, d = sha256(utf8("rar/2 scratch\0" + c.seed)), drawn = 0;
    cv.width = W; cv.height = H;
    var grad = g.createLinearGradient(0, 0, W, H);
    grad.addColorStop(0, "#9aa1a8"); grad.addColorStop(0.45, "#e4e7ea"); grad.addColorStop(0.55, "#b9bec4"); grad.addColorStop(1, "#7d838a");
    g.fillStyle = grad; g.fillRect(0, 0, W, H);
    for (var i = 0; i < 32; i++) {                       // this card's own foil grain, from its seed
      g.fillStyle = "rgba(255,255,255," + (0.05 + d[i] / 2550) + ")";
      g.beginPath(); g.arc((d[i] * 37 + i * 61) % W, (d[(i + 7) % 32] * 53 + i * 29) % H, 6 + d[(i + 3) % 32] % 22, 0, 7); g.fill();
    }
    g.fillStyle = "#3d434a"; g.textAlign = "center"; g.font = "700 22px -apple-system, sans-serif";
    g.fillText("SCRATCH TO REVEAL", W / 2, H / 2 - 6);
    g.font = "600 13px -apple-system, sans-serif"; g.fillText(c.title.slice(0, 34), W / 2, H / 2 + 18);
    g.globalCompositeOperation = "destination-out";
    function at(e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * W / r.width, (e.clientY - r.top) * H / r.height]; }
    var down = false, last = null;
    function scratch(e) {
      if (!down) return;
      e.preventDefault(); e.stopPropagation();
      var p = at(e);
      g.lineWidth = 34; g.lineCap = "round";
      g.beginPath(); g.moveTo((last || p)[0], (last || p)[1]); g.lineTo(p[0], p[1]); g.stroke();
      last = p;
      if (++drawn % 12 === 0) check();
    }
    function check() {
      var px = g.getImageData(0, 0, W, H).data, clear = 0;
      for (var i = 3; i < px.length; i += 64) if (px[i] === 0) clear++;
      if (clear / (px.length / 64) < 0.55) return;
      ls(SCRATCHED + c.seed, "1");
      cv.classList.add("gone"); state.on = false; state.at = Date.now();
      if (el._reveal) el._reveal();
      setTimeout(function () { cv.remove(); }, 700);
    }
    cv.addEventListener("pointerdown", function (e) { down = true; last = null; cv.setPointerCapture && cv.setPointerCapture(e.pointerId); scratch(e); });
    cv.addEventListener("pointermove", scratch);
    cv.addEventListener("pointerup", function () { down = false; last = null; check(); });
    cv.addEventListener("click", function (e) { e.stopPropagation(); });
    return state;
  }

  // ── Artist art: on unless turned off (kept as `rar.art`). Off, every card's front is RAR's standard one, drawn
  // from the card's own record, so every card looks alike. The back is RAR's either way.
  var ART = "rar.art";
  function artOn() { return ls(ART) !== "off"; }
  function artSet(on) { ls(ART, on ? null : "off"); }
  function emblem(seed) {   // a small sigil from the seed, in RAR gold: the standard front's picture
    var d = sha256(utf8("rar/2 emblem\0" + seed)), cells = "";
    for (var y = 0; y < 7; y++) for (var x = 0; x < 4; x++) if (d[y * 4 + x] & 1) {
      cells += "<rect x='" + (x * 10 + 20) + "' y='" + (y * 10 + 15) + "' width='9' height='9' rx='2'/>";
      if (x) cells += "<rect x='" + (80 - x * 10) + "' y='" + (y * 10 + 15) + "' width='9' height='9' rx='2'/>";
    }
    return "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' fill='#14110c'/>" +
           "<circle cx='50' cy='50' r='46' fill='none' stroke='#b8975a' stroke-width='1.5'/><g fill='#e3c15a'>" + cells + "</g></svg>";
  }
  function standardFace(c, f) {
    return { face: "rar-face/1", pack: "standard", card: c.name, title: "RAR standard", artist: "RAR", license: "MIT",
             palette: { ink: "#efe6cf", paper: "#1b1813", accent: "#e3c15a", frame: "#b8975a" }, frame: "gilt", foil: "none",
             front: { subtitle: (c.kind === "made" ? "Made" : c.kind.charAt(0).toUpperCase() + c.kind.slice(1)) + (c.version ? " \u00b7 v" + c.version : ""),
                      type_line: "by " + c.by, text: [{ keyword: "", text: str(c.what).length > 150 ? str(c.what).slice(0, 147).replace(/\s+\S*$/, "") + "\u2026" : str(c.what) }],
                      badges: [c.kind === "made" ? "MADE" : "RAR"], art: { svg: emblem(c.seed) } }, edition: f && f.edition };
  }

  // ── Light: what makes a card look real in the hand (after the grail's holo card). A pointer, a finger or the
  // phone's tilt sets --mx/--my/--angle; every frame the card eases 18% of the way there, so the light moves like
  // liquid. Four see-through layers answer it: a glare that follows the light, a prism band that turns with it,
  // a fresnel glow at the edges and fine diffraction lines; the art slides a few pixels the other way and the
  // card tips a few degrees, so it has depth. Nothing moves for people who ask for reduced motion.
  var LIGHT = "<div class='glare'></div><div class='prism'></div><div class='fresnel'></div><div class='lines'></div>";
  var motion = null;   // the phone's tilt, shared by every card on the page
  function light(el, covered) {
    var win = el.ownerDocument.defaultView;
    if (!win || !win.requestAnimationFrame || (win.matchMedia && win.matchMedia("(prefers-reduced-motion: reduce)").matches)) return;
    var at = { x: 0.5, y: 0.5 }, to = { x: 0.5, y: 0.5 }, raf = 0, live = false;
    function paint() {
      at.x += (to.x - at.x) * 0.18; at.y += (to.y - at.y) * 0.18;
      var st = el.style;
      st.setProperty("--mx", (at.x * 100).toFixed(1) + "%"); st.setProperty("--my", (at.y * 100).toFixed(1) + "%");
      st.setProperty("--px", at.x.toFixed(3)); st.setProperty("--py", at.y.toFixed(3));
      st.setProperty("--angle", (Math.atan2(at.y - 0.5, at.x - 0.5) * 180 / Math.PI).toFixed(1) + "deg");
      st.setProperty("--rx", ((0.5 - at.y) * 16).toFixed(2) + "deg"); st.setProperty("--ry", ((at.x - 0.5) * 16).toFixed(2) + "deg");
      raf = Math.abs(to.x - at.x) + Math.abs(to.y - at.y) > 0.002 ? win.requestAnimationFrame(paint) : 0;
    }
    function aim(x, y, on) {
      to.x = Math.max(0, Math.min(1, x)); to.y = Math.max(0, Math.min(1, y));
      if (on !== live) { live = on; el.classList.toggle("lit", on); }
      if (!raf) raf = win.requestAnimationFrame(paint);
    }
    el.addEventListener("pointermove", function (e) {
      if (covered.on) return;
      var r = el.getBoundingClientRect(); aim((e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height, true);
    });
    el.addEventListener("pointerleave", function () { aim(0.5, 0.5, false); });
    // the phone's tilt: iOS asks once, on the first tap of any card
    function tilt(e) { if (!covered.on && e.gamma != null) aim(0.5 + e.gamma / 70, 0.5 + (e.beta - 35) / 70, true); }
    var D = win.DeviceOrientationEvent;
    if (D) {
      if (typeof D.requestPermission === "function") {
        el.addEventListener("click", function () {
          if (motion) return;
          motion = "asking";
          D.requestPermission().then(function (r) { motion = r; if (r === "granted") win.addEventListener("deviceorientation", tilt); }, function () { motion = "no"; });
        });
      } else win.addEventListener("deviceorientation", tilt);
      if (motion === "granted") win.addEventListener("deviceorientation", tilt);
    }
    el._reveal = function () {   // the moment a scratch-off comes away: one sweep of light across the card
      el.classList.remove("reveal"); void el.offsetWidth; el.classList.add("reveal");
    };
  }

  // ── Lenticular (§8.6 MIRROR): a second cut, from the far side of the same sheet, shown as the card tilts.
  function lenticularCut(w, h, cut) {
    return { x: cut.x >= (w - cut.w) / 2 ? 0 : w - cut.w, y: cut.y, w: cut.w, h: cut.h };
  }
  // ── Glyphs (UV ink, seen only under UV light): a card's chant in RAR's own script, one glyph per letter, three strokes on a 3×3 grid.
  var GLYPHS = {};
  function glyph(ch) {
    if (GLYPHS[ch]) return GLYPHS[ch];
    var d = sha256(utf8("rar/2 glyph\0" + ch)), path = "";
    for (var k = 0; k < 3; k++) {
      var a = d[k * 2] % 9, b = d[k * 2 + 1] % 9; if (a === b) b = (b + 4) % 9;
      path += "M" + (a % 3) * 4 + " " + Math.floor(a / 3) * 4 + "L" + (b % 3) * 4 + " " + Math.floor(b / 3) * 4;
    }
    return (GLYPHS[ch] = path);
  }
  function glyphSvg(words) {
    var rows = words.map(function (w, r) {
      return w.split("").map(function (ch, k) { return "<path transform='translate(" + (k * 12 + 2) + " " + (r * 13 + 2) + ")' d='" + glyph(ch) + "'/>"; }).join("");
    }).join("");
    var wide = Math.max.apply(null, words.map(function (w) { return w.length; })) * 12 + 2;
    return "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 " + wide + " " + (words.length * 13 + 2) + "'><g fill='none' stroke='#d6b8ff' stroke-width='1.3' stroke-linecap='round'>" + rows + "</g></svg>";
  }
  // ── Etched foil: the holo shows only along the art's own lines, found by a Sobel pass over the stamped picture.
  function etch(el, src) {
    var doc = el.ownerDocument, img = new doc.defaultView.Image();
    img.onload = function () {
      var W = 150, H = 210, cv = doc.createElement("canvas"), g = cv.getContext && cv.getContext("2d");
      if (!g) return;
      cv.width = W; cv.height = H; g.drawImage(img, 0, 0, W, H);
      var px = g.getImageData(0, 0, W, H), d = px.data, lum = new Float32Array(W * H), x, y;
      for (var i = 0; i < W * H; i++) lum[i] = 0.3 * d[i * 4] + 0.59 * d[i * 4 + 1] + 0.11 * d[i * 4 + 2];
      for (y = 0; y < H; y++) for (x = 0; x < W; x++) {
        var o = y * W + x, gx = 0, gy = 0;
        if (x > 0 && y > 0 && x < W - 1 && y < H - 1) {
          gx = lum[o - W + 1] + 2 * lum[o + 1] + lum[o + W + 1] - lum[o - W - 1] - 2 * lum[o - 1] - lum[o + W - 1];
          gy = lum[o + W - 1] + 2 * lum[o + W] + lum[o + W + 1] - lum[o - W - 1] - 2 * lum[o - W] - lum[o - W + 1];
        }
        var m = Math.min(255, Math.sqrt(gx * gx + gy * gy) * 1.4);
        d[o * 4] = d[o * 4 + 1] = d[o * 4 + 2] = 255; d[o * 4 + 3] = m > 40 ? m : 0;
      }
      g.putImageData(px, 0, 0);
      var layer = el.querySelector(".etch"), url = cv.toDataURL("image/png");
      if (layer) { layer.style.webkitMaskImage = layer.style.maskImage = "url(" + url + ")"; }
    };
    img.src = src;
  }
  // ── The slab: an appraisal's report, with the card in a graded case. Measurements are drawn magnified 40×.
  function slab(box, el, c) {
    var a = appraise(c.seed), old = box.querySelector(".appraisal");
    if (old) { old.remove(); box.querySelector(".slablabel").remove(); el.classList.remove("inslab"); return; }
    var mag = function (v) { return (v - 50) * 4; };   // 40× of a hair's width, on a 100-wide drawing
    var diagram = "<svg viewBox='0 0 120 160' class='centering'><rect x='10' y='10' width='100' height='140' rx='6' fill='none' stroke='#9aa' stroke-width='1'/>" +
      "<rect x='" + (18 + mag(a.centering.lr[0]) / 4) + "' y='" + (18 + mag(a.centering.tb[0]) / 4) + "' width='84' height='124' rx='4' fill='none' stroke='#e3c15a' stroke-width='1.2'/>" +
      "<text x='60' y='158' font-size='7' fill='#9aa' text-anchor='middle'>border, magnified 40×</text></svg>";
    box.querySelector(".face").insertAdjacentHTML("beforebegin", "<div class='slablabel'><b>RAR APPRAISAL</b><span>" + esc(c.title) +
      "</span><span class='g'>" + a.grade + " " + esc(a.label) + (a.error ? " · ERROR" : "") + "</span><span>CERT " + a.cert + "</span><span class='pop'></span></div>");
    if (typeof fetch === "function") fetch("../api/v1/pop.json").then(function (r) { return r.ok ? r.json() : null; }).then(function (p) {   // the pop report, when online
      var row = p && p.cards.filter(function (r) { return r.card === c.name; })[0], el2 = box.querySelector(".slablabel .pop");
      if (row && el2) el2.textContent = "POP " + row.pop + " \u00b7 " + row.tier + (row.parallel ? " " + row.parallel : "");
    }).catch(function () {});
    el.classList.add("inslab");
    var rows = [["Centering, left / right", a.centering.lr.join(" / ")], ["Centering, top / bottom", a.centering.tb.join(" / ")],
                ["Corners", a.corners], ["Edges", a.edges], ["Surface", a.surface], ["Ink density", a.ink.toFixed(3)],
                ["Finding", a.misprint ? a.misprint + (a.error ? " (an error card)" : "") : "none"]];
    box.querySelector(".credit").insertAdjacentHTML("beforebegin", "<div class='appraisal'>" + diagram + "<table>" +
      rows.map(function (r) { return "<tr><td>" + esc(r[0]) + "</td><td>" + esc(String(r[1])) + "</td></tr>"; }).join("") +
      "</table><p class='note'>Measured under magnification: none of this shows on the card itself. Cert " + a.cert +
      " is this card's own; anyone can measure it again and get the same.</p></div>");
  }

  // ── UV ink: printed on every card, seen only under UV light: what the card is and how it was made.
  function uvLines(c, f) {
    var l = ["RAR \u00b7 SEED " + c.seed];
    if (f.painted && f.painted.layers) l.push("PAINTED " + f.painted.layers.moment + " \u00b7 " + f.painted.layers.weather);
    if (typeof f.genre === "string") l.push("GENRE " + f.genre.toUpperCase());
    if (f.edition && typeof f.edition.sig === "string") l.push("SIG " + hex(sha256(utf8(f.edition.sig))).slice(0, 16).toUpperCase());
    l.push("CERT " + appraise(c.seed).cert);
    return l;
  }
  // ── Proofs (§8.11), checked here with WebCrypto: shape, card, rappid = its key, and the signature.
  var PROOFS = {}, PROOF_KINDS = { "auto": ["by"], "game-used": ["at", "of", "passed", "run", "source"], "stats": ["at", "judged", "trust"],
    "battle": ["against", "at", "judge", "task", "won"], "moment": ["at", "feeling", "place"], "visited": ["at", "poi", "world"],
    "held": ["at", "poi", "world"], "owner": ["at", "from", "to"], "prophecy": ["opens", "sealed"], "discovered": ["at", "species"],
    "witness": ["at", "deck", "id"], "earned": ["at", "deck", "id"] };
  function addProof(p) { if (p && typeof p.card === "string") { (PROOFS[p.card] = PROOFS[p.card] || []).push(p); } }
  function proofsOf(seed) { return (PROOFS[String(seed)] || []).slice(); }
  // ── rapp/1 identity and signatures (SPEC §6.2, §10) with RAR's quantum-safe half (CARDS.md §8.12) ──────────
  var RAPPID = /^rappid:@([a-z0-9]+(?:-[a-z0-9]+)*)\/([a-z0-9]+(?:-[a-z0-9]+)*):([0-9a-f]{64})$/, PQ_TAG = utf8("rar-pq/1\n");
  function cat(a, b) { var o = new Uint8Array(a.length + b.length); o.set(a); o.set(b, a.length); return o; }
  function rappidTail(spki) { return hex(sha256(cat(utf8("rapp/1:rappid\n"), spki))); }
  // Mint once (§6.2): the tail is Hb("rapp/1:rappid", SPKI). Store what this returns and reuse it; never mint again.
  function mintRappid(owner, slug, spki) {
    var r = "rappid:@" + owner + "/" + slug + ":" + rappidTail(spki);
    if (!RAPPID.test(r) || owner.length > 39 || slug.length > 100) throw new Error("owner or slug violates the RAPPID grammar");
    return r;
  }
  function rappidIsKey(rappid, spki) { var m = RAPPID.exec(rappid || ""); return !!m && m[1].length <= 39 && m[2].length <= 100 && m[3] === rappidTail(spki); }
  function unsigned(o) { var v = {}; Object.keys(o).forEach(function (k) { if (k !== "sig" && k !== "pqsig") v[k] = o[k]; }); return v; }
  function jwsProtected(alg, kid) { return b64u(utf8(canonical({ alg: alg, b64: false, crit: ["b64"], kid: kid }))); }
  function jwsInput(prot, value) { return utf8(prot + "." + canonical(value)); }
  function proofMessage(p) { return jwsInput(p.sig.split(".")[0], unsigned(p)); }
  // A §10 detached JWS over value by kid (whose tail must be Hb(spki)), then the ML-DSA-65 half when pq is given.
  // -> Promise<true | "ecdsa-only" (this browser can't check ML-DSA) | false>. Never rejects.
  function verifySigned(value, sig, spkiB64, kid, pqB64, pqsigB64) {
    try {
      var parts = String(sig).split("."), spki = unb64url(spkiB64);
      if (parts.length !== 3 || parts[1] !== "" || !rappidIsKey(kid, spki)) return Promise.resolve(false);
      var hb = unb64url(parts[0]), htxt = ""; for (var i = 0; i < hb.length; i++) htxt += String.fromCharCode(hb[i]);
      var h = JSON.parse(htxt), raw = unb64url(parts[2]);
      if (Object.keys(h).sort().join(",") !== "alg,b64,crit,kid" || h.b64 !== false || JSON.stringify(h.crit) !== '["b64"]' || h.kid !== kid ||
          htxt !== canonical(h) || (h.alg !== "ES256" && h.alg !== "EdDSA") || raw.length !== 64) return Promise.resolve(false);
      var sub = subtle(), input = jwsInput(parts[0], value);
      var algo = h.alg === "ES256" ? { name: "ECDSA", namedCurve: "P-256" } : { name: "Ed25519" };
      var classic = sub.importKey("spki", spki, algo, false, ["verify"]).then(function (k) {
        return sub.verify(h.alg === "ES256" ? { name: "ECDSA", hash: "SHA-256" } : { name: "Ed25519" }, k, raw, input);
      }).catch(function () { return false; });
      var pq = !pqB64 ? Promise.resolve(true) : !pqsigB64 ? Promise.resolve(false) :
        sub.importKey("raw-public", unb64url(pqB64), { name: "ML-DSA-65" }, false, ["verify"])
          .then(function (k) { return sub.verify({ name: "ML-DSA-65" }, k, unb64url(pqsigB64), cat(PQ_TAG, input)); })
          .catch(function () { return "unchecked"; });   // no ML-DSA in this browser: it says so instead of passing it
      return Promise.all([classic, pq]).then(function (r) { return r[0] === true && r[1] !== false ? (r[1] === true ? true : "ecdsa-only") : false; });
    } catch (e) { return Promise.resolve(false); }
  }
  function b64u(b) { return b64(b).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
  function shortRappid(r) { var m = RAPPID.exec(r || ""); return m ? m[2] + "\u00b7" + m[3].slice(0, 6) : String(r).slice(0, 12); }
  function verifyProof(p, seed) {
    try {
      var keys = Object.keys(p).sort().join(","), kind = PROOF_KINDS[p.kind];
      if ((keys !== "body,card,kind,proof,rappid,sig,spki" && keys !== "body,card,kind,pq,pqsig,proof,rappid,sig,spki") || p.proof !== "rar-proof/1" || p.card !== String(seed) || !kind) return Promise.resolve(false);
      if (Object.keys(p.body).sort().join(",") !== kind.join(",") || kind.some(function (k) { var v = p.body[k]; return typeof v !== "string" || !v || v.length > 300; }))
        return Promise.resolve(false);
      return verifySigned(unsigned(p), p.sig, p.spki, p.rappid, p.pq || null, p.pqsig || null);
    } catch (e) { return Promise.resolve(false); }
  }
  var PROOF_BADGE = { "auto": function (b) { return "AUTO \u00b7 " + b.by; }, "game-used": function (b) { return "GAME-USED " + b.passed + "/" + b.of; },
    "stats": function (b) { return "TRUST " + b.trust + " \u00b7 JUDGED " + b.judged; }, "battle": function (b) { return (b.won === "yes" ? "WON" : b.won === "draw" ? "DREW" : "LOST") + " vs " + b.against; },
    "moment": function (b) { return "CAUGHT \u00b7 " + b.place; }, "visited": function (b) { return "VISITED " + b.poi; }, "held": function (b) { return "HELD " + b.poi; },
    "owner": function (b) { return "HAND \u2192 " + shortRappid(b.to); }, "prophecy": function (b) { return "PROPHECY \u00b7 opens " + b.opens; },
    "discovered": function (b) { return "DISCOVERER \u00b7 " + b.species; },
    "witness": function (b) { return "WITNESSED \u00b7 " + b.id; }, "earned": function (b) { return "EARNED \u00b7 " + b.id; } };
  function showProofs(box, el, c) {   // a badge for each proof that checks, and nothing for one that doesn't
    var pbox = box.querySelector(".proofs");
    proofsOf(c.seed).forEach(function (p) {
      verifyProof(p, c.seed).then(function (ok) {
        if (!ok || !pbox) return;
        var b = el.ownerDocument.createElement("span"), qs = ok === true && !!p.pq;
        b.className = "proof k-" + p.kind; b.textContent = PROOF_BADGE[p.kind](p.body) + " \u2713" + (qs ? " \u269b" : "");
        b.title = "Signed by " + p.rappid + (qs ? " (quantum-safe: ECDSA and ML-DSA-65 both check)" : ok === "ecdsa-only" ? " (this browser can't check its quantum-safe half)" : " (not quantum-safe)");
        pbox.appendChild(b);
      });
    });
  }
  function myRappid() { try { return localStorage.getItem("rar.rappid") || ""; } catch (e) { return ""; } }
  // drawFace(box, card, face or null, link): the card, front and back. Tap turns it over.
  // opts.grid: the card in a grid. At a glance it shows its art, title, number and corner; the rest of its words slide
  // up over the art when the pointer rests on it (or on a first tap, on touch), and its links sit in a bar below.
  function drawFace(box, c, f, link, opts) {
    var grid = !!(opts && opts.grid), offline = !!box.ownerDocument.getElementById("rapp-html-" + "manifest");   // inside a .card.html
    var artist = f, plain = !!f && !artOn();
    if (plain) f = standardFace(c, f);
    var doc = box.ownerDocument, pr = print(c.seed);
    // The back is RAR's and the same on every card (CARDS.md §8): no face changes it.
    var backSide = "<div class='side back rarback'><div class='bmark'>RAR</div>" +
      "<div class='bqr'><img alt='QR code for this card' src='data:image/svg+xml;base64," + b64(utf8(qrSvg(link))) + "'></div>" +
      "<div class='bscan'>Scan to open &amp; summon \u00b7 " + esc(BigInt(c.seed).toString(16).slice(0, 7)) + "</div>" +
      "<div class='btitle'>" + esc(c.title) + "</div>" +
      (function () { var h = home(c.seed); return "<div class='bhome'>HOME \u00b7 " + esc(RARS.worlds[h.world].name) + " \u00b7 " + esc(h.cell) + "</div>"; })() +
      (c.chant && /^(agent|stack|made)$/.test(c.kind) ? "<img class='bglyph' alt='' src='data:image/svg+xml;base64," + b64(utf8(glyphSvg(String(c.chant).split(" ")))) + "'>" : "") +
      "</div>";
    if (!f) {
      box.innerHTML = "<div class='face frame-plain' role='button' tabindex='0' aria-label='" + esc(c.title) + "'><div class='turn'>" +
        backSide + "</div></div><div class='proofs'></div>";
      box.querySelector(".back").style.transform = "none";
      showProofs(box, box.querySelector(".face"), c);
      return;
    }
    var front = f.front || {}, fa = frontArt(c, f, front.art) || holoUrl(c, f), fa2 = front.art2 && paintedOn() ? artUrl(front.art2) : null;
    var rr = null; try { rr = f.painted ? timeRarity(f.painted.layers.moment, f.painted.layers.weather) : null; } catch (e) { rr = null; }
    var st = front.stats && typeof front.stats === "object" ? front.stats : null;
    var mark = (rr ? "<b class='rsym' title='" + esc(rr.tier.toLowerCase()) + "'>" + { COMMON: "\u25cf", UNCOMMON: "\u25c6", RARE: "\u2605", MYTHIC: "\u2726" }[rr.tier] + "</b> " : "") +
      (typeof f.number === "string" ? "<span class='fnum'>" + esc(f.number) + "</span> " : "") +
      (f.parallel && typeof f.parallel.serial === "string" ? "<span class='fpar par-" + esc(String(f.parallel.name).toLowerCase()) + "'>" +
        esc(f.parallel.serial === "1/1" ? "1 OF 1" : f.parallel.serial) + "</span> " : "");
    var frame = FRAMES[f.frame] ? f.frame : "plain", foil = FOILS[f.foil] ? f.foil : "none", full = frame === "full";
    var rar = null; try { if (f.painted) { var cn = conditions(c.seed, f.painted.layers.moment, f.painted.layers.weather); rar = species(cn); rar.type = rarType(f.genre); } } catch (e) { rar = null; }
    var evo = st && st.evolves ? "<div class='fevo'>Evolves from " + esc(str(st.evolves)) + "</div>" : "";
    var info = (grid ? evo : "") + (front.type_line ? "<div class='ftype'>" + esc(str(front.type_line)) + "</div>" : "") +
      (rar ? "<div class='frar'><b>\u2116" + rar.no + "</b> " + esc(rar.name) + " <span class='rtype t-" + rar.type + "'>" + rar.type.toUpperCase() + "</span></div>" : "") +
      "<div class='ftext'>" + (Array.isArray(front.text) ? front.text.slice(0, 4).map(function (t) {
        return "<div>" + (t && t.keyword ? "<b>" + esc(str(t.keyword)) + ":</b> " : "") + esc(str(t && t.text)) + "</div>"; }).join("") : "") +
      (front.flavor ? "<div class='fflavor'>" + esc(str(front.flavor)) + "</div>" : "") + "</div>" +
      (st && Array.isArray(st.needs) && st.needs.length ? "<div class='fneeds'>Needs " + esc(st.needs.slice(0, 3).map(str).join(", ")) + "</div>" : "");
    var words = (grid ? "<div class='finfo'>" + info + "</div>" : info) + "<div class='ffoot'><span>" + mark + esc((Array.isArray(front.badges) ? front.badges.slice(0, 4).map(str) : []).join(" • ")) + "</span>" +
      (front.corner ? "<span class='fcorner'>" + esc(str(front.corner)) + "</span>" : "") + "</div>";
    box.classList.toggle("cardcell", grid);
    box.innerHTML = "<div class='face frame-" + frame + " foil-" + foil + (grid ? " grid" : "") + "' role='button' tabindex='0' aria-label='" +
      esc(c.title) + (grid ? ". Point at it to read it; tap to turn it over.'" : ". Tap to turn the card over.'") + "><div class='turn'>" +
      "<div class='side front'>" + (full && fa ? "<img class='fbg' alt='' src='" + fa + "'>" : "") +
        (full && fa2 ? "<img class='fbg lent' alt='' src='" + fa2 + "'>" : "") + LIGHT +
        (full && foil === "holo" && fa ? "<div class='etch'></div>" : "") +
        "<div class='fhead'>" + (st && st.hp ? "<div class='fhp'>HP <b>" + esc(String(st.hp)) + "</b></div>" : "") + "<div class='ftitle'>" + esc(c.title) + "</div>" +
        (front.subtitle ? "<div class='fsub'>" + esc(str(front.subtitle)) + "</div>" : "") +
        (grid ? "" : evo) + "</div>" +
        "<div class='fart'>" + (!full && fa ? "<img alt='' src='" + fa + "'>" : "") + (!full && fa2 ? "<img class='lent' alt='' src='" + fa2 + "'>" : "") +
          (!full && foil === "holo" && fa ? "<div class='etch'></div>" : "") + "</div>" +
        "<div class='uvink' aria-hidden='true'>" + uvLines(c, f).map(function (l) { return "<div>" + esc(l) + "</div>"; }).join("") + "</div>" +
        (full ? "<div class='flow'>" + words + "</div>" : words) + "</div>" +
      backSide +
      "</div><div class='foil'></div></div>" +
      (grid ? "<p class='note credit gridbar'><a class='openIt' href='index.html#" + esc(String(link).split("#")[1] || "") + "'>open</a> \u00b7 " :
        "<p class='note credit'>Face: <b>" + esc(str(f.title)) + "</b> by " + esc(str(f.artist)) + " · " + esc(str(f.license)) + " · tap the card to turn it over \u00b7 ") +
      (f.egg && f.egg.size_cm && !offline ? "<a href='#' class='in3d'>3D \u00b7 AR</a> \u00b7 " : "") + (f.egg ? "<a href='#' class='liveIt'>animate</a> \u00b7 " : "") +
      "<a href='#' class='uvToggle'>UV light</a> \u00b7 <a href='#' class='appraiseIt'>appraise</a> \u00b7 <a href='#' class='cryIt'>cry</a></p>" +
      "<div class='proofs'></div>";
    var el = box.querySelector(".face"), pal = f.palette || {};
    ["ink", "paper", "accent", "frame"].forEach(function (k) { if (HEX.test(pal[k] || "")) el.style.setProperty("--" + k, pal[k]); });
    // the print never shows: its quirks are only for an appraisal (slab) to measure
    box.querySelector(".uvToggle").onclick = function (e) { e.preventDefault(); el.classList.toggle("uv"); };
    box.querySelector(".appraiseIt").onclick = function (e) { e.preventDefault(); slab(box, el, c); };
    box.querySelector(".cryIt").onclick = function (e) { e.preventDefault(); playCry(c.seed); };
    if (rar) el.querySelector(".front").setAttribute("title", rar.lore);
    var me = myRappid();
    if (me && shiny(c.seed, me)) { el.classList.add("shiny"); el.querySelector(".ffoot span").insertAdjacentHTML("afterbegin", "<b class='fshiny'>\u2727 SHINY</b> "); }
    showProofs(box, el, c);
    if (foil === "holo" && fa) etch(el, fa);
    var credit0 = box.querySelector(".credit");
    if (credit0) {
      if (plain) credit0.innerHTML = "Artist art is off: every card looks alike. ";
      credit0.insertAdjacentHTML("beforeend", " \u00b7 <a href='#' class='artToggle'>artist art " + (plain ? "off" : "on") + "</a>");
      credit0.querySelector(".artToggle").onclick = function (e) { e.preventDefault(); artSet(plain); drawFace(box, c, artist, link); };
      if (front.art && typeof front.art.svg !== "string") {   // only a card with a painted picture has this switch
        credit0.insertAdjacentHTML("beforeend", " \u00b7 <a href='#' class='paintedToggle'>painted art " + (paintedOn() ? "on" : "off") + "</a>");
        credit0.querySelector(".paintedToggle").onclick = function (e) { e.preventDefault(); paintedSet(!paintedOn()); drawFace(box, c, artist, link); };
      }
    }
    if (artist && artist.edition) checkEdition(c.seed, artist).then(function (key) {
      var credit = box.querySelector(".credit");
      if (!key) { if (credit) credit.insertAdjacentHTML("beforeend", "<br><span class='warn'>Its edition mark isn't signed by RAR, so it isn't shown.</span>"); return; }
      var fr = el.querySelector(".front"), seal = el.ownerDocument.createElement("div");
      seal.className = "seal"; seal.title = "Signed by RAR";
      seal.innerHTML = "<b>" + esc(key.name.toUpperCase()) + "</b>"; seal.setAttribute("aria-label", key.title + ", signed by RAR");
      fr.insertBefore(seal, fr.querySelector(".scratch"));   // under the scratch-off, if it's still on
      if (credit) credit.insertAdjacentHTML("afterbegin", grid
        ? "<span class='good' title='" + esc(key.title) + ", signed by RAR" + (key.quantumSafe ? " (quantum-safe)" : "") + "'>" + esc(key.name.toUpperCase()) + " \u2713" + (key.quantumSafe ? " \u269b" : "") + "</span> \u00b7 "
        : "<span class='good'>" + esc(key.title) + ", signed by RAR \u2713" + (key.quantumSafe ? " \u269b quantum-safe" : "") + "</span><br>");
    });
    var covered = scratchCover(el, c, pr, box);
    light(el, covered);
    var liveArtEl = f && f.egg && box.querySelector(".front .fart");
    if (liveArtEl) {
      if (grid) {   // a live card in a grid: its art plays under the pointer; its words come up from the lower part
        el.classList.add("hasLive");
        el.addEventListener("pointermove", function (e) { var r = el.getBoundingClientRect(); el.classList.toggle("read", (e.clientY - r.top) / r.height > 0.58); });
        el.addEventListener("pointerleave", function () { el.classList.remove("read"); });
      }
      var liveLink = { forced: false, neighbors: (opts && opts.neighbors) || [] }, lt = box.querySelector(".liveIt"),
          live = liveArt(el.ownerDocument.defaultView, f, c, liveArtEl, grid, liveLink, offline);
      if (lt) lt.onclick = function (e) { e.preventDefault(); liveLink.forced = !liveLink.forced; lt.textContent = liveLink.forced ? "still" : "animate"; if (liveLink.forced) live.start(); else live.stop(); };
    }
    var in3d = box.querySelector(".in3d");
    if (in3d) in3d.onclick = function (e) {
      e.preventDefault();
      var art = box.querySelector(".front .fart") || box.querySelector(".front");
      if (art.querySelector("iframe")) return;
      art.innerHTML = "<iframe class='model3d' title='" + esc(c.title) + " in 3D' allow='xr-spatial-tracking; fullscreen' src='model.html#p=" +
        encodeURIComponent(f.pack) + "&c=" + encodeURIComponent(cardId(c)) + "&w=" + wear(proofsOf(c.seed)) + "'></iframe>";
      el.classList.add("has3d");
    };
    var touch = !!(el.ownerDocument.defaultView && el.ownerDocument.defaultView.matchMedia && el.ownerDocument.defaultView.matchMedia("(hover: none)").matches);
    function turn() {   // not the scratch's last stroke
      if (covered.on || covered.at > Date.now() - 900) return;
      if (grid && touch && !el.classList.contains("peek")) { el.classList.add("peek"); return; }   // on touch: read first, then turn
      el.classList.remove("peek");
      el.classList.add("turning"); el.classList.toggle("flipped");
      setTimeout(function () { el.classList.remove("turning"); }, 750);
    }
    el.onclick = turn; el.onkeydown = function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); turn(); } };
  }

  // ── Stamping cards out of one sheet (CARDS.md §8.1). The image model paints one large sheet; fixed rules do
  // the rest. Card n of a print run is cut from the sheet at a place and zoom set by the sheet's own fingerprint
  // and n, so every card of a run is a different cut, and anyone holding the sheet can cut it again and check.
  // The cut is scaled to 750×1050, saved as JPEG of at most 120 KB, and the card's colors are read from its pixels.
  var STAMP = { width: 750, height: 1050, ask: "1536x1024", max: 120000, run: 6 };
  // ── The prompt (CARDS.md §8.5): seven layers in a fixed order, the same as rar_card.py compose_prompt.
  var PROMPT_ORDER = ["rar", "series", "genre", "subgenre", "card", "moment", "weather"];
  var PROMPT_LABELS = { series: "Series", genre: "Genre", subgenre: "Sub-genre", card: "This card",
                        moment: "Painted at", weather: "Weather where it was painted" };
  var RAR_PROMPT = "A wide, richly detailed illustration for a set of RAR trading cards, full bleed edge to edge, with " +
    "interesting details spread across the whole picture so any part of it could be a card. No text, no " +
    "letters, no numbers, no logos, no border, no frame.";
  function composePrompt(layers) {
    var ok = layers && Object.keys(layers).length === PROMPT_ORDER.length && PROMPT_ORDER.every(function (k) {
      return typeof layers[k] === "string" && layers[k].length > 0 && layers[k].length <= 700; });
    if (!ok) throw new Error("a prompt needs all seven layers: " + PROMPT_ORDER.join(", "));
    return PROMPT_ORDER.map(function (k) { return k === "rar" ? layers[k] : PROMPT_LABELS[k] + ": " + layers[k]; }).join("\n");
  }
  var WMO = [[0, 1, "clear skies"], [2, 3, "clouds"], [45, 48, "fog"], [51, 57, "drizzle"], [61, 67, "rain"], [71, 77, "snow"],
             [80, 82, "rain showers"], [85, 86, "snow showers"], [95, 99, "a thunderstorm"]];
  function weatherWords(code, tempC) {
    code = parseInt(code, 10); if (isNaN(code)) return "unknown";
    var w = WMO.filter(function (r) { return r[0] <= code && code <= r[1]; })[0];
    if (!w) return "unknown";
    return w[2] + (typeof tempC === "number" && isFinite(tempC) ? ", " + pyRound(tempC) + "\u00b0C" : "");
  }
  function pyRound(x) {   // Python's round(): halves go to the even neighbour
    var f = Math.floor(x), d = x - f;
    return d > 0.5 || (d === 0.5 && f % 2 !== 0) ? f + 1 : f;
  }
  // ── Rarity from the moment (CARDS.md §8.6): rar_card.py time_rarity, rule for rule.
  // ── Rars (§12): rar_card.py home, sky, moon, weather_bucket, conditions, species_key, shiny and cry, the same.
  function hr(tag, parts) { return sha256(utf8("rar/2 " + tag + "\u0000" + parts.map(String).join("\u0000"))); }
  function u32(h, i) { return ((h[i] * 16777216) + (h[i + 1] << 16) + (h[i + 2] << 8) + h[i + 3]) / 4294967296; }
  function pad(x, w) { var t = Math.abs(x).toFixed(2); while (t.length < w) t = "0" + t; return t; }
  function home(seed) {
    var h = hr("home", [seed]), lat = Math.asin(2 * u32(h, 0) - 1) * 180 / Math.PI, lng = u32(h, 4) * 360 - 180;
    var clat = Math.floor(lat * 2) / 2 + 0.25, clng = Math.floor(lng * 2) / 2 + 0.25, n = h[8];
    var world = n < 205 ? "earth" : n < 235 ? "mars" : "simulation";
    return { world: world, cell: (clat >= 0 ? "N" : "S") + pad(clat, 5) + " " + (clng >= 0 ? "E" : "W") + pad(clng, 6),
             lat: clat.toFixed(2), lng: clng.toFixed(2) };
  }
  function sky(at, lng) {
    var m = /^\d{4}-\d\d-\d\dT(\d\d):(\d\d)Z$/.exec(at), x = +m[1] + +m[2] / 60 + parseFloat(lng) / 15, hour = ((x % 24) + 24) % 24;
    return hour >= 5 && hour < 7 ? "dawn" : hour >= 7 && hour < 17 ? "day" : hour >= 17 && hour < 19 ? "dusk" : "night";
  }
  function moon(at) {
    var m = /^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)Z$/.exec(at), t = Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5], 0) / 1000;
    var age = (((t - NEW_MOON) / 86400) % SYNODIC + SYNODIC) % SYNODIC;
    return age < 1.85 || age > SYNODIC - 1.85 ? "new" : Math.abs(age - SYNODIC / 2) < 1.85 ? "full" : age < SYNODIC / 2 ? "waxing" : "waning";
  }
  var BUCKETS = [["storm", ["thunder", "hail"]], ["snow", ["snow"]], ["rain", ["rain", "drizzle", "shower"]], ["fog", ["fog", "mist"]],
                 ["cloud", ["cloud", "overcast"]], ["clear", ["clear", "sun", "fair"]]];
  function weatherBucket(words) {
    var w = String(words).toLowerCase();
    for (var i = 0; i < BUCKETS.length; i++) if (BUCKETS[i][1].some(function (k) { return w.indexOf(k) >= 0; })) return BUCKETS[i][0];
    return "unknown";
  }
  function conditions(seed, at, weather) {
    var hm = home(seed);
    return { world: hm.world, cell: hm.cell, sky: sky(at, hm.lng), moon: moon(at), weather: weatherBucket(weather) };
  }
  var RARS = {"rars":"rar-species/1","about":"Every moment leaves something behind, and Rars are what's left. A species is a family (its world and weather) in a form (its sky and moon). CARDS.md section 12.3.","worlds":{"earth":{"name":"Earth","families":[{"weather":"storm","name":"Voltgrub","lore":"Nests in thunderheads; its shell holds the last flash it saw."},{"weather":"snow","name":"Hushfawn","lore":"Walks the first snow so lightly it leaves no prints, only quiet."},{"weather":"rain","name":"Pattermole","lore":"Keeps time on rooftops; every drop it hears becomes a memory."},{"weather":"fog","name":"Murkwisp","lore":"Lives in the inch between seeing and not; remembers what fog hid."},{"weather":"cloud","name":"Greyloft","lore":"Drifts above crowds, collecting the sighs no one heard."},{"weather":"clear","name":"Glintkin","lore":"Hatches in plain light; the brighter the day, the louder it hums."},{"weather":"unknown","name":"Driftling","lore":"Born where no one checked the sky; nobody knows its weather, not even it."}]},"mars":{"name":"Mars","families":[{"weather":"storm","name":"Dustwyrm","lore":"Rides the planet-wide storms; its scales are red grit and static."},{"weather":"snow","name":"Frostmite","lore":"Grows in carbon-dioxide frost and sublimates when it is happy."},{"weather":"rain","name":"Echoseep","lore":"Remembers water Mars has not had for three billion years."},{"weather":"fog","name":"Dawnveil","lore":"Hangs in the thin morning haze of the canyons."},{"weather":"cloud","name":"Iceplume","lore":"Follows the high blue clouds of water ice at sunset."},{"weather":"clear","name":"Rustling","lore":"Basks in the pale sun; rattles when a rover passes."},{"weather":"unknown","name":"Olymbit","lore":"Lives at the top of the tallest mountain, above the weather."}]},"simulation":{"name":"The Simulation","families":[{"weather":"storm","name":"Glitchwing","lore":"Flies through stack traces; leaves a trail of red text."},{"weather":"snow","name":"Noisefleck","lore":"Made of render noise; every one is different, like snow."},{"weather":"rain","name":"Packetfall","lore":"Rains down in bursts; arrives out of order and does not mind."},{"weather":"fog","name":"Blurmote","lore":"Lives in the low-resolution edge of the world, unloaded."},{"weather":"cloud","name":"Cachewisp","lore":"Remembers everything until it is told to forget."},{"weather":"clear","name":"Pixelkit","lore":"Wakes when the frame is clean; one perfect pixel at a time."},{"weather":"unknown","name":"Nullkin","lore":"Undefined. Returns nothing, yet it is somehow here."}]}},"forms":{"dawn/new":"New-moon Dawn","dawn/waxing":"Waxing Dawn","dawn/full":"Full-moon Dawn","dawn/waning":"Waning Dawn","day/new":"New-moon Day","day/waxing":"Waxing Day","day/full":"Full-moon Day","day/waning":"Waning Day","dusk/new":"New-moon Dusk","dusk/waxing":"Waxing Dusk","dusk/full":"Full-moon Dusk","dusk/waning":"Waning Dusk","night/new":"New-moon Night","night/waxing":"Waxing Night","night/full":"Full-moon Night","night/waning":"Waning Night"},"types":["awe","joy","calm","courage","wonder","longing","grief","first"],"genre_type":{"business":"courage","finance":"calm","productivity":"joy","developer-tools":"wonder","graphics-design":"awe","education":"first","books":"longing","news":"awe","utilities":"calm","lifestyle":"joy","entertainment":"wonder"}};   // = cards/rars.json (a test keeps them equal)
  function species(c) {
    var worlds = Object.keys(RARS.worlds), fams = [], forms = Object.keys(RARS.forms), fi = -1;
    worlds.forEach(function (w) { RARS.worlds[w].families.forEach(function (f) { fams.push([w, f]); }); });
    fams.forEach(function (x, i) { if (fi < 0 && x[0] === c.world && x[1].weather === c.weather) fi = i; });
    var oi = forms.indexOf(c.sky + "/" + c.moon), n = String(fi * forms.length + oi + 1);
    while (n.length < 3) n = "0" + n;
    return { no: n, name: RARS.forms[forms[oi]] + " " + fams[fi][1].name, family: fams[fi][1].name, lore: fams[fi][1].lore };
  }
  function rarType(genre, feeling) {
    var f = String(feeling || "").toLowerCase(), hit = RARS.types.filter(function (x) { return f.indexOf(x) >= 0; })[0];
    return hit || RARS.genre_type[String(genre || "").split("/")[0]] || "wonder";
  }
  function speciesKey(c) { return [c.world, c.sky, c.moon, c.weather].join("/"); }
  function deckSeed(deckId, id) {   // a deck card's seed (§12.12): rar_card.py deck_seed, the same
    var h = hr("deck", [deckId, id]), v = BigInt(0);
    for (var i = 0; i < 8; i++) v = v * BigInt(256) + BigInt(h[i]);
    return v.toString();
  }
  function shiny(seed, rappid) { var h = hr("shiny", [seed, rappid]); return h[0] * 256 + h[1] < 16; }
  var STEPS = [[1, 1], [9, 8], [5, 4], [4, 3], [3, 2], [5, 3], [15, 8], [2, 1]], WAVES = ["sine", "triangle", "square", "sawtooth"];
  function cry(seed) {
    var h = hr("cry", [seed]), base = 180 + h[0] * 2, notes = [];
    for (var i = 0; i < 5; i++) { var st = STEPS[h[1 + i] % 8]; notes.push({ hz: String(Math.floor(base * st[0] / st[1])), ms: String(60 + h[6 + i] % 120) }); }
    return { wave: WAVES[h[11] % 4], notes: notes };
  }
  function playCry(seed) {   // the page plays a Rar's cry on the rip; quiet, short
    var A = typeof window !== "undefined" && (window.AudioContext || window.webkitAudioContext); if (!A) return;
    var c = cry(seed), ctx = new A(), t = ctx.currentTime;
    c.notes.forEach(function (n) {
      var o = ctx.createOscillator(), g = ctx.createGain(), d = +n.ms / 1000;
      o.type = c.wave; o.frequency.value = +n.hz; g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.12, t + 0.01);
      g.gain.exponentialRampToValueAtTime(0.0001, t + d); o.connect(g); g.connect(ctx.destination); o.start(t); o.stop(t + d + 0.02); t += d;
    });
    setTimeout(function () { ctx.close(); }, 1500);
  }
  var SYNODIC = 29.530588853, NEW_MOON = 947182440, TIERS = ["COMMON", "UNCOMMON", "RARE", "MYTHIC"];
  function timeRarity(at, weather) {
    var m = /^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)Z$/.exec(String(at));
    if (!m) throw new Error("a moment is YYYY-MM-DDTHH:MMZ");
    var y = +m[1], mo = +m[2], d = +m[3], hh = +m[4], mm = +m[5], w = String(weather || "unknown");
    var days = (Date.UTC(y, mo - 1, d, hh, mm, 0) / 1000 - NEW_MOON) / 86400;
    var phase = (((days % SYNODIC) + SYNODIC) % SYNODIC) / SYNODIC, hhmm = m[4] + m[5];
    var marks = [["FULL ART", mm % 2 === 1], ["ON THE HOUR", mm === 0], ["MIRROR", hhmm === hhmm.split("").reverse().join("")],
                 ["MIDNIGHT", hh === 0], ["TWIN DATE", d === mo], ["FULL MOON", Math.abs(phase - 0.5) * SYNODIC <= 0.75],
                 ["STORM", w.indexOf("thunderstorm") >= 0 || w.indexOf("snow") >= 0]]
      .filter(function (x) { return x[1]; }).map(function (x) { return x[0]; });
    var tier = TIERS[Math.min(marks.length, 3)];
    return { tier: tier, marks: marks, frame: marks.indexOf("FULL ART") >= 0 ? "full" : "gilt",
             foil: { MYTHIC: "holo", RARE: "holo", UNCOMMON: "shimmer" }[tier] || "none" };
  }
  // ── Numbered parallels (§8.9): rar_card.py parallel_of, the same.
  function parallelOf(at) {
    var m = +/^\d{4}-\d\d-\d\dT\d\d:(\d\d)Z$/.exec(String(at))[1];
    return m === 59 ? "BLACK" : m % 15 === 7 ? "GOLD" : m % 10 === 3 ? "SILVER" : null;
  }
  function moment(d) { return (d || new Date()).toISOString().slice(0, 16) + "Z"; }
  // sheetHex: SHA-256 of the sheet's bytes, in hex; n: 1-based place in the run. -> {x, y, w, h} in sheet pixels.
  function stampCut(w, h, sheetHex, n) {
    if (!/^[0-9a-f]{64}$/.test(sheetHex) || !(n >= 1)) throw new Error("a cut needs the sheet's fingerprint and the card's number");
    var d = sha256(utf8("rar/2 stamp\0" + sheetHex + "\0" + n));
    function u(i) { return (d[i] * 256 + d[i + 1]) / 65536; }
    var zoom = 1 + u(0) * 0.06;                                     // 1.00 to 1.06: always the heart of the picture
    var ch = Math.floor(Math.min(h, w * 7 / 5) / zoom), cw = Math.floor(ch * 5 / 7);
    function at(room, size, v) { return Math.max(0, Math.min(room, Math.floor(room / 2 + (v * 2 - 1) * 0.02 * size))); }
    return { x: at(w - cw, cw, u(2)), y: at(h - ch, ch, u(4)), w: cw, h: ch };   // centered, give or take 2%
  }
  function hex6(r, g, b) { return "#" + [r, g, b].map(function (v) { return ("0" + Math.max(0, Math.min(255, Math.round(v))).toString(16)).slice(-2); }).join(""); }
  // rgba: the stamped picture's pixels (Uint8ClampedArray, w*h*4). -> {paper, ink, accent, frame}, each #rrggbb.
  function stampPalette(rgba, w, h) {
    var low = [0, 0, 0, 0], best = [];
    for (var y = 0; y < h; y += 4) for (var x = 0; x < w; x += 4) {
      var i = (y * w + x) * 4, r = rgba[i], g = rgba[i + 1], b = rgba[i + 2];
      if (y >= h * 2 / 3) { low[0] += r; low[1] += g; low[2] += b; low[3]++; }
      var mx = Math.max(r, g, b), mn = Math.min(r, g, b);
      best.push([(mx - mn) * 1000 + mx, r, g, b]);   // most colorful first, then brightest
    }
    best.sort(function (a, b) { return b[0] - a[0] || b[1] - a[1] || b[2] - a[2] || b[3] - a[3]; });
    var top = best.slice(0, Math.max(1, Math.floor(best.length / 20))), acc = [0, 0, 0];
    top.forEach(function (t) { acc[0] += t[1]; acc[1] += t[2]; acc[2] += t[3]; });
    var n = top.length, paper = [low[0] / low[3] * 0.45, low[1] / low[3] * 0.45, low[2] / low[3] * 0.45];
    var accent = [acc[0] / n, acc[1] / n, acc[2] / n];
    var lum = function (c) { return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
    if (lum(accent) < 110) accent = accent.map(function (v) { return v + (255 - v) * 0.45; });
    return { paper: hex6(paper[0], paper[1], paper[2]), ink: lum(paper) < 120 ? "#f4f1ea" : "#16130f",
             accent: hex6(accent[0], accent[1], accent[2]),
             frame: hex6((accent[0] + paper[0]) / 2, (accent[1] + paper[1]) / 2, (accent[2] + paper[2]) / 2) };
  }
  // In a browser: the sheet (Blob or File) and n of a run -> Promise<{jpeg, palette, stamp: {sheet, n, of, cut}}>.
  function stamp(blob, n, of, doc, at) {   // at: a cut to use instead of card n's (a lenticular second cut)
    doc = doc || document;
    return blob.arrayBuffer().then(function (buf) {
      var sheet = hex(sha256(new Uint8Array(buf)));
      return new Promise(function (ok, no) {
        var img = new Image(), url = URL.createObjectURL(blob);
        img.onload = function () {
          URL.revokeObjectURL(url);
          var cut = at ? at(img.naturalWidth, img.naturalHeight, stampCut(img.naturalWidth, img.naturalHeight, sheet, n)) : stampCut(img.naturalWidth, img.naturalHeight, sheet, n), cv = doc.createElement("canvas");
          cv.width = STAMP.width; cv.height = STAMP.height;
          var g = cv.getContext("2d");
          g.imageSmoothingQuality = "high";
          g.drawImage(img, cut.x, cut.y, cut.w, cut.h, 0, 0, STAMP.width, STAMP.height);
          var palette = stampPalette(g.getImageData(0, 0, STAMP.width, STAMP.height).data, STAMP.width, STAMP.height);
          (function tryAt(q) {
            cv.toBlob(function (out) {
              if (!out) return no(new Error("this browser couldn't save the picture"));
              if (out.size > STAMP.max && q > 0.4) return tryAt(Math.round((q - 0.08) * 100) / 100);
              out.arrayBuffer().then(function (b) {
                ok({ jpeg: new Uint8Array(b), palette: palette, cut: cut,
                     stamp: { sheet: sheet, n: String(n), of: String(of || n), cut: [cut.x, cut.y, cut.w, cut.h].join(",") } });
              });
            }, "image/jpeg", q);
          })(0.82);
        };
        img.onerror = function () { URL.revokeObjectURL(url); no(new Error("that isn't a picture this browser can read")); };
        img.src = url;
      });
    });
  }

  return { artOn: artOn, artSet: artSet, standardFace: standardFace, scratchOn: scratchOn, scratchSet: scratchSet, checkEdition: checkEdition, editionValue: editionValue, arScene: arScene, liveDoc: liveDoc, LIVE_CSP: LIVE_CSP, LIVE_FRAME: LIVE_FRAME, readEgg: readEgg, checkCardEgg: checkCardEgg, faceCspHashes: faceCspHashes, faceAnswer: faceAnswer, cardText: cardText, utf8dec: utf8dec, wear: wear, checkGlb: checkGlb, checkModelBytes: checkModelBytes, fingerprint: fingerprint, fpTokens: fpTokens, like: like, FP_DIM: FP_DIM, baseCard: baseCard, asciiCard: asciiCard, wrapText: wrapText, ASCII_W: ASCII_W, light: light, verifySigned: verifySigned, mintRappid: mintRappid, rappidIsKey: rappidIsKey, jwsProtected: jwsProtected, jwsInput: jwsInput, unsigned: unsigned, PQ_TAG: PQ_TAG, cat: cat, shortRappid: shortRappid, EDITION_KEYS: EDITION_KEYS, drawFace: drawFace, cardId: cardId, artUrl: artUrl, print: print, appraise: appraise, lenticularCut: lenticularCut, glyphSvg: glyphSvg, STAMP: STAMP, composePrompt: composePrompt, PROMPT_ORDER: PROMPT_ORDER, RAR_PROMPT: RAR_PROMPT, weatherWords: weatherWords, moment: moment, timeRarity: timeRarity, parallelOf: parallelOf, home: home, sky: sky, moon: moon, weatherBucket: weatherBucket, conditions: conditions, speciesKey: speciesKey, deckSeed: deckSeed, hr: hr, verifyProof: verifyProof, addProof: addProof, proofsOf: proofsOf, proofMessage: proofMessage, b64u: b64u, species: species, rarType: rarType, RARS: RARS, shiny: shiny, cry: cry, playCry: playCry, stampCut: stampCut, stampPalette: stampPalette, stamp: stamp, madeSeed: madeSeed, mint: mint, slug: slug, WORDLIST_SHA256: WORDLIST_SHA256, PAGE: PAGE, setWords: setWords, readChant: readChant, chantOf: chantOf,
           seedOf: seedOf, publicSeed: publicSeed, publicLink: publicLink, parseLink: parseLink, b64url: b64url,
           unb64url: unb64url, provePublic: provePublic, unlock: unlock, sha256: sha256, scrypt: derive, scryptAsync: deriveAsync,
           hex: hex, utf8: utf8, canonical: canonical, b64: b64, hb: hb, cartridge: cartridge, allHere: allHere, carried: carried, qr: qr, qrSvg: qrSvg };
})();
if (typeof module !== "undefined") module.exports = RarCard;
