"""s17 — SOURCES: 参考リンク / クロージング (three grouped source columns)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


# (group title, accent, [(page title, url), ...])
GROUPS = [
    ("Claude Code / Anthropic", theme.ANTHROPIC, [
        ("What's new — Claude Code Docs",
         "https://code.claude.com/docs/en/whats-new"),
        ("Releasebot — Anthropic",
         "https://releasebot.io/updates/anthropic/claude-code"),
        ("Create custom subagents",
         "https://code.claude.com/docs/en/sub-agents"),
    ]),
    ("OpenAI Codex", theme.OPENAI, [
        ("Changelog — Codex",
         "https://developers.openai.com/codex/changelog"),
        ("Introducing GPT-5.3-Codex",
         "https://openai.com/index/introducing-gpt-5-3-codex/"),
        ("Codex for (almost) everything",
         "https://openai.com/index/codex-for-almost-everything/"),
    ]),
    ("ベンチマーク / 業界", theme.ACCENT, [
        ("Best AI Coding Agents June 2026 — Morph",
         "https://www.morphllm.com/best-ai-coding-agents-2026"),
        ("Top AI Coding Agents 2026 — MarkTechPost",
         "https://www.marktechpost.com/2026/06/10/"
         "ai-coding-agents-development-platforms-2026/"),
    ]),
]


def _link_run(p, text, url, size, color, font, bold=False):
    """Add a run carrying a real hyperlink to paragraph p."""
    r = p.add_run()
    r.text = text
    theme._set_font(r, size, bold, color, font)
    try:
        r.hyperlink.address = url
    except Exception:
        pass
    return r


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "SOURCES", "参考リンク", accent=theme.SLATE,
                 page=17, total=17)

    # ---- three grouped source columns ---------------------------------
    left = Inches(0.6)
    top = Inches(1.85)
    col_w = Inches(3.9)
    gap_x = Inches(0.22)
    col_h = Inches(4.15)

    for gi, (gtitle, accent, links) in enumerate(GROUPS):
        x = left + gi * (col_w + gap_x)
        theme.card(slide, x, top, col_w, col_h, fill=theme.CARD,
                   line=theme.LINE, radius=0.05)
        # top accent bar
        theme.rect(slide, x, top, col_w, Inches(0.1), fill=accent, line=None,
                   shape=MSO_SHAPE.RECTANGLE, radius=0)

        # group header chip + title
        theme.icon(slide, x + Inches(0.3), top + Inches(0.34), Inches(0.34),
                   shape=MSO_SHAPE.OVAL, fill=accent, glyph=None)
        theme.textbox(slide, x + Inches(0.8), top + Inches(0.3),
                      col_w - Inches(1.0), Inches(0.5),
                      {"text": gtitle, "size": 14, "bold": True,
                       "color": theme.INK, "font": theme.FONT_JP_B},
                      anchor=MSO_ANCHOR.MIDDLE)
        # divider under header
        theme.rect(slide, x + Inches(0.3), top + Inches(0.92),
                   col_w - Inches(0.6), Pt(1.2), fill=theme.LINE, line=None,
                   shape=MSO_SHAPE.RECTANGLE, radius=0)

        # link entries
        ly = top + Inches(1.12)
        entry_h = Inches(1.0)
        ix = x + Inches(0.3)
        iw = col_w - Inches(0.6)
        for ltitle, url in links:
            # number/bullet marker
            theme.rect(slide, ix, ly + Inches(0.07), Inches(0.1),
                       Inches(0.1), fill=accent, line=None,
                       shape=MSO_SHAPE.OVAL, radius=0.5)
            # page title (INK, bold) — clickable
            tb = theme.textbox(slide, ix + Inches(0.24), ly,
                               iw - Inches(0.24), Inches(0.6),
                               {"text": "", "size": 13},
                               line_spacing=1.08)
            tf = tb.text_frame
            p = tf.paragraphs[0]
            _link_run(p, ltitle, url, 13, theme.INK, theme.FONT_JP_B,
                      bold=True)
            # url (MUTED, mono, small)
            theme.textbox(slide, ix + Inches(0.24), ly + Inches(0.46),
                          iw - Inches(0.24), Inches(0.5),
                          {"text": url, "size": 8.5, "bold": False,
                           "color": theme.MUTED, "font": theme.FONT_MONO},
                          line_spacing=1.0)
            ly += entry_h

    # ---- bottom note --------------------------------------------------
    note_y = Inches(6.18)
    theme.rect(slide, Inches(0.6), note_y, Inches(12.13), Inches(0.6),
               fill=theme.GOLD_L, line=None,
               shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    theme.icon(slide, Inches(0.82), note_y + Inches(0.14), Inches(0.32),
               shape=MSO_SHAPE.OVAL, fill=theme.GOLD, glyph="!",
               glyph_color=theme.PAPER, glyph_size=15)
    theme.textbox(slide, Inches(1.3), note_y, Inches(11.2), Inches(0.6),
                  {"text": "一部の数値・日付は二次情報を含む。"
                           "社内共有・確定資料化の際は一次ソースで要確認。",
                   "size": 11.5, "bold": True, "color": theme.INK_SOFT,
                   "font": theme.FONT_JP_B},
                  anchor=MSO_ANCHOR.MIDDLE)

    # ---- closing line -------------------------------------------------
    theme.textbox(slide, Inches(0.6), Inches(6.9), Inches(8.0), Inches(0.28),
                  {"text": "ありがとうございました", "size": 12, "bold": True,
                   "color": theme.SLATE, "font": theme.FONT_JP_B})


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s17_sources.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
