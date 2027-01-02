// The page cards/creatures.html: camera or photo in, the creature on top of it, the chant, and sheets to print. Nothing here is stored or sent.
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); }, canvas = $("picture"), g = canvas.getContext("2d", { willReadFrequently: true });
  var video = null, stream = null, seen = null, seenAt = 0, woke = 0, held = {}, link = null, key = null, still = null, awake = false;
  var small = document.createElement("canvas"), sg = small.getContext("2d", { willReadFrequently: true });

  if (window.top !== window) { document.body.textContent = "Open this page by itself."; return; }   // another page around it could read along

  function say(t) { $("say").textContent = t; }
  function look(source, w, h, most) {   // -> what Creature.read says, in the source's own points
    var f = Math.min(1, (most || 1000) / Math.max(w, h)); small.width = Math.round(w * f); small.height = Math.round(h * f); sg.drawImage(source, 0, 0, small.width, small.height);
    var got = Creature.read(sg.getImageData(0, 0, small.width, small.height)); if (!got) return null;
    return { text: got.text, size: got.size, at: function (x, y) { var p = got.at(x, y); return [p[0] / f, p[1] / f]; } };
  }
  // The creature stands on the folded sheet, as tall as the code. Its facets unfold one after the other.
  function draw(now) {
    if (!seen) return;
    var look = Creature.looks(seen.text), n = seen.size, foot = seen.at(n / 2, n * 0.92), left = seen.at(0, n / 2), right = seen.at(n, n / 2), wide = Math.hypot(right[0] - left[0], right[1] - left[1]);
    var locked = held.sheets && !awake, paint = Creature.PAINTS[awake ? "gold" : look.paint], s = wide / 190, t = (now - woke) / 1000, sway = Math.sin(now / 700) * (locked ? 0.01 : 0.05), still_ = matchMedia("(prefers-reduced-motion: reduce)").matches; if (still_) { t = 9; sway = 0; }
    g.save(); g.fillStyle = "rgba(1,4,9,.45)"; g.beginPath(); g.ellipse(foot[0], foot[1], 62 * s, 12 * s, 0, 0, 7); g.fill();
    g.translate(foot[0], foot[1]); g.transform(1, 0, sway, 1, 0, 0); g.scale(s, s); g.lineJoin = "round"; g.lineWidth = 0.8; g.globalAlpha = locked ? 0.8 : 1;
    Creature.SHAPES[look.shape].forEach(function (f, i) {
      var grow = Math.max(0, Math.min(1, t * 2.2 - i * 0.12)); if (!grow) return; var mx = 0, k = 0; for (var j = 1; j < f.length; j += 2) { mx += f[j]; k++; } mx /= k;
      g.beginPath(); for (j = 1; j < f.length; j += 2) g.lineTo(mx + (f[j] - mx) * grow, (f[j + 1] - 134) * (0.4 + 0.6 * grow)); g.closePath(); g.fillStyle = paint[f[0] + 1]; g.strokeStyle = paint[0]; g.fill(); g.stroke();
    });
    g.restore();
  }
  function met(got) {
    var it = Creature.understand(got.text);
    if (!it) { say("That is a QR code, but no creature."); return false; }
    var again = seen && seen.text === got.text;   // the camera meets the same sheet several times a second
    if (!again) { woke = performance.now(); if (navigator.vibrate) navigator.vibrate(30); }
    seen = got; seenAt = performance.now(); if (again) return true;
    $("public").hidden = it.kind !== "public"; $("private").hidden = it.kind !== "private" || awake;
    if (it.kind === "public") { held = {}; lock(); link = it.link; $("publicWords").textContent = it.words; $("openCard").href = it.link; say("A creature wakes."); return true; }
    if (held.mark !== it.mark) { held = { mark: it.mark, sheets: {} }; lock(); }
    held.sheets[it.sheet] = it; var n = Object.keys(held.sheets).length;
    $("private").hidden = awake; $("which").textContent = "Sheet " + Object.keys(held.sheets).join(" and ") + " of 3.";
    say(awake ? "It is awake." : n > 1 ? "Two sheets: they open it without the chant." : "A creature is asleep in there."); if (n > 1 && !awake) tryOpen("");
    return true;
  }
  function lock() { key = null; awake = false; $("open").hidden = true; $("key").hidden = true; $("key").textContent = ""; $("chant").value = ""; $("reveal").textContent = "Show the key"; }
  // Everything this page knows, also what it just made.
  function forget() { lock(); held = {}; seen = null; still = null; link = null; $("public").hidden = true; $("private").hidden = true; $("openCard").removeAttribute("href"); forgetSheets(); g.clearRect(0, 0, canvas.width, canvas.height); }
  function forgetSheets() { $("sheets").textContent = ""; $("newChant").textContent = ""; $("made").hidden = true; $("print").hidden = true; $("secret").value = ""; }
  function tryOpen(chant) {
    var mark = held.mark, button = $("unlock").querySelector("button"); button.disabled = true; if (chant) say("It listens…");
    return Creature.unlock(Object.keys(held.sheets).map(function (k) { return held.sheets[k]; }), chant).then(function (found) {
      button.disabled = false; if (held.mark !== mark) return;
      if (!found) { say("That isn't the chant of this sheet."); return; }
      key = found; awake = true; woke = performance.now(); $("chant").value = ""; $("private").hidden = true; $("open").hidden = false; say("It wakes, and it is yours."); repaint();
    }, function () { button.disabled = false; say("This browser can't do that. Open the page over https."); });
  }

  var last = 0, turn = 0;   // turn: a camera that comes after something else began is closed again
  function frame(now) {
    if (!stream) return; requestAnimationFrame(frame); if (!video.videoWidth) return;
    if (canvas.width !== video.videoWidth) { canvas.width = video.videoWidth; canvas.height = video.videoHeight; }
    g.drawImage(video, 0, 0);
    if (now > last) { var from = performance.now(), got = look(video, video.videoWidth, video.videoHeight, 760); last = performance.now() * 3 - from * 2 + 60; if (got) met(got); }   // a third of the time at most, on a slow phone too
    if (now - seenAt < 1500) draw(now);
  }
  function repaint() {   // a photo: paint until the creature stands
    if (stream || !still) return; var begun = performance.now();
    (function step(now) { if (stream || !still) return; g.drawImage(still, 0, 0, canvas.width, canvas.height); draw(now); if (now - begun < 6000) requestAnimationFrame(step); })(begun);
  }
  function stop() { turn++; if (stream) stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; $("camera").textContent = "Open the camera"; }
  $("camera").onclick = function () {
    if (stream) { stop(); return; }
    if (!navigator.mediaDevices) { say("This browser has no camera here. Use a photo."); return; }
    var mine = ++turn; navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: "environment", width: { ideal: 1280 } } }).then(function (s) {
      if (turn !== mine) { s.getTracks().forEach(function (t) { t.stop(); }); return; }
      stream = s; still = null; video = document.createElement("video"); video.playsInline = true; video.muted = true; video.srcObject = s; return video.play().then(function () { if (turn !== mine) return; $("camera").textContent = "Close the camera"; say("Hold the folded sheet flat."); requestAnimationFrame(frame); });
    }).catch(function () { if (turn !== mine) return; stop(); say("The camera stayed closed. Use a photo instead."); });
  };
  $("photo").onchange = function () {
    var files = Array.from(this.files), none = 0; this.value = ""; stop();
    files.reduce(function (p, file) {
      return p.then(function () { return createImageBitmap(file); }).then(function (bmp) {
        var f = Math.min(1, 1400 / Math.max(bmp.width, bmp.height)), got = look(bmp, bmp.width, bmp.height);
        still = bmp; canvas.width = Math.round(bmp.width * f); canvas.height = Math.round(bmp.height * f); g.drawImage(bmp, 0, 0, canvas.width, canvas.height);
        seen = null; if (!got || !met({ text: got.text, size: got.size, at: function (x, y) { var q = got.at(x, y); return [q[0] * f, q[1] * f]; } })) { none++; $("public").hidden = true; }
      }).catch(function () { none++; });
    }, Promise.resolve()).then(function () { if (none) say(none === files.length ? "I see no creature. Fold so that line A lies exactly on line B, and photograph it flat." : none + " of " + files.length + " photos show no creature."); repaint(); });
  };
  $("unlock").onsubmit = function (e) { e.preventDefault(); if ($("chant").value.trim()) tryOpen($("chant").value); };
  $("showChant").onchange = function () { $("chant").type = this.checked ? "text" : "password"; };
  $("reveal").onclick = function () { $("key").hidden = !$("key").hidden; $("key").textContent = $("key").hidden ? "" : key; this.textContent = $("key").hidden ? "Show the key" : "Hide the key"; };
  $("forget").onclick = function () { stop(); forget(); say("Forgotten."); };

  // ── sheets to print ──
  function show(list) {   // as SVG, parsed and not written into the page as text
    var box = $("sheets"); box.textContent = ""; list.forEach(function (s) { box.appendChild(document.importNode(new DOMParser().parseFromString(s, "image/svg+xml").documentElement, true)); });
    $("print").hidden = false; $("print").textContent = list.length > 1 ? "Print the " + list.length + " sheets, at 100 %" : "Print the sheet, at 100 %";
  }
  $("print").onclick = function () { window.print(); };
  $("makePublic").onsubmit = function (e) {
    e.preventDefault(); var l = Creature.cardLink($("words").value); if (!l) { say("Those aren't seven card words."); return; }
    forgetSheets(); show([Creature.sheet(RarCard.qr, l, "Fold me and I wake", ["A public creature. Show it to anybody.", "Scan the folded sheet, or open kody-w.github.io/RAR/cards/creatures.html"], $("twoPublic").checked ? 2 : 1)]); say("Your sheet is ready to print.");
  };
  $("makePrivate").onsubmit = function (e) {
    e.preventDefault(); var k = $("secret").value.trim().toUpperCase(), chant = Creature.newChant(); if (!Creature.whole(k)) { say("That is no whole age key."); return; }
    $("secret").value = ""; say("Folding…");
    Creature.keyCodes(k, chant).then(function (codes) {
      return Creature.unlock([Creature.understand(codes[0])], chant).then(function (back) { if (back !== k) throw new Error("no"); return codes; });
    }).then(function (codes) {
      show(codes.map(function (c, i) { return Creature.sheet(RarCard.qr, c, "Private creature, sheet " + (i + 1) + " of 3", ["It wakes with its chant. Keep each sheet in a different place, and the chant only in your head.", "To open: kody-w.github.io/RAR/cards/creatures.html. Chant forgotten: any two sheets open it without."], 2); }));
      $("newChant").textContent = chant; $("made").hidden = false; say("Three sheets are ready to print.");
    }).catch(function () { say("This browser can't do that. Open the page over https."); });
  };
  addEventListener("pagehide", function () { stop(); forget(); say(""); });
})();
