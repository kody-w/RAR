---
name: "rar-kody-w-microsoft-deck-studio"
description: "Generate a polished, Microsoft-Fluent-styled PowerPoint (.pptx) from a JSON spec of slides. Supported layouts: title, hero, statement, bullets, steps, columns, content2col, feature, ecosystem, flow, processflow, quote, cta. Returns the saved .pptx path."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/microsoft_deck_studio_agent", "rar_sha256": "1ff2b23806ff4a7ce64b9b4d21f249ac53e9a6efd5b57b839e95a9077e2e68f0", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["powerpoint", "pptx", "deck", "slides", "presentation", "microsoft", "fluent", "generator", "design"]}
---

Microsoft Deck Studio — generate a polished, Microsoft-Fluent-styled PowerPoint (.pptx)
from a plain JSON spec of slides. Give it a deck spec; it renders a branded 16:9 deck
(Segoe UI, Fluent palette, Microsoft 4-square mark, brand bar + page footer) and returns
the saved file path. python-pptx is imported lazily (auto-installed if missing).

SPEC SHAPE (pass as the `spec` param, JSON string or object):
{
  "deck": { "wordmark":"RAPP · Rapid Agent Prototype Platform",
             "footLeft":"Microsoft · MCAPS", "pageLabel":"Business Overview" },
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
      "description": "Deck spec as a JSON object or JSON string: {deck:{wordmark,footLeft,pageLabel}, slides:[{layout, ...}]}. See the agent docstring for each layout's fields; {h}...{/h} highlights a headline span.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `microsoft_deck_studio_agent.py` and embedded as the fenced Python below (sha256 1ff2b23806ff4a7c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `microsoft_deck_studio_agent.py` first:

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
(Segoe UI, Fluent palette, Microsoft 4-square mark, brand bar + page footer) and returns
the saved file path. python-pptx is imported lazily (auto-installed if missing).

SPEC SHAPE (pass as the `spec` param, JSON string or object):
{
  "deck": { "wordmark":"RAPP · Rapid Agent Prototype Platform",
             "footLeft":"Microsoft · MCAPS", "pageLabel":"Business Overview" },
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
    "version": "1.0.1",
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
    g = Emu(int(size * 0.14)); pos = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for i, (cx, cy) in enumerate(pos):
        rect(s, x + cx * (size + g), y + cy * (size + g), size, size, fill=SQ[i], shape=MSO_SHAPE.RECTANGLE)

def brandbar(s, dark=False):
    x = Inches(0.55); y = Inches(0.42)
    squares(s, x, y, Inches(0.13))
    name, _, desc = WORDMARK.partition(" · ")
    txt(s, x + Inches(0.42), y - Inches(0.04), Inches(6.5), Inches(0.4),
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
    global prs, SW, SH, BLANK, WORDMARK, FOOT_LEFT, FOOT_RIGHT, PAGE_LABEL
    deck = spec.get("deck", {}) or {}
    WORDMARK = deck.get("wordmark", "RAPP · Rapid Agent Prototype Platform")
    FOOT_LEFT = deck.get("footLeft", "Microsoft · MCAPS")
    FOOT_RIGHT = deck.get("footRight", "Business Overview · v1")
    PAGE_LABEL = deck.get("pageLabel", "Business Overview")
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
                    "spec": {"type": "string", "description": "Deck spec as a JSON object or JSON string: {deck:{wordmark,footLeft,pageLabel}, slides:[{layout, ...}]}. See the agent docstring for each layout's fields; {h}...{/h} highlights a headline span."},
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
