---
name: "rar-kody-w-microsoft-deck-studio"
description: "Generate a polished, Microsoft-Fluent-styled PowerPoint (.pptx) from a JSON spec of slides. Supported layouts: title, hero, statement, bullets, steps, columns, content2col, feature, ecosystem, flow, processflow, quote, cta. Returns the saved .pptx path."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/microsoft_deck_studio_agent", "rar_sha256": "ad59b5104bdb9c996c55e3c8b50616e9138d1a69a397af08a7b65598bd84d5a8", "source_kind": "rar-agent", "source_commit": "553b546312fb7b4d6d80e31a5b71ef76c66c524c", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["powerpoint", "pptx", "deck", "slides", "presentation", "microsoft", "fluent", "generator", "design"]}
---

Microsoft Deck Studio — generate a polished, Microsoft-Fluent-styled PowerPoint (.pptx)
from a plain JSON spec of slides. Give it a deck spec; it renders a branded 16:9 deck
(Segoe UI, Fluent palette, brand bar + page footer; no logo unless "logo": true) and returns
the saved file path. python-pptx is imported lazily (auto-installed if missing).

SPEC SHAPE (pass as the `spec` param, JSON string or object):
{
  "deck": { "wordmark":"RAPP · Rapid Agent Prototype Platform",
             "footLeft":"Microsoft · MCAPS", "pageLabel":"Business Overview",
             "logo": false },   (true puts Microsoft's four squares on the slides; only when the person asks for them)
  "slides": [ { "layout":"<name>", ... }, ... ]
}

LAYOUTS (each slide is one object; {h}...{/h} in a headline highlights that span in the accent color):
  title      : title, titleSize?, expand?, tag?, one?            (navy hero cover)
  hero       : kicker, hook, subhead?, proofChips[]?, closingLine?   (dark hook slide)
  statement  : kicker?, headline({h}), sub? OR points[]           (big statement + supports)
  bullets    : kicker?, headline, points[]  ("Lead||rest" bolds the lead)
  steps      : kicker?, headline, steps[{n?,t,d}] (<=3), footnote?  (numbered cards)
  columns    : kicker?, headline, columns[{tag,title,points[],alt?}] (<=2), footnote?
  content2col: kicker?, headline, intro?, accent?, columns[{title,points[],accent?}], highlight?
  feature    : kicker, headline({h}), points[], accent?, side?(left|right),
               visual?(bubble|number|file), hook?, hookSub?, bubbleText?
  ecosystem  : kicker?, headline({h}), subhead?, icons[{file,label}]  (file = local PNG path)
  flow       : kicker?, headline, subhead?, stages[{name,sub,owner?,accent?}], footer?
  processflow: kicker?, headline, steps[{title,desc}], highlights[<=2], footer?
  quote      : quote, by?, role?
  cta        : kicker?, headline, points[]?, doorLabel?, link?
Colors accept hex like "#0078D4" (blue), "#8661C5" (purple), "#D83B01" (orange), "#107C10" (green).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "output_path": {
      "description": "Absolute .pptx path to write. Optional; defaults to ~/Downloads/<title>.pptx (or CWD).",
      "type": "string"
    },
    "spec": {
      "description": "Deck spec as a JSON object or JSON string: {deck:{wordmark,footLeft,pageLabel,logo}, slides:[{layout, ...}]}. See the agent docstring for each layout's fields; {h}...{/h} highlights a headline span.",
      "type": "string"
    }
  },
  "required": [
    "spec"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `microsoft_deck_studio_agent.py` and embedded as the fenced Python below (sha256 ad59b5104bdb9c99…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `microsoft_deck_studio_agent.py` first:

```bash
python3 microsoft_deck_studio_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 microsoft_deck_studio_agent.py   # or on stdin
python3 microsoft_deck_studio_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/microsoft_deck_studio_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/microsoft_deck_studio_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/microsoft_deck_studio_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Microsoft Deck Studio — generate a polished, Microsoft-Fluent-styled PowerPoint (.pptx)
from a plain JSON spec of slides. Give it a deck spec; it renders a branded 16:9 deck
(Segoe UI, Fluent palette, brand bar + page footer; no logo unless "logo": true) and returns
the saved file path. python-pptx is imported lazily (auto-installed if missing).

SPEC SHAPE (pass as the `spec` param, JSON string or object):
{
  "deck": { "wordmark":"RAPP · Rapid Agent Prototype Platform",
             "footLeft":"Microsoft · MCAPS", "pageLabel":"Business Overview",
             "logo": false },   (true puts Microsoft's four squares on the slides; only when the person asks for them)
  "slides": [ { "layout":"<name>", ... }, ... ]
}

LAYOUTS (each slide is one object; {h}...{/h} in a headline highlights that span in the accent color):
  title      : title, titleSize?, expand?, tag?, one?            (navy hero cover)
  hero       : kicker, hook, subhead?, proofChips[]?, closingLine?   (dark hook slide)
  statement  : kicker?, headline({h}), sub? OR points[]           (big statement + supports)
  bullets    : kicker?, headline, points[]  ("Lead||rest" bolds the lead)
  steps      : kicker?, headline, steps[{n?,t,d}] (<=3), footnote?  (numbered cards)
  columns    : kicker?, headline, columns[{tag,title,points[],alt?}] (<=2), footnote?
  content2col: kicker?, headline, intro?, accent?, columns[{title,points[],accent?}], highlight?
  feature    : kicker, headline({h}), points[], accent?, side?(left|right),
               visual?(bubble|number|file), hook?, hookSub?, bubbleText?
  ecosystem  : kicker?, headline({h}), subhead?, icons[{file,label}]  (file = local PNG path)
  flow       : kicker?, headline, subhead?, stages[{name,sub,owner?,accent?}], footer?
  processflow: kicker?, headline, steps[{title,desc}], highlights[<=2], footer?
  quote      : quote, by?, role?
  cta        : kicker?, headline, points[]?, doorLabel?, link?
Colors accept hex like "#0078D4" (blue), "#8661C5" (purple), "#D83B01" (orange), "#107C10" (green).
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/microsoft_deck_studio_agent",
    "version": "1.0.2",
    "display_name": "Microsoft Deck Studio",
    "description": "Generate a polished, Microsoft-Fluent-styled PowerPoint (.pptx) deck from a JSON spec of slides and layouts.",
    "author": "Kody Wildfeuer",
    "tags": ["powerpoint", "pptx", "deck", "slides", "presentation", "microsoft", "fluent", "generator", "design"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import os, sys, json, math, re

try:
    from agents.basic_agent import BasicAgent            # RAPP runtime
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:                                   # standalone fallback
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                self.name = name or "BasicAgent"; self.metadata = metadata or {}
            def perform(self, **kwargs): return "Not implemented."
            def system_context(self): return None

# ---- brand strings (set per-render from spec["deck"]) ----
FONT = "Segoe UI"; FONT_SB = "Segoe UI Semibold"
WORDMARK = "RAPP · Rapid Agent Prototype Platform"
FOOT_LEFT = "Microsoft · MCAPS"; FOOT_RIGHT = "Business Overview · v1"; PAGE_LABEL = "Business Overview"
LOGO = False
_ENGINE_READY = False


def _ensure_engine():
    """Import python-pptx (auto-install if missing) and bind pptx symbols + palette as globals."""
    global _ENGINE_READY, Presentation, Inches, Pt, Emu, RGBColor, PP_ALIGN, MSO_ANCHOR, MSO_SHAPE, qn
    global BLUE, BLUE_DK, NAVY, NAVY_DEEP, CYAN, INK, INK_SOFT, MUTED, LINE, SURFACE, WHITE, PAPER, SQ, LIGHTBLUE, PALEBLUE
    if _ENGINE_READY:
        return True, ""

    def _imp():
        global Presentation, Inches, Pt, Emu, RGBColor, PP_ALIGN, MSO_ANCHOR, MSO_SHAPE, qn
        from pptx import Presentation
        from pptx.util import Inches, Pt, Emu
        from pptx.dml.color import RGBColor
        from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
        from pptx.enum.shapes import MSO_SHAPE
        from pptx.oxml.ns import qn
    try:
        _imp()
    except ImportError:
        try:
            import subprocess
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "python-pptx"])
            _imp()
        except Exception as e:
            return False, ("[MicrosoftDeckStudio] needs python-pptx and could not auto-install it. "
                           "Run:  pip install python-pptx   (%s)" % e)
    BLUE = RGBColor(0x00, 0x78, 0xD4); BLUE_DK = RGBColor(0x00, 0x5A, 0x9E); NAVY = RGBColor(0x10, 0x3A, 0x6B)
    NAVY_DEEP = RGBColor(0x0B, 0x2A, 0x4A); CYAN = RGBColor(0x50, 0xE6, 0xFF); INK = RGBColor(0x1B, 0x1A, 0x19)
    INK_SOFT = RGBColor(0x3B, 0x3A, 0x39); MUTED = RGBColor(0x60, 0x5E, 0x5C); LINE = RGBColor(0xE1, 0xDF, 0xDD)
    SURFACE = RGBColor(0xF3, 0xF2, 0xF1); WHITE = RGBColor(0xFF, 0xFF, 0xFF); PAPER = RGBColor(0xFF, 0xFF, 0xFF)
    SQ = [RGBColor(0xF2, 0x50, 0x22), RGBColor(0x7F, 0xBA, 0x00), RGBColor(0x00, 0xA4, 0xEF), RGBColor(0xFF, 0xB9, 0x00)]
    LIGHTBLUE = RGBColor(0xBF, 0xE6, 0xFF); PALEBLUE = RGBColor(0xDC, 0xEE, 0xFF)
    _ENGINE_READY = True
    return True, ""


# ---------- color helpers ----------
def _rgb(h):
    h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
def C(h):
    r, g, b = _rgb(h); return RGBColor(r, g, b)
def lighten(h, f):
    r, g, b = _rgb(h); return RGBColor(int(r + (255 - r) * f), int(g + (255 - g) * f), int(b + (255 - b) * f))
def darken(h, f):
    r, g, b = _rgb(h); return RGBColor(int(r * (1 - f)), int(g * (1 - f)), int(b * (1 - f)))

def slide():
    return prs.slides.add_slide(BLANK)

def rect(s, x, y, w, h, fill=None, line=None, line_w=None, shape=None, shadow=False):
    if shape is None: shape = MSO_SHAPE.RECTANGLE
    sp = s.shapes.add_shape(shape, x, y, w, h)
    if fill is None: sp.fill.background()
    else: sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None: sp.line.fill.background()
    else: sp.line.color.rgb = line; sp.line.width = line_w or Pt(1)
    sp.shadow.inherit = False
    if shadow: _soft_shadow(sp)
    return sp

def _soft_shadow(sp):
    spPr = sp._element.spPr
    for ex in spPr.findall(qn('a:effectLst')): spPr.remove(ex)
    el = spPr.makeelement(qn('a:effectLst'), {})
    sh = el.makeelement(qn('a:outerShdw'), {'blurRad': '90000', 'dist': '40000', 'dir': '5400000', 'rotWithShape': '0'})
    clr = sh.makeelement(qn('a:srgbClr'), {'val': '000000'})
    alpha = clr.makeelement(qn('a:alpha'), {'val': '22000'})
    clr.append(alpha); sh.append(clr); el.append(sh); spPr.append(el)

def grad(sp, c1, c2, angle=45):
    sp.fill.gradient(); stops = sp.fill.gradient_stops
    stops[0].position = 0.0; stops[0].color.rgb = c1
    stops[1].position = 1.0; stops[1].color.rgb = c2
    try: sp.fill.gradient_angle = angle
    except Exception: pass

def txt(s, x, y, w, h, runs, align=None, anchor=None, space_after=None, line_spacing=None, wrap=True):
    if align is None: align = PP_ALIGN.LEFT
    if anchor is None: anchor = MSO_ANCHOR.TOP
    tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        al = para.get("align"); p.alignment = al if al is not None else align
        if line_spacing: p.line_spacing = line_spacing
        if para.get("line_spacing"): p.line_spacing = para["line_spacing"]
        if space_after is not None: p.space_after = Pt(space_after)
        if para.get("space_before") is not None: p.space_before = Pt(para["space_before"])
        if para.get("space_after") is not None: p.space_after = Pt(para["space_after"])
        for rdef in para["runs"]:
            r = p.add_run(); r.text = rdef["t"]; f = r.font
            f.size = Pt(rdef.get("sz", 18)); f.name = rdef.get("font") or FONT
            f.bold = rdef.get("b", False); f.color.rgb = rdef.get("c") if rdef.get("c") is not None else INK
            if rdef.get("spacing") is not None: _letter_spacing(r, rdef["spacing"])
    return tb

def _letter_spacing(run, pts):
    run._r.get_or_add_rPr().set('spc', str(int(pts * 100)))

def R(t, sz=18, c=None, b=False, font=None, spacing=None):
    return {"t": t, "sz": sz, "c": c, "b": b, "font": font, "spacing": spacing}
def P(runs, align=None, sa=None, sb=None, ls=None):
    d = {"runs": runs, "align": align}
    if sa is not None: d["space_after"] = sa
    if sb is not None: d["space_before"] = sb
    if ls is not None: d["line_spacing"] = ls
    return d

def squares(s, x, y, size, gap=None):
    if not LOGO: return   # Microsoft's logo, only for somebody who asks for it
    g = Emu(int(size * 0.14)); pos = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for i, (cx, cy) in enumerate(pos):
        rect(s, x + cx * (size + g), y + cy * (size + g), size, size, fill=SQ[i], shape=MSO_SHAPE.RECTANGLE)

def brandbar(s, dark=False):
    x = Inches(0.55); y = Inches(0.42)
    squares(s, x, y, Inches(0.13))
    name, _, desc = WORDMARK.partition(" · ")
    txt(s, x + (Inches(0.42) if LOGO else 0), y - Inches(0.04), Inches(6.5), Inches(0.4),
        [P([R(name + " ", 14, INK if not dark else WHITE, True),
            R(("· " + desc) if desc else "", 12, MUTED if not dark else LIGHTBLUE)])], anchor=MSO_ANCHOR.MIDDLE)

def pagenum(s, i, dark=False):
    txt(s, SW - Inches(3.1), SH - Inches(0.55), Inches(2.6), Inches(0.35),
        [P([R("%s · %02d" % (PAGE_LABEL, i), 10.5, MUTED if not dark else LIGHTBLUE, spacing=0.6)], align=PP_ALIGN.RIGHT)],
        anchor=MSO_ANCHOR.MIDDLE)

def kicker(s, x, y, text, dark=False):
    rect(s, x, y + Inches(0.10), Inches(0.30), Inches(0.045), fill=BLUE if not dark else CYAN)
    txt(s, x + Inches(0.42), y, Inches(9), Inches(0.35),
        [P([R(text.upper(), 13, BLUE if not dark else CYAN, True, spacing=1.6)])], anchor=MSO_ANCHOR.MIDDLE)

def bg(s, color): rect(s, 0, 0, SW, SH, fill=color)
def bg_grad(s, c1, c2, angle=45):
    sp = rect(s, 0, 0, SW, SH, fill=c1); grad(sp, c1, c2, angle); return sp

def check_list(s, x, y, w, items, gap=None, size=20, dark=False, line_h=None, chk_color=None, chk_bg=None):
    if line_h is None: line_h = Inches(0.72)
    cc = chk_color or (WHITE if dark else BLUE)
    cbg = chk_bg or (RGBColor(0x1C, 0x4E, 0x82) if dark else RGBColor(0xE5, 0xF1, 0xFB))
    cy = y
    for it in items:
        rect(s, x, cy + Inches(0.03), Inches(0.34), Inches(0.34), fill=cbg, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        txt(s, x, cy + Inches(0.03), Inches(0.34), Inches(0.34),
            [P([R("✓", 14, cc, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
        lead, rest = (it.split("||", 1) + [""])[:2] if "||" in it else ("", it)
        runs = []
        if lead: runs.append(R(lead + " ", size, (INK if not dark else WHITE), True))
        runs.append(R(rest, size, (INK_SOFT if not dark else PALEBLUE)))
        txt(s, x + Inches(0.52), cy - Inches(0.02), w - Inches(0.52), line_h, [P(runs, ls=1.08)], anchor=MSO_ANCHOR.TOP)
        cy = cy + line_h
    return cy

# ============================ layout renderers ============================
def render_title(s, d, i):
    bg_grad(s, NAVY_DEEP, RGBColor(0x0E, 0x5A, 0xA7), angle=60)
    rect(s, 0, SH - Inches(0.18), SW, Inches(0.18), fill=BLUE)
    x = Inches(1.0); squares(s, x, Inches(1.1), Inches(0.32))
    tsize = d.get("titleSize", 100); title = d.get("title", "RAPP")
    lh = tsize * 1.08 / 72.0; cpl = max(1, int(11.2 / ((tsize * 0.52) / 72.0)))
    tlines = max(1, math.ceil(len(title) / cpl))
    txt(s, x, Inches(1.62), Inches(11.5), Inches(tlines * lh + 0.3),
        [P([R(title, tsize, WHITE, True, font=FONT_SB)], ls=1.06)])
    cur = 1.62 + tlines * lh + 0.34
    txt(s, x + Inches(0.03), Inches(cur), Inches(11), Inches(0.5),
        [P([R(d.get("expand", "Rapid Agent Prototype Platform"), 20, LIGHTBLUE, True, spacing=0.8)])])
    cur += 0.6
    if d.get("tag"):
        txt(s, x, Inches(cur), Inches(10.8), Inches(1.0), [P([R(d["tag"], 24, RGBColor(0xEA, 0xF6, 0xFF), True)], ls=1.2)]); cur += 0.9
    if d.get("one"):
        txt(s, x, Inches(cur), Inches(10.6), Inches(1.3), [P([R(d["one"], 15.5, RGBColor(0x9F, 0xCB, 0xEE))], ls=1.3)])
    txt(s, x, SH - Inches(0.72), Inches(6.5), Inches(0.4), [P([R(FOOT_LEFT, 13, RGBColor(0x9F, 0xC6, 0xE8), True, spacing=0.8)])])
    txt(s, SW - Inches(4.0), SH - Inches(0.72), Inches(3.0), Inches(0.4),
        [P([R(FOOT_RIGHT, 13, RGBColor(0x9F, 0xC6, 0xE8), spacing=0.8)], align=PP_ALIGN.RIGHT)])

def render_statement(s, d, i):
    bg(s, PAPER); rect(s, 0, 0, Inches(0.16), SH, fill=BLUE); brandbar(s); pagenum(s, i)
    x = Inches(1.0)
    if d.get("kicker"): kicker(s, x, Inches(2.0), d["kicker"])
    head = d.get("headline", ""); runs = []
    for part in re.split(r"(\{h\}.*?\{/h\})", head):
        if part.startswith("{h}"): runs.append(R(part[3:-4], 46, BLUE, True, font=FONT_SB))
        elif part: runs.append(R(part, 46, INK, True, font=FONT_SB))
    txt(s, x, Inches(2.45), Inches(11.4), Inches(1.9), [P(runs, ls=1.06)])
    plain = re.sub(r"\{/?h\}", "", head); hlines = max(1, math.ceil(len(plain) / 34))
    body_top = 2.45 + hlines * 0.70 + 0.42
    if d.get("sub"):
        txt(s, x, Inches(body_top), Inches(10.6), Inches(1.2), [P([R(d["sub"], 22, MUTED)], ls=1.3)])
    if d.get("points"):
        cy = Inches(body_top)
        for pt in d["points"]:
            nl = max(1, math.ceil(len(pt) / max(1, int(10.7 / ((18.5 * 0.52) / 72.0)))))
            rect(s, x, cy + Inches(0.12), Inches(0.13), Inches(0.13), fill=BLUE, shape=MSO_SHAPE.OVAL)
            txt(s, x + Inches(0.34), cy, Inches(10.7), Inches(0.32 * nl + 0.1), [P([R(pt, 18.5, INK_SOFT)], ls=1.15)], anchor=MSO_ANCHOR.TOP)
            cy = cy + Inches(0.30 * nl + 0.32)

def render_bullets(s, d, i):
    bg(s, PAPER); brandbar(s); pagenum(s, i); x = Inches(1.0)
    if d.get("kicker"): kicker(s, x, Inches(1.15), d["kicker"])
    txt(s, x, Inches(1.65), Inches(11.2), Inches(1.4), [P([R(d.get("headline", ""), 38, INK, True, font=FONT_SB)], ls=1.05)])
    pts = d.get("points", []); n = len(pts)
    if n <= 3:   size, line_h, y0 = 23, Inches(1.02), Inches(3.45)
    elif n == 4: size, line_h, y0 = 21, Inches(0.88), Inches(3.15)
    else:        size, line_h, y0 = 19.5, Inches(0.76), Inches(3.0)
    check_list(s, x, y0, Inches(11.0), pts, size=size, line_h=line_h)

def render_steps(s, d, i):
    bg(s, PAPER); brandbar(s); pagenum(s, i); x = Inches(1.0)
    if d.get("kicker"): kicker(s, x, Inches(1.15), d["kicker"])
    txt(s, x, Inches(1.65), Inches(11.2), Inches(1.2), [P([R(d.get("headline", ""), 36, INK, True, font=FONT_SB)], ls=1.05)])
    steps = d.get("steps", []); gap = Inches(0.4); total_w = Inches(11.33); cw = (total_w - gap * 2) / 3
    y = Inches(3.1); ch = Inches(3.3)
    for idx, st in enumerate(steps[:3]):
        cx = x + idx * (cw + gap)
        rect(s, cx, y, cw, ch, fill=WHITE, line=LINE, line_w=Pt(1), shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
        rect(s, cx, y + Inches(0.2), Inches(0.09), ch - Inches(0.4), fill=BLUE)
        rect(s, cx + Inches(0.42), y + Inches(0.4), Inches(0.7), Inches(0.7), fill=BLUE, shape=MSO_SHAPE.OVAL)
        txt(s, cx + Inches(0.42), y + Inches(0.4), Inches(0.7), Inches(0.7),
            [P([R(st.get("n", str(idx + 1)), 24, WHITE, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
        txt(s, cx + Inches(0.42), y + Inches(1.28), cw - Inches(0.84), Inches(0.82),
            [P([R(st.get("t", ""), 21, INK, True, font=FONT_SB)], ls=1.05)], anchor=MSO_ANCHOR.TOP)
        txt(s, cx + Inches(0.42), y + Inches(2.18), cw - Inches(0.84), Inches(0.9),
            [P([R(st.get("d", ""), 15.5, MUTED)], ls=1.18)], anchor=MSO_ANCHOR.TOP)
    if d.get("footnote"):
        fy = y + ch + Inches(0.32); rect(s, x, fy + Inches(0.04), Inches(0.30), Inches(0.045), fill=BLUE)
        txt(s, x + Inches(0.42), fy - Inches(0.08), Inches(8.3), Inches(0.6), [P([R(d["footnote"], 17, INK_SOFT, True)], ls=1.15)])

def render_columns(s, d, i):
    bg(s, PAPER); brandbar(s); pagenum(s, i); x = Inches(1.0)
    if d.get("kicker"): kicker(s, x, Inches(1.15), d["kicker"])
    txt(s, x, Inches(1.65), Inches(11.2), Inches(1.2), [P([R(d.get("headline", ""), 36, INK, True, font=FONT_SB)], ls=1.05)])
    cols = d.get("columns", []); gap = Inches(0.45); total = Inches(11.33); cw = (total - gap) / 2
    y = Inches(2.9); ch = Inches(3.55); pad = Inches(0.5); inner_w_in = (cw - pad * 2) / 914400.0
    for idx, c in enumerate(cols[:2]):
        cx = x + idx * (cw + gap); alt = c.get("alt", False)
        card = rect(s, cx, y, cw, ch, fill=(NAVY if alt else WHITE), line=(None if alt else LINE), line_w=Pt(1),
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
        if alt: grad(card, NAVY, RGBColor(0x0E, 0x5A, 0xA7), 60)
        txt(s, cx + pad, y + Inches(0.42), cw - pad * 2, Inches(0.35),
            [P([R(c.get("tag", "").upper(), 12.5, (CYAN if alt else BLUE), True, spacing=1.4)])])
        txt(s, cx + pad, y + Inches(0.82), cw - pad * 2, Inches(0.7),
            [P([R(c.get("title", ""), 25, (WHITE if alt else INK), True, font=FONT_SB)], ls=1.05)])
        cy = y + Inches(1.65)
        for pt in c.get("points", []):
            nl = max(1, math.ceil(len(pt) / max(1, int(inner_w_in / ((17.5 * 0.52) / 72.0)))))
            rect(s, cx + pad, cy + Inches(0.10), Inches(0.13), Inches(0.13), fill=(CYAN if alt else BLUE), shape=MSO_SHAPE.OVAL)
            txt(s, cx + pad + Inches(0.34), cy - Inches(0.02), cw - pad * 2 - Inches(0.34), Inches(0.34 * nl + 0.1),
                [P([R(pt, 17.5, (PALEBLUE if alt else INK_SOFT))], ls=1.12)], anchor=MSO_ANCHOR.TOP)
            cy = cy + Inches(0.30 * nl + 0.30)
    if d.get("footnote"):
        fy = y + ch + Inches(0.28); rect(s, x, fy + Inches(0.04), Inches(0.30), Inches(0.045), fill=BLUE)
        txt(s, x + Inches(0.42), fy - Inches(0.06), Inches(8.6), Inches(0.5), [P([R(d["footnote"], 16, INK_SOFT, True)], ls=1.1)])

def render_quote(s, d, i):
    bg_grad(s, RGBColor(0xF3, 0xF8, 0xFE), WHITE, 60); brandbar(s); pagenum(s, i); x = Inches(1.35)
    bar = rect(s, Inches(1.0), Inches(2.05), Inches(0.13), Inches(3.0), fill=BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    grad(bar, BLUE, CYAN, 90); squares(s, x, Inches(2.0), Inches(0.13))
    txt(s, x, Inches(2.55), Inches(10.6), Inches(2.6), [P([R(d.get("quote", ""), 38, INK, True, font=FONT_SB)], ls=1.16)], anchor=MSO_ANCHOR.TOP)
    by = d.get("by", ""); role = d.get("role", "")
    rect(s, x, Inches(5.6), Inches(0.30), Inches(0.045), fill=BLUE)
    txt(s, x + Inches(0.42), Inches(5.4), Inches(11), Inches(0.6),
        [P([R(by, 19, BLUE_DK, True), R(("   ·   " + role) if role else "", 17, MUTED)])], anchor=MSO_ANCHOR.MIDDLE)

def render_cta(s, d, i):
    bg_grad(s, NAVY_DEEP, RGBColor(0x0E, 0x5A, 0xA7), 60); rect(s, 0, SH - Inches(0.18), SW, Inches(0.18), fill=BLUE)
    squares(s, Inches(0.55), Inches(0.5), Inches(0.12)); x = Inches(1.0)
    if d.get("kicker"):
        txt(s, x, Inches(1.5), Inches(9), Inches(0.4), [P([R(d["kicker"].upper(), 13, CYAN, True, spacing=1.6)])])
    head = d.get("headline", "")
    txt(s, x, Inches(1.95), Inches(11.4), Inches(1.5), [P([R(head, 48, WHITE, True, font=FONT_SB)], ls=1.05)])
    hlines = max(1, math.ceil(len(head) / 32)); pts_top = 1.95 + hlines * 0.72 + 0.34
    if d.get("points"):
        check_list(s, x, Inches(pts_top), Inches(11.0), d["points"], size=19, dark=True, line_h=Inches(0.66))
    if d.get("link"):
        by = Inches(5.95)
        rect(s, x, by, Inches(7.4), Inches(0.95), fill=WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
        rect(s, x + Inches(0.28), by + Inches(0.235), Inches(0.48), Inches(0.48), fill=BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        txt(s, x + Inches(0.28), by + Inches(0.20), Inches(0.48), Inches(0.52),
            [P([R("↓", 22, WHITE, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
        txt(s, x + Inches(0.95), by, Inches(6.3), Inches(0.95),
            [P([R((d.get("doorLabel", "Start here") + "   "), 19, BLUE_DK, True), R(d.get("link", ""), 18, BLUE, font="Consolas")])], anchor=MSO_ANCHOR.MIDDLE)

def _feature_visual(s, d, px, py, pw, ph, ah):
    accent = C(ah); v = d.get("visual", "number")
    if v == "number":
        txt(s, px, py + Inches(1.25), pw, Inches(2.0), [P([R(d.get("hook", "~30"), 132, WHITE, True, font=FONT_SB)], align=PP_ALIGN.CENTER)])
        if d.get("hookSub"):
            txt(s, px, py + Inches(3.5), pw, Inches(0.7), [P([R(d["hookSub"], 22, WHITE, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
    elif v == "bubble":
        bw = pw - Inches(1.0); bx = px + Inches(0.5); byy = py + Inches(1.1); bh = Inches(2.35)
        cb = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, bx, byy, bw, bh)
        cb.fill.solid(); cb.fill.fore_color.rgb = WHITE; cb.line.fill.background(); cb.shadow.inherit = False; _soft_shadow(cb)
        tf = cb.text_frame; tf.word_wrap = True
        tf.margin_left = Inches(0.3); tf.margin_right = Inches(0.3); tf.margin_top = Inches(0.2); tf.margin_bottom = Inches(0.35)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE; p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = d.get("bubbleText", "“What's my biggest risk today?”")
        r.font.size = Pt(21); r.font.name = FONT_SB; r.font.bold = True; r.font.color.rgb = darken(ah, 0.15)
        if d.get("hookSub"):
            txt(s, px, py + ph - Inches(1.15), pw, Inches(0.8), [P([R(d["hookSub"], 20, WHITE, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
    elif v == "file":
        cwd = Inches(2.3); chh = Inches(2.85); cxm = px + pw / 2; fy = py + Inches(1.0)
        rect(s, cxm - cwd / 2 + Inches(0.42), fy + Inches(0.4), cwd, chh, fill=lighten(ah, 0.72), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        fx = cxm - cwd / 2 - Inches(0.18)
        rect(s, fx, fy, cwd, chh, fill=WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
        rect(s, fx, fy, cwd, Inches(0.6), fill=accent, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        rect(s, fx, fy + Inches(0.3), cwd, Inches(0.3), fill=accent)
        txt(s, fx + Inches(0.22), fy, cwd - Inches(0.4), Inches(0.6), [P([R(d.get("fileName", "solution.rapp"), 14, WHITE, True, font=FONT_SB)])], anchor=MSO_ANCHOR.MIDDLE)
        ly = fy + Inches(0.92)
        for wln in [1.7, 1.85, 1.45, 1.75]:
            rect(s, fx + Inches(0.24), ly, Inches(wln), Inches(0.12), fill=lighten(ah, 0.55), shape=MSO_SHAPE.ROUNDED_RECTANGLE); ly += Inches(0.42)
        if d.get("hookSub"):
            txt(s, px, py + ph - Inches(1.0), pw, Inches(0.7), [P([R(d["hookSub"], 20, WHITE, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)

def render_feature(s, d, i):
    bg(s, PAPER); ah = d.get("accent", "#0078D4"); accent = C(ah); side = d.get("side", "right")
    pw = Inches(4.7); ph = Inches(5.3); ptop = Inches(1.1)
    if side == "left": px = Inches(0.5); cx = Inches(5.7); cw = Inches(6.9)
    else: px = SW - Inches(5.2); cx = Inches(1.0); cw = Inches(6.6)
    panel = rect(s, px, ptop, pw, ph, fill=accent, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True); grad(panel, accent, darken(ah, 0.30), 60)
    _feature_visual(s, d, px, ptop, pw, ph, ah); brandbar(s); pagenum(s, i)
    ky = Inches(1.5); rect(s, cx, ky + Inches(0.10), Inches(0.30), Inches(0.045), fill=accent)
    txt(s, cx + Inches(0.42), ky, Inches(6), Inches(0.35), [P([R(d.get("kicker", "").upper(), 13, accent, True, spacing=1.6)])], anchor=MSO_ANCHOR.MIDDLE)
    head = d.get("headline", ""); runs = []
    for part in re.split(r"(\{h\}.*?\{/h\})", head):
        if part.startswith("{h}"): runs.append(R(part[3:-4], 40, accent, True, font=FONT_SB))
        elif part: runs.append(R(part, 40, INK, True, font=FONT_SB))
    txt(s, cx, Inches(2.05), cw, Inches(1.7), [P(runs, ls=1.05)])
    plain = re.sub(r"\{/?h\}", "", head); cwin = cw / 914400.0
    hlines = max(1, math.ceil(len(plain) / max(1, int(cwin / ((40 * 0.52) / 72.0)))))
    body_top = 2.05 + hlines * 0.62 + 0.44
    check_list(s, cx, Inches(body_top), cw, d.get("points", []), size=19, line_h=Inches(0.82), chk_color=accent, chk_bg=lighten(ah, 0.86))

def render_hero(s, d, i):
    bg_grad(s, NAVY_DEEP, RGBColor(0x0E, 0x3E, 0x72), angle=55); rect(s, 0, SH - Inches(0.18), SW, Inches(0.18), fill=BLUE)
    brandbar(s, dark=True); pagenum(s, i, dark=True); x = Inches(1.0)
    txt(s, x, Inches(1.5), Inches(10), Inches(0.4), [P([R(d.get("kicker", "THE BIG IDEA").upper(), 14, CYAN, True, spacing=2.2)])])
    hook = d.get("hook", ""); hs = 46
    while hs > 30:
        cpl = max(1, int(11.3 / ((hs * 0.52) / 72.0)))
        if math.ceil(len(hook) / cpl) <= 2: break
        hs -= 2
    cpl = max(1, int(11.3 / ((hs * 0.52) / 72.0))); hlines = max(1, math.ceil(len(hook) / cpl))
    txt(s, x, Inches(2.12), Inches(11.5), Inches(hlines * 0.85 + 0.3), [P([R(hook, hs, WHITE, True, font=FONT_SB)], ls=1.06)])
    cur = 2.12 + hlines * (hs * 1.06 / 72.0) + 0.42
    if d.get("subhead"):
        txt(s, x, Inches(cur), Inches(10.9), Inches(1.0), [P([R(d["subhead"], 20, RGBColor(0xBF, 0xE6, 0xFF))], ls=1.3)])
        cur += 0.42 * max(1, math.ceil(len(d["subhead"]) / 95)) + 0.35
    chip_cols = [BLUE, C("#107C10"), C("#D83B01"), C("#8661C5")]; cxp = Inches(1.0); cyp = Inches(cur + 0.05)
    for idx, ch in enumerate(d.get("proofChips", [])):
        w = Inches(0.55 + 0.125 * len(ch))
        rect(s, cxp, cyp, w, Inches(0.56), fill=chip_cols[idx % len(chip_cols)], shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        txt(s, cxp, cyp, w, Inches(0.56), [P([R(ch, 15, WHITE, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE); cxp = cxp + w + Inches(0.22)
    if d.get("closingLine"):
        txt(s, x, SH - Inches(1.28), Inches(11), Inches(0.7), [P([R(d["closingLine"], 18, CYAN, True)], ls=1.2)])

def render_ecosystem(s, d, i):
    bg(s, PAPER); brandbar(s); pagenum(s, i); x = Inches(1.0)
    if d.get("kicker"): kicker(s, x, Inches(1.05), d["kicker"])
    head = d.get("headline", ""); runs = []
    for part in re.split(r"(\{h\}.*?\{/h\})", head):
        if part.startswith("{h}"): runs.append(R(part[3:-4], 38, BLUE, True, font=FONT_SB))
        elif part: runs.append(R(part, 38, INK, True, font=FONT_SB))
    txt(s, x, Inches(1.5), Inches(11.5), Inches(1.3), [P(runs, ls=1.05)])
    plain = re.sub(r"\{/?h\}", "", head); hlines = max(1, math.ceil(len(plain) / max(1, int(11.5 / ((38 * 0.52) / 72.0)))))
    cur = 1.5 + hlines * 0.58 + 0.22; pw = Inches(4.9)
    rect(s, x, Inches(cur), pw, Inches(0.5), fill=C("#0B2A4A"), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s, x, Inches(cur), pw, Inches(0.5), [P([R(d.get("badge", "●  Runs LOCAL · one file · no cloud to babysit"), 13, WHITE, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
    cur += 0.66
    if d.get("subhead"):
        subl = max(1, math.ceil(len(d["subhead"]) / 88))
        txt(s, x, Inches(cur), Inches(11.2), Inches(0.42 * subl + 0.2), [P([R(d["subhead"], 18, MUTED)], ls=1.25)]); cur += 0.42 * subl + 0.26
    txt(s, x, Inches(cur), Inches(11), Inches(0.35), [P([R(d.get("rail", "TRANSLATES INTO"), 13, BLUE, True, spacing=2.2)])])
    icons = d.get("icons", []); n = max(1, len(icons)); band_x = 1.0; band_w = 11.33; colw = band_w / n; iy = cur + 0.48
    for idx, ic in enumerate(icons):
        cxc = band_x + colw * idx + colw / 2
        try:
            pic = s.shapes.add_picture(ic["file"], Inches(cxc - 0.4), Inches(iy), height=Inches(0.8)); pic.left = int(Inches(cxc) - pic.width / 2)
        except Exception:
            rect(s, Inches(cxc - 0.4), Inches(iy), Inches(0.8), Inches(0.8), fill=lighten("#0078D4", 0.85), line=LINE, line_w=Pt(1), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        txt(s, Inches(band_x + colw * idx), Inches(iy + 0.92), Inches(colw), Inches(0.5), [P([R(ic.get("label", ""), 11, INK_SOFT, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.TOP)

def render_flow(s, d, i):
    bg(s, PAPER); brandbar(s); pagenum(s, i); x = Inches(1.0)
    if d.get("kicker"): kicker(s, x, Inches(1.0), d["kicker"])
    txt(s, x, Inches(1.42), Inches(11.4), Inches(0.9), [P([R(d.get("headline", ""), 40, INK, True, font=FONT_SB)])])
    if d.get("subhead"): txt(s, x, Inches(2.4), Inches(11), Inches(0.6), [P([R(d["subhead"], 19, MUTED)], ls=1.2)])
    stages = d.get("stages", []); n = max(1, len(stages)); band_w = 11.33; arrow_w = 0.34; chip_w = (band_w - (n - 1) * arrow_w) / n
    cy = 3.35; chh = 1.28; cxp = 1.0
    for idx, st in enumerate(stages):
        ah = st.get("accent"); acc = C(ah) if ah else None; fill = lighten(ah, 0.86) if ah else RGBColor(0xF3, 0xF2, 0xF1)
        rect(s, Inches(cxp), Inches(cy), Inches(chip_w), Inches(chh), fill=fill, line=(acc if acc else LINE), line_w=Pt(1.75 if acc else 1), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        txt(s, Inches(cxp), Inches(cy + 0.2), Inches(chip_w), Inches(0.4), [P([R(st["name"].upper(), 13.5, (acc if acc else INK), True, font=FONT_SB)], align=PP_ALIGN.CENTER)])
        txt(s, Inches(cxp + 0.1), Inches(cy + 0.62), Inches(chip_w - 0.2), Inches(0.55), [P([R(st.get("sub", ""), 10.5, MUTED)], align=PP_ALIGN.CENTER, ls=1.05)])
        if st.get("owner"):
            txt(s, Inches(cxp - 0.1), Inches(cy + chh + 0.1), Inches(chip_w + 0.2), Inches(0.35), [P([R("▲ " + st["owner"], 12, acc, True)], align=PP_ALIGN.CENTER)])
        cxp += chip_w
        if idx < n - 1:
            txt(s, Inches(cxp), Inches(cy + 0.32), Inches(arrow_w), Inches(0.5), [P([R("→", 19, MUTED, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE); cxp += arrow_w
    if d.get("footer"):
        fby = 5.5; rect(s, x, Inches(fby), Inches(11.33), Inches(1.2), fill=RGBColor(0xF3, 0xF8, 0xFE), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        rect(s, x, Inches(fby), Inches(0.09), Inches(1.2), fill=BLUE)
        txt(s, x + Inches(0.34), Inches(fby), Inches(10.7), Inches(1.2), [P([R(d["footer"], 14.5, INK_SOFT)], ls=1.25)], anchor=MSO_ANCHOR.MIDDLE)

def render_content2col(s, d, i):
    bg(s, PAPER); brandbar(s); pagenum(s, i); ah = d.get("accent", "#0078D4"); accent = C(ah); x = Inches(1.0)
    if d.get("kicker"): kicker(s, x, Inches(1.0), d["kicker"])
    head = d.get("headline", "")
    txt(s, x, Inches(1.42), Inches(11.4), Inches(1.0), [P([R(head, 29, INK, True, font=FONT_SB)], ls=1.03)])
    hl = max(1, math.ceil(len(head) / max(1, int(11.4 / ((29 * 0.52) / 72.0))))); hy = 1.42 + hl * 0.45 + 0.14
    if d.get("intro"):
        il = max(1, math.ceil(len(d["intro"]) / 108))
        txt(s, x, Inches(hy), Inches(11.2), Inches(0.36 * il + 0.15), [P([R(d["intro"], 15, MUTED)], ls=1.22)]); hy += 0.34 * il + 0.2
    hi = d.get("highlight", ""); hib = max(1, math.ceil(len(hi) / 118)) if hi else 0
    hbar_h = (0.32 * hib + 0.3) if hi else 0; hbar_y = 6.86 - hbar_h; cards_top = hy + 0.05
    cards_bot = (hbar_y - 0.22) if hi else 6.62; ch_in = cards_bot - cards_top
    cols = d.get("columns", []); gap = 0.4; total = 11.33; cw = (total - gap) / 2; inner_w = cw - 0.8
    for idx, c in enumerate(cols[:2]):
        cah = c.get("accent", ah); cac = C(cah); cx = x + Inches(idx * (cw + gap))
        rect(s, cx, Inches(cards_top), Inches(cw), Inches(ch_in), fill=WHITE, line=LINE, line_w=Pt(1), shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
        rect(s, cx, Inches(cards_top), Inches(cw), Inches(0.5), fill=cac, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        rect(s, cx, Inches(cards_top + 0.25), Inches(cw), Inches(0.25), fill=cac)
        txt(s, cx + Inches(0.32), Inches(cards_top), Inches(cw - 0.6), Inches(0.5), [P([R(c.get("title", ""), 14.5, WHITE, True, font=FONT_SB)], ls=1.0)], anchor=MSO_ANCHOR.MIDDLE)
        by = cards_top + 0.72
        for pt in c.get("points", []):
            nl = max(1, math.ceil(len(pt) / max(1, int((inner_w - 0.3) / ((13 * 0.52) / 72.0)))))
            rect(s, cx + Inches(0.34), Inches(by + 0.07), Inches(0.1), Inches(0.1), fill=cac, shape=MSO_SHAPE.OVAL)
            txt(s, cx + Inches(0.58), Inches(by), Inches(cw - 0.9), Inches(0.24 * nl + 0.1), [P([R(pt, 13, INK_SOFT)], ls=1.16)], anchor=MSO_ANCHOR.TOP); by += 0.225 * nl + 0.16
    if hi:
        rect(s, x, Inches(hbar_y), Inches(11.33), Inches(hbar_h), fill=lighten(ah, 0.86), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        rect(s, x, Inches(hbar_y), Inches(0.09), Inches(hbar_h), fill=accent)
        txt(s, x + Inches(0.32), Inches(hbar_y), Inches(10.7), Inches(hbar_h), [P([R(hi, 13.5, darken(ah, 0.12), True)], ls=1.18)], anchor=MSO_ANCHOR.MIDDLE)

def render_processflow(s, d, i):
    bg(s, PAPER); brandbar(s); x = Inches(1.0)
    if d.get("kicker"): kicker(s, x, Inches(1.05), d["kicker"])
    txt(s, x, Inches(1.52), Inches(11.6), Inches(0.8), [P([R(d.get("headline", ""), 34, INK, True, font=FONT_SB)])])
    steps = d.get("steps", []); n = max(1, len(steps)); aw = 0.28; total = 11.33; cw = (total - (n - 1) * aw) / n
    cy = 2.9; chh = 2.95; cxp = 1.0; pal = [C("#0078D4"), C("#8661C5"), C("#D83B01"), C("#107C10"), C("#0E5AA7"), C("#5C2D91")]
    for idx, st in enumerate(steps):
        acc = pal[idx % len(pal)]
        rect(s, Inches(cxp), Inches(cy), Inches(cw), Inches(chh), fill=WHITE, line=LINE, line_w=Pt(1), shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
        rect(s, Inches(cxp), Inches(cy), Inches(cw), Inches(0.09), fill=acc, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        rect(s, Inches(cxp + 0.28), Inches(cy + 0.3), Inches(0.5), Inches(0.5), fill=acc, shape=MSO_SHAPE.OVAL)
        txt(s, Inches(cxp + 0.28), Inches(cy + 0.3), Inches(0.5), Inches(0.5), [P([R(str(idx + 1), 19, WHITE, True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
        txt(s, Inches(cxp + 0.26), Inches(cy + 0.92), Inches(cw - 0.48), Inches(0.55), [P([R(st.get("title", ""), 15, INK, True, font=FONT_SB)], ls=1.02)])
        txt(s, Inches(cxp + 0.26), Inches(cy + 1.46), Inches(cw - 0.48), Inches(1.35), [P([R(st.get("desc", ""), 10.5, MUTED)], ls=1.18)])
        cxp += cw
        if idx < n - 1:
            txt(s, Inches(cxp), Inches(cy + chh / 2 - 0.28), Inches(aw), Inches(0.55), [P([R("›", 27, C("#BFBFBF"), True)], align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE); cxp += aw
    hs = d.get("highlights", [])
    if hs:
        hy = 6.15; hgap = 0.4; hw = (11.33 - hgap) / 2
        for j, ht in enumerate(hs[:2]):
            hx = 1.0 + j * (hw + hgap)
            rect(s, Inches(hx), Inches(hy), Inches(hw), Inches(0.75), fill=RGBColor(0xF3, 0xF8, 0xFE), shape=MSO_SHAPE.ROUNDED_RECTANGLE)
            rect(s, Inches(hx), Inches(hy), Inches(0.08), Inches(0.75), fill=BLUE)
            txt(s, Inches(hx + 0.28), Inches(hy), Inches(hw - 0.52), Inches(0.75), [P([R(ht, 12.5, INK_SOFT, True)], ls=1.15)], anchor=MSO_ANCHOR.MIDDLE)
    txt(s, SW - Inches(4.5), SH - Inches(0.62), Inches(4.0), Inches(0.35), [P([R(d.get("footer", "Confidential"), 10.5, MUTED, spacing=0.5)], align=PP_ALIGN.RIGHT)], anchor=MSO_ANCHOR.MIDDLE)


def _render_dict():
    return {
        "title": render_title, "statement": render_statement, "bullets": render_bullets, "steps": render_steps,
        "columns": render_columns, "quote": render_quote, "cta": render_cta, "feature": render_feature,
        "hero": render_hero, "ecosystem": render_ecosystem, "flow": render_flow,
        "content2col": render_content2col, "processflow": render_processflow,
    }

def _build_deck(spec, out_path):
    global prs, SW, SH, BLANK, WORDMARK, FOOT_LEFT, FOOT_RIGHT, PAGE_LABEL, LOGO
    deck = spec.get("deck", {}) or {}
    WORDMARK = deck.get("wordmark", "RAPP · Rapid Agent Prototype Platform")
    FOOT_LEFT = deck.get("footLeft", "Microsoft · MCAPS")
    FOOT_RIGHT = deck.get("footRight", "Business Overview · v1")
    PAGE_LABEL = deck.get("pageLabel", "Business Overview")
    LOGO = deck.get("logo") is True
    prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
    BLANK = prs.slide_layouts[6]; SW, SH = prs.slide_width, prs.slide_height
    R_ = _render_dict()
    for idx, sd in enumerate(spec.get("slides", []), start=1):
        s = slide(); layout = sd.get("layout", "bullets")
        if layout == "title":
            merged = dict(deck); merged.update(sd); render_title(s, merged, idx)
        else:
            R_.get(layout, render_bullets)(s, sd, idx)
    prs.save(out_path)
    return len(spec.get("slides", []))

def _default_path(spec):
    deck = spec.get("deck", {}) or {}; slides = spec.get("slides", []) or [{}]
    title = deck.get("title") or slides[0].get("headline") or slides[0].get("title") or "RAPP_Deck"
    base = re.sub(r"[^A-Za-z0-9]+", "_", str(title)).strip("_")[:48] or "RAPP_Deck"
    dl = os.path.expanduser("~/Downloads")
    return os.path.join(dl if os.path.isdir(dl) else os.getcwd(), base + ".pptx")


class MicrosoftDeckStudio(BasicAgent):
    def __init__(self):
        self.name = "MicrosoftDeckStudio"
        self.metadata = {
            "name": self.name,
            "description": ("Generate a polished, Microsoft-Fluent-styled PowerPoint (.pptx) from a JSON spec of slides. "
                            "Supported layouts: title, hero, statement, bullets, steps, columns, content2col, feature, "
                            "ecosystem, flow, processflow, quote, cta. Returns the saved .pptx path."),
            "parameters": {
                "type": "object",
                "properties": {
                    "spec": {"type": "string", "description": "Deck spec as a JSON object or JSON string: {deck:{wordmark,footLeft,pageLabel,logo}, slides:[{layout, ...}]}. See the agent docstring for each layout's fields; {h}...{/h} highlights a headline span."},
                    "output_path": {"type": "string", "description": "Absolute .pptx path to write. Optional; defaults to ~/Downloads/<title>.pptx (or CWD)."},
                },
                "required": ["spec"],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        spec = kwargs.get("spec")
        if spec is None:
            return "[MicrosoftDeckStudio] 'spec' is required — a JSON object (or string) with a 'slides' array."
        if isinstance(spec, str):
            try:
                spec = json.loads(spec)
            except Exception as e:
                return "[MicrosoftDeckStudio] could not parse 'spec' JSON: %s" % e
        if not isinstance(spec, dict) or not spec.get("slides"):
            return "[MicrosoftDeckStudio] 'spec' must be an object with a non-empty 'slides' array."
        ok, msg = _ensure_engine()
        if not ok:
            return msg
        out = kwargs.get("output_path") or _default_path(spec)
        try:
            out = os.path.abspath(os.path.expanduser(out))
            d = os.path.dirname(out)
            if d and not os.path.isdir(d):
                os.makedirs(d, exist_ok=True)
            n = _build_deck(spec, out)
        except Exception as e:
            return "[MicrosoftDeckStudio] render failed: %s: %s" % (type(e).__name__, e)
        return "[MicrosoftDeckStudio] Generated a %d-slide Microsoft-styled deck -> %s" % (n, out)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
