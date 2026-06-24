"""Shared theme + diagram primitives for the AI Agent Tech News 2026-06 deck.

All per-slide builders import from this module so the deck stays visually
consistent. Slide builders receive a `prs` (Presentation) and use these helpers
to add a blank slide and draw boxes, arrows, chips, tables, icons, etc.

Design language: figure-first. Minimal long paragraphs. Color-coded by vendor
(Anthropic = warm coral, OpenAI = teal/green), with a dark editorial accent.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import MSO_AUTO_SIZE
from pptx.oxml.ns import qn

# ----------------------------------------------------------------------------
# Canvas (16:9 widescreen)
# ----------------------------------------------------------------------------
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# ----------------------------------------------------------------------------
# Palette
# ----------------------------------------------------------------------------
INK        = RGBColor(0x1A, 0x1C, 0x22)   # near-black text
INK_SOFT   = RGBColor(0x4A, 0x4F, 0x5C)   # secondary text
MUTED      = RGBColor(0x8A, 0x90, 0x9C)   # captions
PAPER      = RGBColor(0xF7, 0xF6, 0xF3)   # warm off-white background
CARD       = RGBColor(0xFF, 0xFF, 0xFF)   # card fill
LINE       = RGBColor(0xE2, 0xDF, 0xD8)   # hairline / borders

# Vendor accents
ANTHROPIC  = RGBColor(0xD9, 0x73, 0x57)   # coral / clay (Claude)
ANTHROPIC_D= RGBColor(0xB4, 0x52, 0x39)
ANTHROPIC_L= RGBColor(0xF6, 0xE6, 0xDF)   # tint
OPENAI     = RGBColor(0x10, 0xA3, 0x7F)   # teal-green (Codex)
OPENAI_D   = RGBColor(0x0B, 0x7A, 0x5E)
OPENAI_L   = RGBColor(0xDF, 0xF1, 0xEC)   # tint

# Neutral / utility accents
ACCENT     = RGBColor(0x3B, 0x5B, 0xDB)   # blue for benchmarks / neutral
ACCENT_L   = RGBColor(0xE2, 0xE8, 0xFB)
GOLD       = RGBColor(0xD9, 0xA5, 0x21)   # highlight / warning
GOLD_L     = RGBColor(0xF8, 0xEF, 0xD2)
DANGER     = RGBColor(0xC0, 0x49, 0x3D)
SLATE      = RGBColor(0x33, 0x3A, 0x46)   # dark panel

# ----------------------------------------------------------------------------
# Fonts (macOS Japanese-safe)
# ----------------------------------------------------------------------------
FONT_JP    = "Hiragino Kaku Gothic ProN"
FONT_JP_B  = "Hiragino Sans"
FONT_LATIN = "Arial"
FONT_MONO  = "Menlo"


# ----------------------------------------------------------------------------
# Presentation factory
# ----------------------------------------------------------------------------
def new_presentation():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def add_slide(prs, bg=PAPER):
    """Add a blank slide with a solid background fill."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = bg
    return slide


# ----------------------------------------------------------------------------
# Low-level helpers
# ----------------------------------------------------------------------------
def _set_font(run, size=None, bold=None, color=None, font=FONT_JP, italic=None):
    f = run.font
    if size is not None:
        f.size = Pt(size)
    if bold is not None:
        f.bold = bold
    if italic is not None:
        f.italic = italic
    if color is not None:
        f.color.rgb = color
    f.name = font
    # ensure East-Asian font is applied for CJK glyphs
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = rPr.makeelement(qn(tag), {})
            rPr.append(el)
        el.set("typeface", font)


def _E(v):
    """Coerce a length (EMU int, Emu, or float from arithmetic) to int EMU.

    PowerPoint XML requires integer EMU coordinates; a float (e.g. from a
    `(w - x) / 2` centering calc) is written verbatim and then fails to reopen.
    Every geometry helper routes its x/y/w/h through this.
    """
    if v is None:
        return v
    return int(round(v))


def _no_autosize(tf):
    tf.word_wrap = True
    try:
        tf.auto_size = MSO_AUTO_SIZE.NONE
    except Exception:
        pass


def textbox(slide, x, y, w, h, lines, align=PP_ALIGN.LEFT,
            anchor=MSO_ANCHOR.TOP, line_spacing=1.0, space_after=2):
    """Add a textbox. `lines` is a list of dicts or a single dict.

    Each line dict: {text, size, bold, color, font, italic, align, bullet}
    A line dict may also carry `runs`: a list of run dicts to mix styles.
    """
    if isinstance(lines, dict):
        lines = [lines]
    x, y, w, h = _E(x), _E(y), _E(w), _E(h)
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    _no_autosize(tf)
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = ln.get("align", align)
        if line_spacing:
            p.line_spacing = ln.get("line_spacing", line_spacing)
        p.space_after = Pt(ln.get("space_after", space_after))
        p.space_before = Pt(ln.get("space_before", 0))
        runs = ln.get("runs")
        if runs:
            for rd in runs:
                r = p.add_run()
                r.text = rd.get("text", "")
                _set_font(r, rd.get("size", ln.get("size", 16)),
                          rd.get("bold", ln.get("bold", False)),
                          rd.get("color", ln.get("color", INK)),
                          rd.get("font", ln.get("font", FONT_JP)),
                          rd.get("italic", ln.get("italic")))
        else:
            r = p.add_run()
            r.text = ln.get("text", "")
            _set_font(r, ln.get("size", 16), ln.get("bold", False),
                      ln.get("color", INK), ln.get("font", FONT_JP),
                      ln.get("italic"))
    return box


def _apply_shadow(shape, on=False):
    # python-pptx leaves an inherited shadow; turn it off for flat design.
    if on:
        return
    sp = shape._element.spPr
    existing = sp.find(qn("a:effectLst"))
    if existing is None:
        sp.append(sp.makeelement(qn("a:effectLst"), {}))


def rect(slide, x, y, w, h, fill=CARD, line=None, line_w=1.0,
         radius=0.10, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=False):
    x, y, w, h = _E(x), _E(y), _E(w), _E(h)
    sh = slide.shapes.add_shape(shape, x, y, w, h)
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(line_w)
    sh.shadow.inherit = False
    _apply_shadow(sh, shadow)
    # adjust corner radius for rounded rectangles
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            sh.adjustments[0] = radius
        except Exception:
            pass
    return sh


def card(slide, x, y, w, h, fill=CARD, line=LINE, radius=0.06, line_w=1.0):
    return rect(slide, x, y, w, h, fill=fill, line=line, radius=radius,
                line_w=line_w)


def chip(slide, x, y, w, h, text, fill=ANTHROPIC, color=RGBColor(0xFF, 0xFF, 0xFF),
         size=11, bold=True, radius=0.5, line=None):
    sh = rect(slide, x, y, w, h, fill=fill, line=line,
              shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=radius)
    tf = sh.text_frame
    _no_autosize(tf)
    tf.margin_left = Pt(4); tf.margin_right = Pt(4)
    tf.margin_top = Pt(1); tf.margin_bottom = Pt(1)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = text
    _set_font(r, size, bold, color, FONT_JP_B)
    return sh


def arrow(slide, x1, y1, x2, y2, color=INK_SOFT, w=2.0, dash=None,
          begin=None, end="triangle"):
    x1, y1, x2, y2 = _E(x1), _E(y1), _E(x2), _E(y2)
    cn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    cn.line.color.rgb = color
    cn.line.width = Pt(w)
    ln = cn.line._get_or_add_ln()
    if dash:
        d = ln.makeelement(qn("a:prstDash"), {"val": dash})
        ln.append(d)
    if end:
        tail = ln.makeelement(qn("a:tailEnd"),
                              {"type": end, "w": "med", "len": "med"})
        ln.append(tail)
    if begin:
        head = ln.makeelement(qn("a:headEnd"),
                              {"type": begin, "w": "med", "len": "med"})
        ln.append(head)
    cn.shadow.inherit = False
    return cn


def icon(slide, x, y, size, shape=MSO_SHAPE.OVAL, fill=ANTHROPIC,
         glyph=None, glyph_color=RGBColor(0xFF, 0xFF, 0xFF), glyph_size=16,
         line=None):
    sh = rect(slide, x, y, size, size, fill=fill, line=line, shape=shape,
              radius=0.2)
    if glyph:
        tf = sh.text_frame
        _no_autosize(tf)
        tf.margin_left = 0; tf.margin_right = 0
        tf.margin_top = 0; tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = glyph
        _set_font(r, glyph_size, True, glyph_color, FONT_JP_B)
    return sh


# ----------------------------------------------------------------------------
# Page furniture
# ----------------------------------------------------------------------------
def header(slide, kicker, title, accent=ANTHROPIC, page=None, total=None):
    """Standard content-slide header: accent bar + kicker + title."""
    # accent bar
    rect(slide, Inches(0.6), Inches(0.55), Inches(0.14), Inches(0.72),
         fill=accent, line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    textbox(slide, Inches(0.92), Inches(0.5), Inches(11.0), Inches(0.32),
            {"text": kicker, "size": 13, "bold": True, "color": accent,
             "font": FONT_JP_B})
    textbox(slide, Inches(0.9), Inches(0.78), Inches(11.4), Inches(0.6),
            {"text": title, "size": 26, "bold": True, "color": INK,
             "font": FONT_JP_B})
    if page is not None:
        page_label(slide, page, total)
    # hairline under header
    rect(slide, Inches(0.6), Inches(1.5), Inches(12.13), Pt(1.4),
         fill=LINE, line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)


def page_label(slide, page, total=None):
    txt = f"{page:02d}" + (f" / {total:02d}" if total else "")
    textbox(slide, Inches(12.0), Inches(7.0), Inches(1.1), Inches(0.3),
            {"text": txt, "size": 10, "bold": True, "color": MUTED,
             "font": FONT_LATIN, "align": PP_ALIGN.RIGHT})


def footer(slide, text="AI Agent Tech News ・ 2026-06"):
    textbox(slide, Inches(0.6), Inches(7.0), Inches(8.0), Inches(0.3),
            {"text": text, "size": 9, "bold": False, "color": MUTED,
             "font": FONT_JP})


def _text_w_in(label, size_pt=11):
    """Rough rendered width (inches) of a label at the given point size.

    CJK glyphs are ~full-em wide; Latin/space ~0.55em. Used to advance inline
    items (legend chips) without overlap.
    """
    em = size_pt / 72.0
    w = 0.0
    for ch in label:
        if ord(ch) > 0x2E7F and ch not in "・／（）":  # CJK ideographs/kana
            w += em * 1.02
        elif ch in "・／（）":                          # full-width punctuation
            w += em * 1.0
        else:
            w += em * 0.56                              # latin/space/digits
    return w


def legend(slide, x, y, items, gap=0.34):
    """items: list of (label, color). Renders inline swatches with no overlap."""
    cx = x
    dot = Inches(0.18)
    for label, col in items:
        rect(slide, cx, y + Inches(0.02), dot, dot,
             fill=col, line=None, shape=MSO_SHAPE.OVAL, radius=0.5)
        lw = _text_w_in(label, 11)
        textbox(slide, cx + Inches(0.26), y, Inches(lw + 0.2), Inches(0.26),
                {"text": label, "size": 11, "bold": True, "color": INK_SOFT,
                 "font": FONT_JP_B}, anchor=MSO_ANCHOR.MIDDLE)
        cx += Inches(0.26) + Inches(lw) + Inches(gap)
    return cx
