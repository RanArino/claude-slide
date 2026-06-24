"""s10 — Codex: 方向性 / モデル (evolution arrow + growth stat + positioning)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CODEX — DIRECTION", "Codex の方向性 / モデル",
                 accent=theme.OPENAI, page=10, total=17)

    # ------------------------------------------------------------------
    # Evolution arrow diagram: three stages connected by arrows
    # ------------------------------------------------------------------
    stage_y = Inches(1.92)
    stage_h = Inches(1.62)
    left = Inches(0.6)
    right = Inches(12.73)
    gap = Inches(0.42)
    card_w = Inches(3.62)            # (12.13 - 2*gap) / 3 -> 3.62

    stages = [
        ("01", "コードを書く", "Write code",
         "補完・スニペット中心", theme.MUTED, theme.CARD, theme.INK_SOFT),
        ("02", "コンピュータを操作", "Use code as a tool",
         "コードをツールとして使い操作", theme.OPENAI, theme.OPENAI_L, theme.INK),
        ("03", "端から端まで完遂", "End-to-end", "作業を端から端まで完遂",
         theme.OPENAI_D, theme.OPENAI, theme.CARD),
    ]

    for i, (idx, title, en, sub, accent, fill, txt_col) in enumerate(stages):
        x = left + i * (card_w + gap)
        line_col = accent if fill == theme.CARD else None
        theme.card(slide, x, stage_y, card_w, stage_h, fill=fill,
                   line=line_col if line_col else fill, radius=0.06,
                   line_w=1.6)
        # stage index chip
        theme.chip(slide, x + Inches(0.24), stage_y + Inches(0.22),
                   Inches(0.5), Inches(0.34), idx, fill=accent,
                   color=theme.CARD, size=12, radius=0.4)
        sub_col = (theme.OPENAI_L if txt_col == theme.CARD else theme.MUTED)
        theme.textbox(slide, x + Inches(0.24), stage_y + Inches(0.66),
                      card_w - Inches(0.48), Inches(0.95),
                      [{"text": title, "size": 17, "bold": True,
                        "color": txt_col, "font": theme.FONT_JP_B,
                        "space_after": 2},
                       {"text": en, "size": 10.5, "bold": True,
                        "color": sub_col, "font": theme.FONT_LATIN,
                        "space_after": 5},
                       {"text": sub, "size": 10.5, "bold": False,
                        "color": (theme.OPENAI_L if txt_col == theme.CARD
                                  else theme.INK_SOFT),
                        "font": theme.FONT_JP}],
                      line_spacing=1.04)
        # connecting arrow to next stage
        if i < len(stages) - 1:
            ax = x + card_w
            ay = stage_y + stage_h // 2
            theme.arrow(slide, ax + Inches(0.04), ay,
                        ax + gap - Inches(0.04), ay,
                        color=theme.OPENAI, w=4.0, end="triangle")

    # GPT-5.3-Codex tag under final stage
    fx = left + 2 * (card_w + gap)
    theme.textbox(slide, fx, stage_y + stage_h + Inches(0.06),
                  card_w, Inches(0.3),
                  {"text": "GPT-5.3-Codex", "size": 11, "bold": True,
                   "color": theme.OPENAI_D, "font": theme.FONT_MONO,
                   "align": PP_ALIGN.CENTER})

    # ------------------------------------------------------------------
    # Growth stat figure (left) — two bars + up arrow
    # ------------------------------------------------------------------
    g_top = Inches(4.18)
    g_h = Inches(2.42)
    g_x = Inches(0.6)
    g_w = Inches(6.05)
    theme.card(slide, g_x, g_top, g_w, g_h, fill=theme.CARD,
               line=theme.LINE, radius=0.05)
    theme.rect(slide, g_x, g_top, g_w, Inches(0.1), fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, g_x + Inches(0.3), g_top + Inches(0.24),
                  g_w - Inches(0.6), Inches(0.34),
                  {"text": "週あたり開発者数", "size": 13, "bold": True,
                   "color": theme.INK, "font": theme.FONT_JP_B})

    # two vertical bars: 200万 (mar) and 400万 (apr)
    base_y = g_top + Inches(2.04)        # bar baseline
    bar_w = Inches(1.05)
    b1_h = Inches(0.78)
    b2_h = Inches(1.46)
    b1_x = g_x + Inches(0.65)
    b2_x = g_x + Inches(2.35)

    theme.rect(slide, b1_x, base_y - b1_h, bar_w, b1_h, fill=theme.OPENAI_L,
               line=theme.OPENAI, line_w=1.2,
               shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    theme.rect(slide, b2_x, base_y - b2_h, bar_w, b2_h, fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    # value labels above bars
    theme.textbox(slide, b1_x - Inches(0.25), base_y - b1_h - Inches(0.34),
                  bar_w + Inches(0.5), Inches(0.3),
                  {"text": "約200万", "size": 13, "bold": True,
                   "color": theme.OPENAI_D, "font": theme.FONT_JP_B,
                   "align": PP_ALIGN.CENTER})
    theme.textbox(slide, b2_x - Inches(0.25), base_y - b2_h - Inches(0.34),
                  bar_w + Inches(0.5), Inches(0.3),
                  {"text": "約400万", "size": 15, "bold": True,
                   "color": theme.OPENAI_D, "font": theme.FONT_JP_B,
                   "align": PP_ALIGN.CENTER})
    # x labels under bars
    theme.textbox(slide, b1_x - Inches(0.25), base_y + Inches(0.06),
                  bar_w + Inches(0.5), Inches(0.4),
                  [{"text": "2026-03", "size": 10, "bold": True,
                    "color": theme.MUTED, "font": theme.FONT_LATIN,
                    "align": PP_ALIGN.CENTER}],
                  line_spacing=1.0)
    theme.textbox(slide, b2_x - Inches(0.25), base_y + Inches(0.06),
                  bar_w + Inches(0.5), Inches(0.4),
                  [{"text": "2026-04", "size": 10, "bold": True,
                    "color": theme.MUTED, "font": theme.FONT_LATIN,
                    "align": PP_ALIGN.CENTER, "space_after": 0},
                   {"text": "GPT-5.5", "size": 9.5, "bold": True,
                    "color": theme.OPENAI, "font": theme.FONT_MONO,
                    "align": PP_ALIGN.CENTER}],
                  line_spacing=1.0)
    # baseline rule
    theme.rect(slide, b1_x - Inches(0.2), base_y, Inches(3.55), Pt(1.4),
               fill=theme.LINE, line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)

    # up-arrow + x2 growth callout on the right of bars
    ux = g_x + Inches(4.1)
    theme.icon(slide, ux + Inches(0.35), g_top + Inches(0.7), Inches(0.62),
               shape=MSO_SHAPE.UP_ARROW, fill=theme.OPENAI, glyph="",
               glyph_color=theme.CARD)
    theme.textbox(slide, ux - Inches(0.15), g_top + Inches(1.42),
                  Inches(1.8), Inches(0.8),
                  [{"text": "×2", "size": 30, "bold": True,
                    "color": theme.OPENAI, "font": theme.FONT_JP_B,
                    "align": PP_ALIGN.CENTER, "space_after": 0},
                   {"text": "約1か月で倍増", "size": 11, "bold": True,
                    "color": theme.INK_SOFT, "font": theme.FONT_JP,
                    "align": PP_ALIGN.CENTER}],
                  line_spacing=1.0)

    # ------------------------------------------------------------------
    # Positioning callout (right)
    # ------------------------------------------------------------------
    p_x = Inches(6.88)
    p_w = Inches(5.85)
    p_top = Inches(4.18)
    p_h = Inches(2.42)
    theme.card(slide, p_x, p_top, p_w, p_h, fill=theme.OPENAI_L,
               line=theme.OPENAI, radius=0.05, line_w=1.4)
    theme.rect(slide, p_x, p_top, Inches(0.12), p_h, fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, p_x + Inches(0.34), p_top + Inches(0.22),
                  p_w - Inches(0.6), Inches(0.32),
                  {"text": "ポジショニングの転換", "size": 13, "bold": True,
                   "color": theme.OPENAI_D, "font": theme.FONT_JP_B})

    # FROM box
    fb_y = p_top + Inches(0.66)
    theme.card(slide, p_x + Inches(0.34), fb_y, p_w - Inches(0.68),
               Inches(0.6), fill=theme.CARD, line=theme.LINE, radius=0.08)
    theme.textbox(slide, p_x + Inches(0.52), fb_y, p_w - Inches(1.0),
                  Inches(0.6),
                  {"text": "リポジトリを編集するコーディングエージェント",
                   "size": 12, "bold": True, "color": theme.INK_SOFT,
                   "font": theme.FONT_JP_B},
                  anchor=MSO_ANCHOR.MIDDLE)
    # down arrow
    acx = p_x + p_w // 2
    theme.arrow(slide, acx, fb_y + Inches(0.62), acx, fb_y + Inches(0.86),
                color=theme.OPENAI, w=4.0, end="triangle")
    # TO box
    tb_y = fb_y + Inches(0.94)
    theme.card(slide, p_x + Inches(0.34), tb_y, p_w - Inches(0.68),
               Inches(0.7), fill=theme.OPENAI, line=theme.OPENAI, radius=0.08)
    theme.textbox(slide, p_x + Inches(0.52), tb_y, p_w - Inches(1.0),
                  Inches(0.7),
                  {"text": "長時間エンジニアリング作業のための\n"
                           "エージェント・ワークスペース",
                   "size": 12.5, "bold": True, "color": theme.CARD,
                   "font": theme.FONT_JP_B},
                  anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.06)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s10_codex_dir.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
