// Creature sheets: a QR code and a creature, both pulled apart on paper, whole when line A is folded onto line B.
// Two kinds that never mix. A public sheet holds a card's public link: show it to a crowd. A private sheet holds a key, locked by a private
// chant: never show it. Everything here runs on the device. Nothing in this file talks to a network. Format: docs/CREATURE-SHEETS.md
var Creature = (function () {
  "use strict";
  var W = 612, H = 792, STRIP = 12, WIDE = 342, TOP = 150;   // a Letter page in points; the folded-away strip in modules; the widest code
  var HEAD = "AGE-SECRET-KEY-1", B32 = "QPZRY9X8GF2TVDW0S3JN54KHCE6MUA7L", RFC32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";
  var LONG = 37, SALT = 8, ROUNDS = 2000000;
  var subtle = function () { return (typeof crypto !== "undefined" ? crypto : require("crypto").webcrypto).subtle; };
  var random = function (n) { return (typeof crypto !== "undefined" ? crypto : require("crypto").webcrypto).getRandomValues(new Uint8Array(n)); };

  // ── the creature, in facets around the line where the page closes ─────────────────────────────────
  var PAINTS = { mint: ["#0f4038", "#6bc2a8", "#8cd6bf", "#4f9e87", "#b8ebdb", "#337363"], ember: ["#451a1f", "#f29961", "#fabd80", "#cc664d", "#ffdeb3", "#8c383d"],
                 dusk: ["#241a45", "#9a86e0", "#b8a8f0", "#7460c0", "#dcd4fb", "#4b3a8c"], gold: ["#4a3405", "#f2c14e", "#f9d98a", "#d09a24", "#fdeec2", "#8f6510"] };
  var SHAPES = [
    [[3, 0, 0, -34, 38, 0, 52], [1, 0, 0, 34, 38, 0, 52], [0, -34, 38, -50, 84, 0, 52], [2, 34, 38, 50, 84, 0, 52], [1, -50, 84, -32, 122, 0, 96, 0, 52],
     [0, 50, 84, 32, 122, 0, 96, 0, 52], [2, -32, 122, 0, 134, 0, 96], [4, 32, 122, 0, 134, 0, 96]],
    [[0, -22, 74, -30, 40, 0, 28, 0, 80], [1, 22, 74, 18, 44, 0, 28, 0, 80], [3, -30, 40, -14, 12, 0, 28], [1, -14, 12, 22, 8, 18, 44, 0, 28], [2, 22, 8, 54, 26, 18, 32],
     [0, 18, 32, 54, 26, 50, 38, 18, 44], [4, 4, 18, 12, 18, 8, 26], [3, -50, 92, -40, 68, -26, 84, -12, 66, 0, 84, 0, 134, -32, 124],
     [1, 50, 92, 40, 70, 26, 86, 12, 66, 0, 84, 0, 134, 32, 124], [2, 0, 134, 32, 124, 50, 92, 0, 106]],
    [[2, -118, 42, -40, 50, -44, 66], [0, -44, 66, -40, 50, 0, 46, -8, 84], [1, 0, 46, 30, 40, 24, 74, -8, 84], [3, 0, 46, 30, 14, 46, 26, 30, 40], [0, 30, 14, 46, 0, 62, 6, 46, 26],
     [1, 62, 6, 100, 18, 64, 22, 46, 26], [2, 64, 22, 96, 24, 60, 32, 46, 26], [4, 56, 9, 64, 11, 58, 15], [2, 24, 62, 50, 66, 46, 74, 22, 72], [4, 46, 66, 58, 78, 44, 74],
     [0, -30, 70, -4, 82, -22, 104, -38, 92], [2, -38, 92, -22, 104, -36, 130, -44, 126], [3, -44, 126, -36, 130, -12, 134, -46, 134], [1, -4, 82, 18, 76, 22, 100, 8, 104],
     [4, 8, 104, 22, 100, 16, 130, 8, 128], [2, 8, 128, 16, 130, 40, 134, 6, 134]]];
  var HILLS = [[3, 0, 134, 0, 104, 20, 72, 34, 134], [1, 20, 72, 44, 112, 34, 134], [0, 34, 134, 56, 84, 72, 108, 72, 134], [4, 56, 84, 60, 134, 34, 134]];

  // ── words, keys, shares ───────────────────────────────────────────────────────────────────────────
  var WORDS = ("FORGE ANVIL BLADE RUNE SHARD SMELT TEMPER WELD CHISEL BRAND MOLD CAST STAMP ETCH CARVE BIND FUSE ALLOY INGOT RIVET CLASP THORN BARB SPIKE PRONG EDGE HONE GRIND QUENCH SEAR HAMMER STOKE FIRE FROST STORM TIDE QUAKE GUST BOLT SURGE BLAZE EMBER PYRE ASH SMOKE SPARK FLARE FLASH FLOOD GALE DRIFT MIST HAZE VOID FLUX PULSE WAVE SHOCK BURST CRACK ROAR HOWL ECHO BOOM THUNDER VENOM BLIGHT SCORCH SINGE CHAR WITHER ERODE CORRODE DISSOLVE OAK PINE MOSS FERN ROOT VINE BLOOM SEED GROVE GLEN VALE CRAG PEAK RIDGE GORGE CLIFF SHORE REEF DUNE MARSH CAVE LAIR DEN NEST HIVE BURROW STONE IRON STEEL GOLD JADE ONYX RUBY OPAL AMBER PEARL CORAL QUARTZ OBSIDIAN FLINT GRANITE BASALT COBALT CHROME BRONZE COPPER NICKEL RELIC TOTEM SIGIL GLYPH WARD CHARM BANE DOOM FATE OMEN ORACLE SAGE SEER MAGE DRUID SHAMAN WRAITH SHADE PHANTOM SPECTER GOLEM TITAN DRAKE WYRM GRYPHON SPHINX HYDRA CHIMERA SCROLL TOME CODEX LORE MYTH FABLE SAGA EPIC VERSE CHANT HYMN DIRGE OATH CREED VOW AURA MANA ETHER PRISM NEXUS VORTEX RIFT WARP BREACH PORTAL GATE VAULT SHRINE ALTAR CRYPT SPIRE STRIKE SLASH THRUST PARRY GUARD SHIELD HELM LANCE MACE PIKE STAFF WAND DAGGER BOW ARROW QUIVER ARMOR PLATE GAUNTLET VISOR CLOAK CAPE MANTLE AEGIS BULWARK RAMPART BASTION CITADEL KEEP TOWER FORT RALLY CHARGE SIEGE FLANK AMBUSH ROUT VALOR MIGHT FURY WRATH RAGE SPITE MALICE GRUDGE HAVOC CHAOS DASH LEAP SPRINT LUNGE DIVE SOAR GLIDE PROWL STALK CREEP SWIFT FLEET BRISK RAPID SPIN WHIRL TWIST COIL SPIRAL ORBIT ARC CURVE BEND LOOP DAWN DUSK NOON NIGHT SHADOW GLEAM GLOW SHINE BEAM RAY HALO LUSTER MURK GLOOM DREAD FELL GRIM STARK BLEAK PALE ASHEN DIRE GRAVE SOMBER EBON ABYSS SHRIEK WAIL RUMBLE HISS GROWL SNARL BARK BELLOW DRONE CHIME TOLL KNELL CLANG CLASH SNAP THUD RING PEAL GONG HORN DRUM FLUTE LYRE PIPE BOLD KEEN FIERCE STERN VAST DEEP GRAND PRIME NOBLE ROYAL SACRED ANCIENT PRIMAL ELDER PURE VIVID SHARP BRIGHT DARK WILD CALM STILL SILENT STRONG PROUD BRAVE WISE JUST RAW DENSE SOLID WHOLE CORE APEX ZENITH NADIR CUSP BRINK VERGE CREST STAR MOON SUN COMET NOVA SOLAR LUNAR ASTRAL COSMIC NEBULA QUASAR PULSAR ECLIPSE AURORA CORONA PHASE WANE WAX WOLF HAWK EAGLE RAVEN SERPENT VIPER COBRA FALCON STAG BEAR LION TIGER LYNX PANTHER CONDOR OSPREY CRANE HERON OWL CROW BULL BOAR RAM HORSE MARE STALLION AX ORB AWE OAT EEL URN ELK ELM ION IRE ORE AIM ZAP JAB JAW JET JOT JAG HEX HEW HUE HUM DIN DUB DYE FIN FIG FOG FUR GAP GEM GNU SOUL MIND WILL FORCE POWER CRAFT SKILL GRACE POISE NERVE GRIT METTLE VIGOR ZEAL VERVE PLUCK GUILE CUNNING WILE LURE TRAP SNARE BAIT DECOY RUSE FEINT GAMBIT PLOY MESA TARN FORD PASS BLUFF KNOLL MOOR HEATH STEPPE TUNDRA DELTA BASIN PLATEAU FJORD ISLE ATOLL STRAIT CHANNEL HARBOR COVE BAY GULF SOUND CREEK BROOK RAPIDS FALLS CASCADE ARCH DOME PILLAR COLUMN BRIDGE WALL MOAT RAMP LEDGE STEP STAIR HALL NAVE ALCOVE NICHE SILL TRUSS BRACE STRUT JOIST FRAME PLINTH DAIS THRONE QUEST HUNT TRIAL ORDEAL RITE RITUAL PACT BOND PLEDGE DECREE EDICT MANDATE LAW RULE REIGN CROWN SCEPTER BANNER EMBLEM BADGE MARK SEAL TOKEN GUILD CLAN TRIBE ORDER SECT COVEN LEGION HORDE SWARM PACK FLOCK BROOD CLUTCH CRUX JINX GLINT DINT STINT KNIT SLIT SPLIT WHIT CLEFT DEFT HEFT LEFT THEFT WEFT BEREFT SHAFT GRAFT RAFT DRAFT TUFT LOFT CROFT DROIT BRUNT BLUNT STUNT RUNT GRUNT FRONT FONT HAUNT GAUNT FLAUNT JAUNT TAUNT SALT MALT HALT JOLT COLT MOLT SMOLT QUALM BALM PSALM FARM HARM ALARM DISARM FOREARM PLUME FUME LOOM ZOOM GROOM BROOM VROOM SCARCE TERSE MORSE COURSE SOURCE NORSE REMORSE WRENCH CLENCH STENCH TRENCH DRENCH FRENCH BENCH TORCH PORCH MARCH LARCH STARCH SEARCH PERCH BIRCH CHURCH THATCH CATCH MATCH BATCH HATCH LATCH PATCH WATCH SCRATCH SNATCH HEDGE WEDGE DREDGE SLEDGE FRIDGE DANCE TRANCE GLANCE STANCE PRANCE CHANCE ADVANCE ENHANCE BLISS MISS KISS DISMISS AMISS REMISS WHISK DISK RISK FRISK TUSK MUSK RUSK HUSK CROAK SOAK STROKE SPOKE BROKE WOKE INVOKE EVOKE PROVOKE VEIN CHAIN PLAIN STRAIN GRAIN TRAIN BRAIN DOMAIN TERRAIN REMAIN TREAD SPREAD THREAD SHRED BRED SLED STEAD INSTEAD COST LOST HOST GHOST MOST POST ROAST TOAST COAST BOAST STREAM DREAM TEAM CREAM SCHEME THEME SUPREME EXTREME SWAY FRAY PRAY STRAY ARRAY DECAY RELAY CONVEY OBEY SURVEY BETRAY THROW FLOW SNOW GROW KNOW BELOW HOLLOW CLIMB RHYME SLIME THYME SUBLIME PARADIGM PROWESS DURESS FORTRESS MISTRESS COMPASS BYPASS SURPASS AMASS CRIMSON LINDEN MAIDEN WARDEN GOLDEN MOLTEN FROZEN CHOSEN WOVEN SCYTHE CRUCIBLE TORRENT TEMPEST MAELSTROM CINDER INFERNO TYPHOON CYCLONE GLACIER ICECAP PERMAFROST MONSOON SOLSTICE EQUINOX MERIDIAN TWILIGHT MIDNIGHT DAYBREAK SENTINEL WATCHER HUNTER RANGER SCOUT TRACKER SEEKER FINDER KEEPER BINDER ARBITER HERALD ENVOY REGENT PREFECT CONSUL MARSHAL VASSAL SQUIRE KNIGHT PALADIN CHAMPION PARAGON MONARCH SOVEREIGN OVERLORD WARLORD CHIEFTAIN PATRIARCH MATRIARCH PROPHET MYSTIC HERMIT ASCETIC NOMAD PILGRIM WANDERER EXILE OUTCAST ROGUE REBEL VAGRANT DRIFTER MARAUDER BRIGAND CORSAIR BUCCANEER RAIDER REAVER SLAYER BERSERKER GLADIATOR CENTURION LEGIONNAIRE TEMPLAR CRUSADER INQUISITOR ZEALOT HARBINGER AUGUR PORTENT PRESAGE AUGURY PROPHECY DIVINATION REVELATION EPIPHANY REMNANT VESTIGE ARTIFACT FRAGMENT SPLINTER SLIVER MORSEL CRUMB PARTICLE MOTE FILAMENT STRAND FIBER SINEW TENDON LIGAMENT MARROW ICHOR ELIXIR POTION TONIC SALVE REMEDY ANTIDOTE CURE PANACEA CATALYST REAGENT COMPOUND TINCTURE DISTILL INFUSE IMBUE ENCHANT CONJURE SUMMON BANISH DISPEL REVOKE ANNUL NEGATE NULLIFY SUNDER CLEAVE REND SHATTER FRACTURE RUPTURE PIERCE IMPALE SKEWER GORE MAIM RAVAGE DEVASTATE OBLITERATE ANNIHILATE ERADICATE PURGE EXPUNGE EFFACE EXTINGUISH QUELL SUBDUE VANQUISH CONQUER PREVAIL TRIUMPH ASCEND TRANSCEND EVOLVE AWAKEN ARISE EMERGE MANIFEST EMBODY HARNESS WIELD MASTER COMMAND PROCLAIM SANCTIFY CONSECRATE ANOINT BESTOW ENDOW BEQUEST LEGACY HEIRLOOM COVENANT COMPACT TREATY ACCORD ALLIANCE FEDERATION DOMINION REALM KINGDOM EMPIRE DYNASTY EPOCH AEON CYCLE HELIX MATRIX LATTICE TAPESTRY MOSAIC CIPHER ENIGMA RIDDLE PUZZLE LABYRINTH MAZE CAULDRON CHALICE GOBLET GRAIL TRIDENT MAUL FLAIL HALBERD GLAIVE RAPIER SABRE KATANA MACHETE SCIMITAR CUTLASS BROADSWORD GREATSWORD LONGBOW CROSSBOW BALLISTA CATAPULT TREBUCHET MIRAGE ILLUSION REVENANT LICH BANSHEE GHOUL VAMPIRE WEREWOLF GARGOYLE BASILISK KRAKEN LEVIATHAN BEHEMOTH COLOSSUS JUGGERNAUT MONOLITH OBELISK ZIGGURAT MINARET PAGODA DOLMEN BARROW CATACOMB DUNGEON PARAPET TURRET BATTLEMENT DRAWBRIDGE PORTCULLIS BARBICAN PALISADE CONDUIT PYLON TORQUE RATCHET LODESTONE KEYSTONE CAPSTONE BEDROCK SEQUOIA REDWOOD CYPRESS HEMLOCK WILLOW ASPEN HICKORY JUNIPER MAGNOLIA HAWTHORN SAFFRON MYRRH MANGROVE ORCHID THISTLE POPPY HEATHER JASMINE VECTOR SCALAR TENSOR FULCRUM PIVOT CRESCENT PINNACLE VERTEX").split(" ");   // rapp_sdk.py's MNEMONIC_WORDS; tests/test_creature_sheets.py holds them equal
  function newChant() { var r = random(14), out = []; for (var i = 0; i < 7; i++) out.push(WORDS[(r[2 * i] << 8 | r[2 * i + 1]) & 1023]); return out.join(" "); }
  function apart(a, b) {
    var row = [], i, j; for (j = 0; j <= b.length; j++) row.push(j);
    for (i = 1; i <= a.length; i++) { var last = row[0]; row[0] = i; for (j = 1; j <= b.length; j++) { var t = row[j]; row[j] = Math.min(row[j] + 1, row[j - 1] + 1, last + (a[i - 1] === b[j - 1] ? 0 : 1)); last = t; } }
    return row[b.length];
  }
  // The words as they were meant: case, commas and a slip of the pen do not matter.
  function heard(text) {
    return (String(text).toUpperCase().match(/[A-Z]+/g) || []).map(function (w) {
      if (WORDS.indexOf(w) >= 0) return w;
      var near = WORDS.map(function (x) { return [apart(w, x), x]; }).sort(function (a, b) { return a[0] - b[0]; });
      return near[0][0] <= (w.length > 4 ? 2 : 1) && near[0][0] < near[1][0] ? near[0][1] : w;
    }).join(" ");
  }
  function times(a, b) { var p = 0; while (b) { if (b & 1) p ^= a; a = a << 1 ^ (a & 128 ? 0x11B : 0); b >>= 1; } return p; }
  function join(shares) {
    var n = Object.keys(shares).map(Number).sort(), i = n[0], j = n[1], over = 1; while (times(over, i ^ j) !== 1) over++;
    return shares[i].map(function (x, k) { return times(over, times(j, x) ^ times(i, shares[j][k])); });
  }
  function toBytes(key) {   // 58 letters of 5 bits, in 37 bytes
    var bits = [0, 0, 0, 0, 0, 0], out = new Uint8Array(LONG);
    key.slice(HEAD.length).split("").forEach(function (c) { var v = B32.indexOf(c); for (var i = 4; i >= 0; i--) bits.push(v >> i & 1); });
    bits.forEach(function (b, i) { out[i >> 3] |= b << 7 - i % 8; }); return out;
  }
  // The key's own checksum (BIP-173): 30 bits, and 6 that are always 0, say whether the chant was the right one.
  function whole(key) {
    if (!/^AGE-SECRET-KEY-1[AC-HJ-NP-Z02-9]{58}$/.test(key)) return false;
    var GEN = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3], chk = 1, hrp = HEAD.slice(0, -1).toLowerCase(), v = [];
    hrp.split("").forEach(function (c) { v.push(c.charCodeAt(0) >> 5); }); v.push(0); hrp.split("").forEach(function (c) { v.push(c.charCodeAt(0) & 31); });
    key.slice(HEAD.length).split("").forEach(function (c) { v.push(B32.indexOf(c)); });
    v.forEach(function (x) { var top = chk >>> 25; chk = (chk & 0x1ffffff) << 5 ^ x; for (var i = 0; i < 5; i++) if (top >>> i & 1) chk ^= GEN[i]; });
    return (chk >>> 0) === 1;
  }
  function toKey(data) {
    if (data[0] & 0xFC) return null;
    var key = HEAD; for (var i = 0; i < 58; i++) { var v = 0; for (var k = 0; k < 5; k++) { var at = 6 + 5 * i + k; v = v << 1 | data[at >> 3] >> 7 - at % 8 & 1; } key += B32[v]; }
    return whole(key) ? key : null;
  }
  function locked(data, chant, salt, rounds) {   // locks and unlocks: the same step twice, slow on purpose
    var e = new TextEncoder(), s = new Uint8Array(14 + SALT); s.set(e.encode("rapp-paper-key")); s.set(salt, 14);
    return subtle().importKey("raw", e.encode(chant), "PBKDF2", false, ["deriveBits"])
      .then(function (k) { return subtle().deriveBits({ name: "PBKDF2", hash: "SHA-256", salt: s, iterations: rounds || ROUNDS }, k, LONG * 8); })
      .then(function (pad) { pad = new Uint8Array(pad); return data.map(function (x, i) { return x ^ pad[i]; }); });
  }
  function to32(bytes) { var s = "", acc = 0, n = 0; bytes.forEach(function (b) { acc = (acc << 8 | b) & 0xFFF; n += 8; while (n >= 5) { n -= 5; s += RFC32[acc >> n & 31]; } }); return n ? s + RFC32[acc << 5 - n & 31] : s; }
  function from32(s) { var out = [], acc = 0, n = 0; s.split("").forEach(function (c) { acc = (acc << 5 | RFC32.indexOf(c)) & 0xFFF; n += 5; if (n >= 8) { n -= 8; out.push(acc >> n & 255); } }); return new Uint8Array(out); }

  var CARD = /^https:\/\/kody-w\.github\.io\/RAR\/cards\/#p\/([a-z]+(?:-[a-z]+){6})$/;
  // What a code says: {kind: "private", mark, sheet, ...} | {kind: "public", words, link} | null
  function understand(text) {
    var m = /^RAPPKEY 2 ([0-9A-F]{8}) ([123]) ([A-Z2-7]{132})$/.exec(text);
    if (m) { var b = from32(m[3]); return { kind: "private", mark: m[1], sheet: +m[2], share: b.slice(0, LONG), salt: b.slice(LONG, LONG + SALT), body: b.slice(LONG + SALT, 2 * LONG + SALT) }; }
    m = CARD.exec(text); return m && m[1].toUpperCase().split("-").every(function (w) { return WORDS.indexOf(w) >= 0; }) ? { kind: "public", words: m[1].toUpperCase().replace(/-/g, " "), link: text } : null;
  }
  // One private sheet and its chant, or two sheets without. -> the key, or null
  function unlock(sheets, chant, rounds) {
    var words = heard(chant || ""), tries = words ? sheets.slice() : [];
    return tries.reduce(function (p, s) { return p.then(function (key) { return key || locked(s.body, words, s.salt, rounds).then(toKey); }); }, Promise.resolve(null)).then(function (key) {
      if (key) return key;
      for (var i = 0; i < sheets.length; i++) for (var j = i + 1; j < sheets.length; j++) if (sheets[i].mark === sheets[j].mark && sheets[i].sheet !== sheets[j].sheet) {
        var two = {}; two[sheets[i].sheet] = sheets[i].share; two[sheets[j].sheet] = sheets[j].share; key = toKey(join(two)); if (key) return key;
      }
      return null;
    });
  }
  // Three private sheets for a key. `mark` only tells printings apart here; paper_key.py uses the key's public half.
  function keyCodes(key, chant, mark, rounds) {
    if (!whole(key)) return Promise.reject(new Error("That is no whole age key."));
    var data = toBytes(key), r = random(LONG); mark = mark || Array.from(random(4)).map(function (b) { return (b + 256).toString(16).slice(1); }).join("").toUpperCase();
    return Promise.all([1, 2, 3].map(function (n) {
      var salt = random(SALT);
      return locked(data, chant, salt, rounds).then(function (body) {
        var all = new Uint8Array(2 * LONG + SALT); all.set(data.map(function (d, i) { return d ^ times(n, r[i]); })); all.set(salt, LONG); all.set(body, LONG + SALT);
        return "RAPPKEY 2 " + mark + " " + n + " " + to32(all);
      });
    }));
  }
  function cardLink(text) {   // seven public words, however they were written, or a card's link
    var words = (/#p\/([a-z-]+)/i.exec(text) || [0, text])[1].toUpperCase().match(/[A-Z]+/g) || [];
    if (words.length !== 7 || words.some(function (w) { return WORDS.indexOf(w) < 0; })) return null;
    return "https://kody-w.github.io/RAR/cards/#p/" + words.join("-").toLowerCase();
  }
  function looks(text) {   // the same words always call the same creature in the same colours
    var it = understand(text), h = 0; if (it && it.kind === "private") return { shape: it.sheet - 1, paint: "mint" };
    for (var i = 0; i < text.length; i++) h = h * 31 + text.charCodeAt(i) >>> 0;
    return { shape: h % 3, paint: ["ember", "dusk", "mint"][(h >>> 8) % 3] };
  }

  // ── the sheet ─────────────────────────────────────────────────────────────────────────────────────
  function facets(list, paint, x, y) {
    var p = PAINTS[paint];
    return list.map(function (f) { var c = []; for (var i = 1; i < f.length; i += 2) c.push((x + f[i]).toFixed(1) + "," + (y + f[i + 1]).toFixed(1)); return "<polygon points='" + c.join(" ") + "' fill='" + p[f[0] + 1] + "' stroke='" + p[0] + "' stroke-width='.6' stroke-linejoin='round'/>"; }).join("");
  }
  function place(size, folds) {
    var m = WIDE / size, gap = STRIP * m, left = (W - WIDE - gap) / 2, half = size >> 1;
    return { m: m, gap: gap, left: left, half: half, ax: left + half * m, ay: folds === 2 ? TOP + half * m : 0, low: TOP + WIDE + (folds === 2 ? gap : 0) };
  }
  // qr: RarCard.qr. The strip that folds away is filled with chance.
  function sheet(qr, text, title, lines, folds) {
    var q = qr(text, "Q"), at = place(q.size, folds), look = looks(text), ink = PAINTS[look.paint][0], n = q.size, half = at.half, down = folds === 2 ? STRIP : 0, d = "", noise = random((n + STRIP) * (n + STRIP)), k = 0;
    for (var y = 0; y < n + down; y++) for (var x = 0; x < n + STRIP; x++) {
      var inX = x >= half && x < half + STRIP, inY = y >= half && y < half + down;
      if (inX || inY ? noise[k++] & 1 : q.dark(x < half ? x : x - STRIP, y < half ? y : y - down)) d += "M" + x + "," + y + "h1v1h-1z";
    }
    var esc = function (s) { return String(s).replace(/[&<>'"]/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); };
    var line = function (a, b, c, e) { return "<path d='M" + [a, b].map(function (v) { return v.toFixed(2); }).join(",") + "L" + [c, e].map(function (v) { return v.toFixed(2); }).join(",") + "' stroke='" + ink + "' stroke-width='.5'/>"; };
    var write = function (a, b, size, s) { return "<text x='" + a.toFixed(1) + "' y='" + b.toFixed(1) + "' font-size='" + size + "'>" + esc(s) + "</text>"; };
    var out = "", far = at.left + WIDE + at.gap;
    [[0, "A"], [at.gap, "B"]].forEach(function (g) {
      out += line(at.ax + g[0], TOP - 46, at.ax + g[0], TOP - 28) + line(at.ax + g[0], at.low + 28, at.ax + g[0], at.low + 40) + write(at.ax + g[0] - 4, TOP - 49, 12, g[1]);
      if (folds === 2) out += line(at.left - 56, at.ay + g[0], at.left - 32, at.ay + g[0]) + line(far + 32, at.ay + g[0], far + 56, at.ay + g[0]) + write(at.left - 70, at.ay + g[0] + 5, 14, g[1]);
    });
    var art = at.low + 44, clip = function (id, x0, wide) { return "<clipPath id='" + id + "'><rect x='" + x0 + "' y='" + art + "' width='" + wide + "' height='140'/></clipPath>"; }, id = "c" + Array.from(random(4)).join("-");
    out += clip(id + "l", 0, at.ax) + clip(id + "m", at.ax, at.gap) + clip(id + "r", at.ax + at.gap, W - at.ax - at.gap)
      + "<g clip-path='url(#" + id + "l)'>" + facets(SHAPES[look.shape], look.paint, at.ax, art) + "</g><g clip-path='url(#" + id + "m)'>" + facets(HILLS.map(function (f) { return f.map(function (v, i) { return i % 2 ? v * at.gap / 72 : v; }); }), look.paint, at.ax, art) + "</g><g clip-path='url(#" + id + "r)'>"
      + facets(SHAPES[look.shape], look.paint, at.ax + at.gap, art) + "</g>";
    return "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 " + W + " " + H + "' font-family='Helvetica,Arial,sans-serif' fill='" + ink + "'><rect width='" + W + "' height='" + H + "' fill='#fff'/><g transform='translate("
      + at.left.toFixed(3) + "," + TOP + ") scale(" + at.m.toFixed(5) + ")'><path shape-rendering='crispEdges' d='" + d + "'/></g>" + out + write(50, 44, 18, title) + write(50, 61, 10, lines[0])
      + write(50, 76, 10, "Fold line A onto line B from the left" + (folds === 2 ? ", then from the top" : "") + ". Press it flat.") + write(50, 772, 9, lines[1]) + "</svg>";
  }

  // ── reading a QR code from a picture (ISO/IEC 18004), for phones whose browser cannot ─────────────
  var EXP = [], LOG = []; (function () { var x = 1; for (var i = 0; i < 255; i++) { EXP[i] = x; LOG[x] = i; x = x << 1 ^ (x & 128 ? 0x11D : 0); } for (i = 255; i < 512; i++) EXP[i] = EXP[i - 255]; })();
  function mul(a, b) { return a && b ? EXP[LOG[a] + LOG[b]] : 0; }
  // Reed-Solomon: mends up to half as many bytes as there are check bytes. -> true when it is whole
  function mend(w, ec) {
    var s = [], bad = false, i, j, n; for (i = 0; i < ec; i++) { var v = 0; for (j = 0; j < w.length; j++) v = mul(v, EXP[i]) ^ w[j]; s.push(v); if (v) bad = true; }
    if (!bad) return true;
    var C = [1], B = [1], L = 0, m = 1, b = 1;
    for (n = 0; n < ec; n++) {
      var d = s[n]; for (i = 1; i <= L; i++) d ^= mul(C[i] || 0, s[n - i]);
      if (!d) { m++; continue; }
      var T = C.slice(), f = EXP[LOG[d] + 255 - LOG[b]]; for (i = 0; i < B.length; i++) C[i + m] = (C[i + m] || 0) ^ mul(f, B[i]);
      if (2 * L <= n) { L = n + 1 - L; B = T; b = d; m = 1; } else m++;
    }
    for (i = 0; i < C.length; i++) C[i] = C[i] || 0;
    if (L > ec >> 1) return false;
    var omega = []; for (i = 0; i < ec; i++) { v = 0; for (j = 0; j <= i && j < C.length; j++) v ^= mul(C[j], s[i - j]); omega.push(v); }
    var found = 0;
    for (var p = 0; p < w.length; p++) {
      var inv = (255 - p % 255) % 255, at = 0; for (i = 0; i < C.length; i++) at ^= mul(C[i], EXP[i * inv % 255]);
      if (at) continue;
      var o = 0, der = 0; for (i = 0; i < ec; i++) o ^= mul(omega[i], EXP[i * inv % 255]); for (i = 1; i < C.length; i += 2) der ^= mul(C[i], EXP[(i - 1) * inv % 255]);
      if (!der) return false;
      w[w.length - 1 - p] ^= mul(EXP[p % 255], mul(o, EXP[255 - LOG[der]])); found++;
    }
    if (found !== L) return false;
    for (i = 0; i < ec; i++) { v = 0; for (j = 0; j < w.length; j++) v = mul(v, EXP[i]) ^ w[j]; if (v) return false; }
    return true;
  }
  function words(bits) {   // the text in the repaired bytes
    var at = 0, out = "", A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:", raw = [], v = bits.version;
    function take(n) { var x = 0; while (n--) { x = x << 1 | bits.data[at >> 3] >> 7 - at % 8 & 1; at++; } return x; }
    function flush() { if (raw.length) { out += new TextDecoder().decode(new Uint8Array(raw)); raw = []; } }
    while (at + 4 <= bits.data.length * 8) {
      var mode = take(4), n; if (!mode) break;
      var big = v < 10 ? 0 : v < 27 ? 1 : 2;
      if (mode === 4) { n = take(big ? 16 : 8); if (at + n * 8 > bits.data.length * 8) return null; while (n--) raw.push(take(8)); continue; }
      flush();
      if (mode === 2) { n = take([9, 11, 13][big]); while (n > 1) { var p = take(11); out += A[p / 45 | 0] + A[p % 45]; n -= 2; } if (n) out += A[take(6)]; }
      else if (mode === 1) { n = take([10, 12, 14][big]); while (n > 0) { var k = Math.min(3, n); out += String(1000 + take([0, 4, 7, 10][k])).slice(4 - k); n -= k; } }
      else if (mode === 7) take(8); else return null;
    }
    flush(); return out;
  }
  // card.js' own tables; tests/test_creature_sheets.py holds them equal.
  var TABLES = { ecc: { L: [7,10,15,20,26,18,20,24,30,18,20,24,26,30,22,24,28,30,28,28,28,28,30,30,26,28,30,30,30,30,30,30,30,30,30,30,30,30,30,30],
                        M: [10,16,26,18,24,16,18,22,22,26,30,22,22,24,24,28,28,26,26,26,26,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28],
                        Q: [13,22,18,26,18,24,18,22,20,24,28,26,24,20,30,24,28,28,26,30,28,30,30,30,30,28,30,30,30,30,30,30,30,30,30,30,30,30,30,30],
                        H: [17,28,22,16,22,28,26,26,24,28,24,28,22,24,24,30,28,28,26,28,30,24,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30] },
                 blocks: { L: [1,1,1,1,1,2,2,2,2,4,4,4,4,4,6,6,6,6,7,8,8,9,9,10,12,12,12,13,14,15,16,17,18,19,19,20,21,22,24,25],
                           M: [1,1,1,2,2,4,4,4,5,5,5,8,9,9,10,10,11,13,14,16,17,17,18,20,21,23,25,26,28,29,31,33,35,37,38,40,43,45,47,49],
                           Q: [1,1,2,2,4,4,6,6,8,8,8,10,12,16,12,17,16,18,21,20,23,23,25,27,29,34,34,35,38,40,43,45,48,51,53,56,59,62,65,68],
                           H: [1,1,2,4,4,4,5,6,8,8,11,11,16,16,18,16,19,21,25,25,25,34,30,32,35,37,40,42,45,48,51,54,57,60,63,66,70,74,77,81] }, align: function (v) {
    if (v === 1) return [];
    var num = Math.floor(v / 7) + 2, step = v === 32 ? 26 : Math.ceil((v * 4 + 4) / (num * 2 - 2)) * 2, out = [6];
    for (var pos = v * 4 + 10; out.length < num; pos -= step) out.splice(1, 0, pos);
    return out;
  } };
  var shape = {};   // where the data of each version lies
  function layout(tables, v) {
    if (shape[v]) return shape[v];
    var n = v * 4 + 17, fn = new Uint8Array(n * n), al = tables.align(v), x, y;
    function fill(x0, y0, w, h) { for (var b = y0; b < y0 + h; b++) for (var a = x0; a < x0 + w; a++) fn[b * n + a] = 1; }
    fill(0, 0, 9, 9); fill(n - 8, 0, 8, 9); fill(0, n - 8, 9, 8); fill(6, 0, 1, n); fill(0, 6, n, 1);
    if (v >= 7) { fill(n - 11, 0, 3, 6); fill(0, n - 11, 6, 3); }
    al.forEach(function (a, i) { al.forEach(function (b, j) { var e = al.length - 1; if (!(!i && !j || !i && j === e || i === e && !j)) fill(a - 2, b - 2, 5, 5); }); });
    var path = []; for (var right = n - 1; right >= 1; right -= 2) { if (right === 6) right = 5; for (var k = 0; k < n; k++) for (var j = 0; j < 2; j++) { x = right - j; y = (right + 1 & 2) === 0 ? n - 1 - k : k; if (!fn[y * n + x]) path.push(y * n + x); } }
    return shape[v] = { n: n, path: path };
  }
  function decode(grid, v, tables) {
    var lay = layout(tables, v), n = lay.n, a = 0, b = 0, i, best = [99];
    function g(x, y) { return grid[y * n + x]; }
    for (i = 0; i <= 5; i++) a |= g(8, i) << i; a |= g(8, 7) << 6 | g(8, 8) << 7 | g(7, 8) << 8; for (i = 9; i < 15; i++) a |= g(14 - i, 8) << i;
    for (i = 0; i < 8; i++) b |= g(n - 1 - i, 8) << i; for (i = 8; i < 15; i++) b |= g(8, n - 15 + i) << i;
    for (var f = 0; f < 32; f++) { var rem = f; for (i = 0; i < 10; i++) rem = rem << 1 ^ (rem >>> 9) * 0x537; var c = (f << 10 | rem) ^ 0x5412; [a, b].forEach(function (x) { var d = 0, y = x ^ c; while (y) { d += y & 1; y >>= 1; } if (d < best[0]) best = [d, f]; }); }
    if (best[0] > 3) return null;
    var ecl = "MLHQ"[best[1] >> 3], mask = best[1] & 7, nb = tables.blocks[ecl][v - 1], ec = tables.ecc[ecl][v - 1], total = lay.path.length >> 3, all = new Uint8Array(total);
    for (i = 0; i < total * 8; i++) {
      var at = lay.path[i], x = at % n, y = at / n | 0;
      var inv = [(x + y) % 2, y % 2, x % 3, (x + y) % 3, ((x / 3 | 0) + (y / 2 | 0)) % 2, x * y % 2 + x * y % 3, (x * y % 2 + x * y % 3) % 2, ((x + y) % 2 + x * y % 3) % 2][mask] === 0;
      if (grid[at] ^ inv) all[i >> 3] |= 128 >> i % 8;
    }
    var short = total / nb | 0, few = nb - total % nb, blocks = [], k = 0, data = [];
    for (i = 0; i < nb; i++) blocks.push([]);
    for (i = 0; i <= short - ec; i++) for (var j = 0; j < nb; j++) if (i < short - ec || j >= few) blocks[j].push(all[k++]);
    for (i = 0; i < ec; i++) for (j = 0; j < nb; j++) blocks[j].push(all[k++]);
    for (j = 0; j < nb; j++) { if (!mend(blocks[j], ec)) return null; data = data.concat(blocks[j].slice(0, -ec)); }
    return words({ data: data, version: v });
  }
  function homography(from, to) {
    var M = [], i, j, k; from.forEach(function (p, i) { var x = p[0], y = p[1], u = to[i][0], v = to[i][1]; M.push([x, y, 1, 0, 0, 0, -u * x, -u * y, u], [0, 0, 0, x, y, 1, -v * x, -v * y, v]); });
    for (i = 0; i < 8; i++) { k = i; for (j = i; j < 8; j++) if (Math.abs(M[j][i]) > Math.abs(M[k][i])) k = j; var t = M[i]; M[i] = M[k]; M[k] = t; if (!M[i][i]) return null; for (j = 0; j < 8; j++) if (j !== i) { var f = M[j][i] / M[i][i]; for (k = i; k < 9; k++) M[j][k] -= f * M[i][k]; } }
    var h = M.map(function (r, i) { return r[8] / r[i]; }); return function (x, y) { var w = h[6] * x + h[7] * y + 1; return [(h[0] * x + h[1] * y + h[2]) / w, (h[3] * x + h[4] * y + h[5]) / w]; };
  }
  // {data: RGBA, width, height} -> {text, at(x, y): where a module lies in the picture, size} or null
  function read(image) {
    var tables = TABLES;
    var w = image.width, h = image.height, px = image.data, i, x, y, grey = new Uint8Array(w * h), sum = new Float64Array((w + 1) * (h + 1)), dark = new Uint8Array(w * h);
    for (i = 0; i < w * h; i++) grey[i] = (px[4 * i] * 77 + px[4 * i + 1] * 151 + px[4 * i + 2] * 28) >> 8;
    for (y = 0; y < h; y++) { var row = 0; for (x = 0; x < w; x++) { row += grey[y * w + x]; sum[(y + 1) * (w + 1) + x + 1] = sum[y * (w + 1) + x + 1] + row; } }
    var r = Math.max(8, Math.max(w, h) / 24 | 0);
    for (y = 0; y < h; y++) for (x = 0; x < w; x++) {
      var x0 = Math.max(0, x - r), x1 = Math.min(w, x + r + 1), y0 = Math.max(0, y - r), y1 = Math.min(h, y + r + 1);
      dark[y * w + x] = grey[y * w + x] * (x1 - x0) * (y1 - y0) < (sum[y1 * (w + 1) + x1] - sum[y0 * (w + 1) + x1] - sum[y1 * (w + 1) + x0] + sum[y0 * (w + 1) + x0]) * 0.93 ? 1 : 0;
    }
    function is(x, y) { x |= 0; y |= 0; return x >= 0 && y >= 0 && x < w && y < h ? dark[y * w + x] : 0; }
    // 1:1:3:1:1, through a point, along a direction -> [middle, module] or null
    function rings(cx, cy, dx, dy, guess) {
      var c = [0, 0, 0, 0, 0], a = 0, b = 0, most = guess * 5; if (!is(cx, cy)) return null;
      while (a < most && is(cx - dx * a, cy - dy * a)) a++; c[2] += a; var s = a; while (s - a < most && !is(cx - dx * s, cy - dy * s)) { s++; c[1]++; if (c[1] > most) return null; } while (c[0] < most && is(cx - dx * s, cy - dy * s)) { s++; c[0]++; }
      b = 1; while (b < most && is(cx + dx * b, cy + dy * b)) b++; c[2] += b - 1; s = b; while (!is(cx + dx * s, cy + dy * s)) { s++; c[3]++; if (c[3] > most) return null; } while (c[4] < most && is(cx + dx * s, cy + dy * s)) { s++; c[4]++; }
      var u = (c[0] + c[1] + c[2] + c[3] + c[4]) / 7, t = u * 0.6;
      if (Math.abs(c[0] - u) > t || Math.abs(c[1] - u) > t || Math.abs(c[2] - 3 * u) > 1.5 * t || Math.abs(c[3] - u) > t || Math.abs(c[4] - u) > t) return null;
      return [(b - a) / 2, u];
    }
    var eyes = [];
    for (y = 0; y < h; y += 2) {
      var run = [0, 0, 0, 0, 0], was = 0, len = 0;
      for (x = 0; x <= w; x++) {
        var now = x < w ? dark[y * w + x] : 1 - was; if (now === was) { len++; continue; }
        run.shift(); run.push(len); len = 1; was = now; if (now) continue;
        var u = (run[0] + run[1] + run[2] + run[3] + run[4]) / 7, t = u * 0.6; if (u < 1 || Math.abs(run[0] - u) > t || Math.abs(run[1] - u) > t || Math.abs(run[2] - 3 * u) > 1.5 * t || Math.abs(run[3] - u) > t || Math.abs(run[4] - u) > t) continue;
        var cx = x - run[4] - run[3] - run[2] / 2, up = rings(cx, y, 0, 1, u * 1.6); if (!up) continue;
        var cy = y + up[0], flat = rings(cx, cy, 1, 0, u * 1.6); if (!flat) continue; cx += flat[0]; var m = (up[1] + flat[1]) / 2;
        var near = eyes.filter(function (e) { return Math.abs(e.x - cx) < m * 2.5 && Math.abs(e.y - cy) < m * 2.5; })[0];
        if (near) { near.x = (near.x * near.n + cx) / (near.n + 1); near.y = (near.y * near.n + cy) / (near.n + 1); near.m = (near.m * near.n + m) / (near.n + 1); near.n++; } else eyes.push({ x: cx, y: cy, m: m, n: 1 });
      }
    }
    eyes.sort(function (a, b) { return b.n - a.n; }); eyes = eyes.slice(0, 14);
    var sets = [];
    eyes.forEach(function (a, i) { eyes.forEach(function (b, j) { eyes.forEach(function (c, k) {   // a: the corner; b: to its right; c: below
      if (i === j || j === k || i === k) return; var bx = b.x - a.x, by = b.y - a.y, qx = c.x - a.x, qy = c.y - a.y, lb = Math.hypot(bx, by), lc = Math.hypot(qx, qy), cross = bx * qy - by * qx;
      if (cross <= 0) return; var off = Math.abs(Math.log(lb / lc)) + Math.abs(bx * qx + by * qy) / lb / lc + Math.abs(Math.log(a.m / b.m)) + Math.abs(Math.log(a.m / c.m)); if (off < 1.6 && lb > 10 * a.m) sets.push([off - Math.min(a.n, b.n, c.n) * 0.02, a, b, c]);
    }); }); });
    sets.sort(function (a, b) { return a[0] - b[0]; });
    for (i = 0; i < Math.min(sets.length, 8); i++) {
      var a = sets[i][1], b = sets[i][2], c = sets[i][3], size = (Math.hypot(b.x - a.x, b.y - a.y) / (a.m + b.m) + Math.hypot(c.x - a.x, c.y - a.y) / (a.m + c.m)) + 7, guess = Math.round((size - 17) / 4);
      for (var step = 0; step < 7; step++) {
        var v = guess + (step & 1 ? (step + 1) / 2 : -step / 2); if (v < 1 || v > 40) continue;
        var got = attempt(a, b, c, v); if (got) return got;
      }
    }
    return null;
    function attempt(a, b, c, v) {
      var n = v * 4 + 17, s = n - 7, ex = [(b.x - a.x) / s, (b.y - a.y) / s], ey = [(c.x - a.x) / s, (c.y - a.y) / s], corners = [], k = s - 3;
      if (v > 1) {   // the small square near the fourth corner says how the paper lies
        var px0 = a.x + k * (ex[0] + ey[0]), py0 = a.y + k * (ex[1] + ey[1]), reach = Math.min(9, n / 6) * Math.max(a.m, 1), pace = Math.max(1, a.m / 4), list = [];
        for (var oy = -reach; oy <= reach; oy += pace) for (var ox = -reach; ox <= reach; ox += pace) {
          var hit = 0; for (var gy = -2; gy <= 2; gy++) for (var gx = -2; gx <= 2; gx++) hit += is(px0 + ox + gx * ex[0] + gy * ey[0], py0 + oy + gx * ex[1] + gy * ey[1]) === (Math.max(Math.abs(gx), Math.abs(gy)) !== 1 ? 1 : 0) ? 1 : 0;
          if (hit >= 22) list.push([hit - Math.hypot(ox, oy) / reach, px0 + ox, py0 + oy]);
        }
        list.sort(function (p, q) { return q[0] - p[0]; });
        list.forEach(function (p) { if (corners.length < 5 && !corners.some(function (q) { return Math.hypot(q[0] - p[1], q[1] - p[2]) < a.m * 0.6; })) corners.push([p[1], p[2], n - 6.5]); });
      }
      corners.push([b.x + c.x - a.x, b.y + c.y - a.y, n - 3.5]);
      for (var q = 0; q < corners.length; q++) {
        var at = homography([[3.5, 3.5], [n - 3.5, 3.5], [3.5, n - 3.5], [corners[q][2], corners[q][2]]], [[a.x, a.y], [b.x, b.y], [c.x, c.y], corners[q]]); if (!at) continue;
        var grid = new Uint8Array(n * n);
        for (var y = 0; y < n; y++) for (var x = 0; x < n; x++) { var on = 0; for (var e = 0; e < 5; e++) { var p = at(x + 0.5 + [0, 0.2, -0.2, 0, 0][e], y + 0.5 + [0, 0, 0, 0.2, -0.2][e]); on += is(p[0], p[1]); } grid[y * n + x] = on > 2 ? 1 : 0; }
        var text = decode(grid, v, tables); if (text) return { text: text, at: at, size: n };
      }
      return null;
    }
  }
  return { W: W, H: H, SHAPES: SHAPES, PAINTS: PAINTS, WORDS: WORDS, ROUNDS: ROUNDS, newChant: newChant, heard: heard, understand: understand, unlock: unlock, keyCodes: keyCodes, cardLink: cardLink, looks: looks, place: place, sheet: sheet, read: read, whole: whole, TABLES: TABLES };
})();
if (typeof module !== "undefined") module.exports = Creature;
