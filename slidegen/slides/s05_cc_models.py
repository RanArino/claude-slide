"""s05 — Claude Code: モデルの最新動向 (timeline + export warning)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CLAUDE CODE — MODELS", "モデルの最新動向",
                 accent=theme.ANTHROPIC, page=5, total=17)

    # ------------------------------------------------------------------
    # Horizontal timeline figure
    # ------------------------------------------------------------------
    tl_left = Inches(0.85)
    tl_right = Inches(12.73)
    tl_y = Inches(3.45)            # spine vertical center (clears header)
    spine_h = Pt(3.0)

    # spine
    theme.rect(slide, tl_left, tl_y, tl_right - tl_left, spine_h,
               fill=theme.ANTHROPIC_L, line=None,
               shape=MSO_SHAPE.RECTANGLE, radius=0)

    # 4 evenly distributed nodes
    events = [
        ("2026-04", "4/13週", "Opus 4.7",
         [{"text": "Max/Team Premium 新デフォルト", "font": theme.FONT_JP},
          {"text": "xhigh", "font": theme.FONT_MONO},
          {"text": " effort と ", "font": theme.FONT_JP},
          {"text": "/effort", "font": theme.FONT_MONO},
          {"text": " スライダー追加", "font": theme.FONT_JP}],
         theme.ANTHROPIC),
        ("2026-05", "5/25週", "Opus 4.8",
         [{"text": "新デフォルト・high effort 既定、", "font": theme.FONT_JP},
          {"text": "/effort xhigh", "font": theme.FONT_MONO},
          {"text": "／Fast mode（$10/$50 per MTok）", "font": theme.FONT_JP}],
         theme.ANTHROPIC_D),
        ("2026-06", "6/08週", "fallbackModel",
         [{"text": "最大3つのフォールバックを", "font": theme.FONT_JP},
          {"text": "順に試行", "font": theme.FONT_JP}],
         theme.SLATE),
        ("2026-06", "06-09", "Fable 5",
         [{"text": "コード評価・ビジョンで", "font": theme.FONT_JP},
          {"text": "SOTA級", "font": theme.FONT_JP}],
         theme.GOLD),
    ]

    n = len(events)
    span = tl_right - tl_left
    node_d = Inches(0.30)
    cy = tl_y + spine_h // 2  # spine center y

    # card geometry: alternate above / below the spine
    card_w = Inches(2.78)
    card_h = Inches(1.18)
    chip_w = Inches(1.05)
    chip_h = Inches(0.34)

    for i, (date, wk, name, note_runs, accent) in enumerate(events):
        # node center x (inset so end cards stay on-canvas)
        frac = (i + 0.5) / n
        ncx = tl_left + int(span * frac)

        # node dot on the spine
        theme.icon(slide, ncx - node_d // 2, cy - node_d // 2, node_d,
                   shape=MSO_SHAPE.OVAL, fill=accent,
                   line=theme.PAPER)

        above = (i % 2 == 0)
        cx = ncx - card_w // 2
        # clamp card inside canvas
        if cx < Inches(0.6):
            cx = Inches(0.6)
        if cx + card_w > Inches(12.73):
            cx = Inches(12.73) - card_w

        if above:
            chip_y = cy - Inches(0.55)
            card_y = cy - Inches(0.55) - card_h - Inches(0.04)
            # connector from spine up to chip
            theme.arrow(slide, ncx, cy, ncx, chip_y + chip_h,
                        color=accent, w=1.4, end=None)
        else:
            chip_y = cy + Inches(0.21)
            card_y = chip_y + chip_h + Inches(0.04)
            theme.arrow(slide, ncx, cy, ncx, chip_y,
                        color=accent, w=1.4, end=None)

        # date chip centered on node
        theme.chip(slide, ncx - chip_w // 2, chip_y, chip_w, chip_h,
                   f"{date} {wk}", fill=accent,
                   color=theme.CARD, size=10.5, radius=0.5)

        # info card
        theme.card(slide, cx, card_y, card_w, card_h, fill=theme.CARD,
                   line=theme.LINE, radius=0.07)
        theme.rect(slide, cx, card_y, Inches(0.09), card_h, fill=accent,
                   line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
        theme.textbox(slide, cx + Inches(0.22), card_y + Inches(0.12),
                      card_w - Inches(0.34), Inches(0.34),
                      {"text": name, "size": 15, "bold": True,
                       "color": theme.INK, "font": theme.FONT_JP_B})
        theme.textbox(slide, cx + Inches(0.22), card_y + Inches(0.46),
                      card_w - Inches(0.34), card_h - Inches(0.54),
                      {"runs": [dict(r, size=10.5, color=theme.INK_SOFT)
                                for r in note_runs]},
                      line_spacing=1.08)

    # ------------------------------------------------------------------
    # Export-control warning callout
    # ------------------------------------------------------------------
    wy = Inches(5.55)
    wh = Inches(1.32)
    theme.card(slide, Inches(0.6), wy, Inches(12.13), wh,
               fill=theme.GOLD_L, line=theme.GOLD, radius=0.05, line_w=1.4)
    theme.rect(slide, Inches(0.6), wy, Inches(0.12), wh, fill=theme.DANGER,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    # warning icon
    theme.icon(slide, Inches(0.92), wy + Inches(0.32), Inches(0.66),
               shape=MSO_SHAPE.OVAL, fill=theme.DANGER, glyph="⚠",
               glyph_color=theme.CARD, glyph_size=24)
    theme.textbox(slide, Inches(1.78), wy + Inches(0.18),
                  Inches(10.7), Inches(0.4),
                  {"runs": [
                      {"text": "輸出規制アラート ", "size": 14, "bold": True,
                       "color": theme.DANGER, "font": theme.FONT_JP_B},
                      {"text": "2026-06-12 米国輸出管理指令", "size": 14,
                       "bold": True, "color": theme.INK, "font": theme.FONT_JP_B},
                  ]})
    theme.textbox(slide, Inches(1.78), wy + Inches(0.62),
                  Inches(10.7), Inches(0.6),
                  {"runs": [
                      {"text": "Fable 5 / Mythos 5 が export-suspended",
                       "size": 12, "bold": True, "color": theme.DANGER,
                       "font": theme.FONT_JP_B},
                      {"text": "：国籍ゲーティング不可のため、一時的に全ユーザーへオフライン化。",
                       "size": 12, "bold": False, "color": theme.INK_SOFT,
                       "font": theme.FONT_JP},
                  ]}, line_spacing=1.1)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s05_cc_models.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
