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
    if (w.length !== 7) throw new Error("a chant is exactly seven words, not " + w.length);
    if (INDEX) { var bad = w.filter(function (x) { return !(x in INDEX); }); if (bad.length) throw new Error("not chant words: " + bad.join(", ")); }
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
    }).then(function (raw) { return new Uint8Array(raw); }, function () { throw new Error("this chant doesn't open this card"); });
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
  function cartridge(pageText, card, files, orientation, face) {
    var online = "connect-src 'self' " + "https://raw.githubusercontent.com", at = SC + ">\n// ── card.js ──";   // in pieces: the page holds each once
    if (pageText.split(online).length !== 2 || pageText.split(at).length !== 2) throw new Error("not the RAR card page");
    var paths = Object.keys(card.files);
    if (Object.keys(files).length !== paths.length) throw new Error("the files don't match the card");
    paths.forEach(function (p) { if (!files[p] || hex(sha256(files[p])) !== card.files[p]) throw new Error("the files don't match the card's fingerprints"); });
    if (!card.title || /</.test(card.title)) throw new Error("a card title can't hold '<'");
    var page = pageText.replace(online, "connect-src 'none'").replace(at,
      SC + ' type="application/json" id="rar-card">' + dataJson(card) + ESC + "\n" +
      SC + ' type="application/json" id="rar-words">' + dataJson(WORDS) + ESC + "\n" + at);
    var pageBytes = utf8(page), label = { schema: "rapp-application/1.0", id: "rar_card", name: card.title, ui: "index.html" }, parts = [];
    var py = card.kind === "agent" ? paths.filter(function (p) { return /\.py$/.test(p); }) : [];
    if (py.length === 1) { label.agent = py[0].split("/").pop(); var one = {}; one[label.agent] = files[py[0]]; parts.push(["agent", card.title, one]); }
    var app = {};
    app["rar_card/manifest.json"] = utf8(canonical(label));
    app["page.json"] = utf8(canonical({ hash: hb(pageBytes), network: [], peers: false, unused: CARTRIDGE_UNUSED.slice().sort(byUtf8) }));
    paths.forEach(function (p) { app["rar_card/files/" + p] = files[p]; });
    if (face) app["rar_card/face.json"] = face;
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
  // In a cartridge: the files it carries, each checked against the manifest's fingerprint. {path: Uint8Array};
  // its face, if it carries one, is under the key "" + "rar_card/face.json" in carried.face.
  function carried(doc) {
    var m = doc.getElementById("rapp-html-" + "manifest");
    if (!m) return null;
    var man = JSON.parse(m.textContent), out = {}, face = null;
    man.parts.forEach(function (part, pi) {
      if (part.kind !== "application") return;
      part.files.forEach(function (f, fi) {
        if (f.path !== "rar_card/face.json" && f.path.indexOf("rar_card/files/") !== 0) return;
        var el = doc.getElementById("rapp-html-file-" + pi + "-" + fi), bytes = unb64url(el.textContent.replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_"));
        if (hb(bytes) !== f.hash) throw new Error(f.path + " doesn't match this file's own manifest");
        if (f.path === "rar_card/face.json") face = bytes; else out[f.path.slice("rar_card/files/".length)] = bytes;
      });
    });
    return { files: out, face: face };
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

  return { WORDLIST_SHA256: WORDLIST_SHA256, PAGE: PAGE, setWords: setWords, readChant: readChant, chantOf: chantOf,
           seedOf: seedOf, publicSeed: publicSeed, publicLink: publicLink, parseLink: parseLink, b64url: b64url,
           unb64url: unb64url, provePublic: provePublic, unlock: unlock, sha256: sha256, scrypt: derive, scryptAsync: deriveAsync,
           hex: hex, utf8: utf8, canonical: canonical, b64: b64, hb: hb, cartridge: cartridge, carried: carried, qr: qr, qrSvg: qrSvg };
})();
if (typeof module !== "undefined") module.exports = RarCard;
