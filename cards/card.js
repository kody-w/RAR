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
  function publicLink(seed, catalog) { var w = chantOf(seed).join("-"); return catalog ? PAGE + "#t/" + catalog + "/" + w : PAGE + "#p/" + w; }
  // -> {kind: "public"|"team"|"sealed", ...}. Takes a full link or its fragment; old s.html links too.
  function parseLink(link) {
    var at = link.indexOf("#"), page = at < 0 ? "" : link.slice(0, at), frag = at < 0 ? link : link.slice(at + 1);
    if (/s\.html$/.test(page) || /^(\d+|stack=.+|chant=.+)$/.test(frag)) {
      if (/^\d+$/.test(frag)) return { kind: "public", seed: BigInt(frag), legacy: true };
      if (frag.indexOf("chant=") === 0) return { kind: "public", seed: seedOf(decodeURIComponent(frag.slice(6))), legacy: true };
      if (frag.indexOf("stack=") === 0) return { kind: "public", stack: decodeURIComponent(frag.slice(6)), legacy: true };
    }
    var slash = frag.indexOf("/"), head = frag.slice(0, slash), rest = frag.slice(slash + 1), p = rest.split("/");
    if (slash > 0 && head === "p") return { kind: "public", seed: seedOf(rest) };
    if (slash > 0 && head === "t" && p.length === 3) return { kind: "team", catalog: p[0] + "/" + p[1], seed: seedOf(p[2]) };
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
  function cartridge(pageText, card, files, orientation) {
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
  // In a cartridge: the files it carries, each checked against the manifest's fingerprint. {path: Uint8Array}
  function carried(doc) {
    var m = doc.getElementById("rapp-html-" + "manifest");
    if (!m) return null;
    var man = JSON.parse(m.textContent), out = {};
    man.parts.forEach(function (part, pi) {
      if (part.kind !== "application") return;
      part.files.forEach(function (f, fi) {
        if (f.path.indexOf("rar_card/files/") !== 0) return;
        var el = doc.getElementById("rapp-html-file-" + pi + "-" + fi), bytes = unb64url(el.textContent.replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_"));
        if (hb(bytes) !== f.hash) throw new Error(f.path + " doesn't match this file's own manifest");
        out[f.path.slice("rar_card/files/".length)] = bytes;
      });
    });
    return out;
  }

  return { WORDLIST_SHA256: WORDLIST_SHA256, PAGE: PAGE, setWords: setWords, readChant: readChant, chantOf: chantOf,
           seedOf: seedOf, publicSeed: publicSeed, publicLink: publicLink, parseLink: parseLink, b64url: b64url,
           unb64url: unb64url, provePublic: provePublic, unlock: unlock, sha256: sha256, scrypt: derive, scryptAsync: deriveAsync,
           hex: hex, utf8: utf8, canonical: canonical, b64: b64, hb: hb, cartridge: cartridge, carried: carried };
})();
if (typeof module !== "undefined") module.exports = RarCard;
