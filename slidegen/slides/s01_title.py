"""s01 — Cover / title slide for the AI Agent Tech News 2026-06 deck."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)

    # --- Geometry / design elements ------------------------------------
    # Large dark SLATE band running down the left edge as the anchor shape.
    band_w = Inches(4.55)
    theme.rect(slide, Inches(0), Inches(0), band_w, theme.SLIDE_H,
               fill=theme.SLATE, line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)

    # Oversized translucent-feel circles for editorial flourish (on band).
    theme.rect(slide, Inches(-1.3), Inches(-1.3), Inches(3.4), Inches(3.4),
               fill=theme.ANTHROPIC, line=None, shape=MSO_SHAPE.OVAL, radius=0.5)
    theme.rect(slide, Inches(1.7), Inches(5.15), Inches(2.85), Inches(2.85),
               fill=theme.OPENAI, line=None, shape=MSO_SHAPE.OVAL, radius=0.5)
    # Small accent ring near top-right of band.
    theme.rect(slide, Inches(3.35), Inches(0.95), Inches(0.7), Inches(0.7),
               fill=theme.GOLD, line=None, shape=MSO_SHAPE.OVAL, radius=0.5)

    # Vertical kicker on the dark band.
    theme.textbox(slide, Inches(0.55), Inches(0.55), Inches(3.6), Inches(0.4),
                  {"text": "AI AGENT TECH NEWS",
                   "size": 14, "bold": True, "color": theme.PAPER,
                   "font": theme.FONT_LATIN})
    theme.rect(slide, Inches(0.6), Inches(0.98), Inches(1.5), Pt(2.2),
               fill=theme.GOLD, line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)

    # Big year/issue marker low on the band.
    theme.textbox(slide, Inches(0.55), Inches(5.55), Inches(3.7), Inches(1.4),
                  [{"text": "2026", "size": 60, "bold": True,
                    "color": theme.PAPER, "font": theme.FONT_LATIN},
                   {"text": "06 ・ JUNE ISSUE", "size": 13, "bold": True,
                    "color": theme.GOLD_L, "font": theme.FONT_LATIN,
                    "space_before": 2}],
                  line_spacing=1.0)

    # --- Main title block (right, on PAPER) ----------------------------
    tx = Inches(5.05)
    tw = Inches(7.7)

    # Thin rule above title.
    theme.rect(slide, tx, Inches(1.55), Inches(0.9), Pt(3),
               fill=theme.ANTHROPIC, line=None, shape=MSO_SHAPE.RECTANGLE,
               radius=0)

    theme.textbox(slide, tx, Inches(1.8), tw, Inches(2.4),
                  [{"text": "最新 AI Agent Tech", "size": 44, "bold": True,
                    "color": theme.INK, "font": theme.FONT_JP_B,
                    "space_after": 2},
                   {"text": "ニュースまとめ", "size": 44, "bold": True,
                    "color": theme.INK, "font": theme.FONT_JP_B}],
                  line_spacing=1.04)

    # Subtitle.
    theme.textbox(slide, tx, Inches(3.95), tw, Inches(0.6),
                  {"text": "Claude Code / OpenAI Codex の技術トピック",
                   "size": 22, "bold": True, "color": theme.INK_SOFT,
                   "font": theme.FONT_JP_B})

    # Vendor chips.
    cy = Inches(4.75)
    theme.chip(slide, tx, cy, Inches(1.9), Inches(0.46), "Claude Code",
               fill=theme.ANTHROPIC, size=13, radius=0.5)
    theme.chip(slide, tx + Inches(2.1), cy, Inches(1.9), Inches(0.46),
               "OpenAI Codex", fill=theme.OPENAI, size=13, radius=0.5)

    # Thin hairline rule + meta line near bottom of paper area.
    theme.rect(slide, tx, Inches(5.85), tw, Pt(1.2),
               fill=theme.LINE, line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, tx, Inches(6.05), tw, Inches(0.4),
                  {"text": "2026年6月時点 ・ 作成日 2026-06-24",
                   "size": 14, "bold": True, "color": theme.MUTED,
                   "font": theme.FONT_JP_B}, anchor=MSO_ANCHOR.MIDDLE)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s01_title.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
