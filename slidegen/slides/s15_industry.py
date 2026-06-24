"""s15 — INDUSTRY: 業界の大きな動き (timeline of major industry moves)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "INDUSTRY", "業界の大きな動き",
                 accent=theme.GOLD, page=15, total=17)

    # ---- Timeline rail (left) -----------------------------------------
    rail_x = Inches(1.15)
    rail_top = Inches(2.05)
    rail_bot = Inches(6.95)
    theme.rect(slide, rail_x, rail_top, Pt(2.4), rail_bot - rail_top,
               fill=theme.LINE, line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)

    # ---- Event cards ---------------------------------------------------
    card_x = Inches(1.7)
    card_w = Inches(11.03)
    card_h = Inches(1.42)
    card_gap = Inches(0.22)
    cy = Inches(2.0)

    events = [
        {
            "date": "2026-06-01",
            "accent": theme.SLATE,
            "tint": theme.PAPER,
            "title": "GitHub Copilot：AI Credits ベース課金へ移行",
            "detail": "エージェントアクション / プレミアムモデル / "
                      "バックグラウンドタスクがクレジットプールを消費する方式に。",
        },
        {
            "date": "2026-04-02",
            "accent": theme.ACCENT,
            "tint": theme.PAPER,
            "title": 'Cursor "Glass" — 大規模リデザイン',
            "detail": "Agents Window / 並列エージェント / Design Mode / マルチリポ対応。"
                      "5/13 にはクラウドエージェント環境を追加。",
        },
        {
            "date": "その他",
            "accent": theme.GOLD,
            "tint": theme.GOLD_L,
            "title": "プラットフォーム間競争が激化",
            "detail": "Devin / Windsurf / Warp / Atoms など、"
                      "各社がエージェント機能で覇権を争う展開に。",
        },
    ]

    for ev in events:
        # Timeline dot on the rail, vertically centered to the card
        dot = Inches(0.26)
        dot_cx = rail_x + Pt(1.2)
        dot_cy = cy + card_h / 2
        # outer ring
        theme.rect(slide, dot_cx - dot / 2 - Inches(0.04),
                   dot_cy - dot / 2 - Inches(0.04),
                   dot + Inches(0.08), dot + Inches(0.08),
                   fill=theme.PAPER, line=ev["accent"], line_w=2.2,
                   shape=MSO_SHAPE.OVAL, radius=0.5)
        theme.rect(slide, dot_cx - dot / 2, dot_cy - dot / 2, dot, dot,
                   fill=ev["accent"], line=None, shape=MSO_SHAPE.OVAL,
                   radius=0.5)
        # connector from rail to card
        theme.rect(slide, dot_cx + dot / 2 + Inches(0.04), dot_cy - Pt(0.8),
                   card_x - (dot_cx + dot / 2) - Inches(0.04), Pt(1.6),
                   fill=ev["accent"], line=None, shape=MSO_SHAPE.RECTANGLE,
                   radius=0)

        # Card
        theme.card(slide, card_x, cy, card_w, card_h, fill=ev["tint"],
                   line=theme.LINE, radius=0.05, line_w=1.0)
        # Left accent edge
        theme.rect(slide, card_x, cy, Inches(0.13), card_h, fill=ev["accent"],
                   line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)

        # Date chip
        chip_w = Inches(1.65)
        chip_h = Inches(0.46)
        theme.chip(slide, card_x + Inches(0.35), cy + Inches(0.27),
                   chip_w, chip_h, ev["date"], fill=ev["accent"],
                   color=theme.PAPER, size=14, radius=0.28)

        # Title + detail
        tx = card_x + Inches(0.35) + chip_w + Inches(0.4)
        tw = card_w - (chip_w + Inches(1.35))
        theme.textbox(slide, tx, cy + Inches(0.2), tw, card_h - Inches(0.4),
                      [{"text": ev["title"], "size": 17, "bold": True,
                        "color": theme.INK, "font": theme.FONT_JP_B,
                        "space_after": 4},
                       {"text": ev["detail"], "size": 12.5, "bold": True,
                        "color": theme.INK_SOFT, "font": theme.FONT_JP_B}],
                      anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.08)

        cy += card_h + card_gap

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s15_industry.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
