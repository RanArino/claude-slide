"""s12 — Codex: プラグイン / MCP (90+ stat + example chips + executor figure)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CODEX — PLUGINS / MCP", "プラグイン / MCP",
                 accent=theme.OPENAI, page=12, total=17)

    # ==================================================================
    # LEFT: big "90+" stat callout + composition
    # ==================================================================
    L_x = Inches(0.6)
    L_w = Inches(5.55)
    L_top = Inches(1.78)
    L_h = Inches(3.05)
    theme.card(slide, L_x, L_top, L_w, L_h, fill=theme.OPENAI,
               line=theme.OPENAI, radius=0.05)
    theme.textbox(slide, L_x + Inches(0.34), L_top + Inches(0.26),
                  L_w - Inches(0.68), Inches(0.3),
                  {"text": "追加プラグイン", "size": 13, "bold": True,
                   "color": theme.OPENAI_L, "font": theme.FONT_JP_B})
    theme.textbox(slide, L_x + Inches(0.3), L_top + Inches(0.52),
                  L_w - Inches(0.6), Inches(1.3),
                  {"text": "90+", "size": 96, "bold": True,
                   "color": theme.CARD, "font": theme.FONT_JP_B},
                  anchor=MSO_ANCHOR.MIDDLE)
    theme.textbox(slide, L_x + Inches(0.34), L_top + Inches(1.86),
                  L_w - Inches(0.68), Inches(0.3),
                  {"text": "90以上の追加プラグインを提供", "size": 12.5,
                   "bold": True, "color": theme.CARD, "font": theme.FONT_JP_B})

    # composition chips: skills + アプリ連携 + MCPサーバー
    comp = ["skills", "アプリ連携", "MCPサーバー"]
    comp_w = [Inches(1.2), Inches(1.55), Inches(1.7)]
    ccx = L_x + Inches(0.34)
    ccy = L_top + Inches(2.3)
    for k, (txt, w) in enumerate(zip(comp, comp_w)):
        theme.chip(slide, ccx, ccy, w, Inches(0.42), txt,
                   fill=theme.OPENAI_L, color=theme.OPENAI_D, size=11,
                   radius=0.5)
        ccx += w
        if k < len(comp) - 1:
            theme.textbox(slide, ccx, ccy, Inches(0.22), Inches(0.42),
                          {"text": "+", "size": 16, "bold": True,
                           "color": theme.CARD, "font": theme.FONT_JP_B,
                           "align": PP_ALIGN.CENTER}, anchor=MSO_ANCHOR.MIDDLE)
            ccx += Inches(0.22)

    # ==================================================================
    # RIGHT: example plugin chips grid
    # ==================================================================
    R_x = Inches(6.4)
    R_w = Inches(6.33)
    R_top = Inches(1.78)
    R_h = Inches(3.05)
    theme.card(slide, R_x, R_top, R_w, R_h, fill=theme.CARD,
               line=theme.LINE, radius=0.05)
    theme.rect(slide, R_x, R_top, R_w, Inches(0.1), fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, R_x + Inches(0.3), R_top + Inches(0.24),
                  R_w - Inches(0.6), Inches(0.3),
                  {"text": "プラグイン例", "size": 13, "bold": True,
                   "color": theme.INK, "font": theme.FONT_JP_B})

    examples = ["Atlassian Rovo", "CircleCI", "CodeRabbit", "GitLab Issues"]
    ex_w = (R_w - Inches(0.6) - Inches(0.3)) // 2
    ex_h = Inches(0.86)
    ex_gx = Inches(0.3)
    ex_gy = Inches(0.28)
    ex_x0 = R_x + Inches(0.3)
    ex_y0 = R_top + Inches(0.72)
    for i, name in enumerate(examples):
        col = i % 2
        row = i // 2
        ex = ex_x0 + col * (ex_w + ex_gx)
        ey = ex_y0 + row * (ex_h + ex_gy)
        theme.card(slide, ex, ey, ex_w, ex_h, fill=theme.OPENAI_L,
                   line=theme.OPENAI, radius=0.1, line_w=1.2)
        theme.icon(slide, ex + Inches(0.2), ey + ex_h // 2 - Inches(0.22),
                   Inches(0.44), shape=MSO_SHAPE.ROUNDED_RECTANGLE,
                   fill=theme.OPENAI, glyph="◧", glyph_color=theme.CARD,
                   glyph_size=16)
        theme.textbox(slide, ex + Inches(0.78), ey,
                      ex_w - Inches(0.9), ex_h,
                      {"text": name, "size": 14, "bold": True,
                       "color": theme.INK, "font": theme.FONT_JP_B},
                      anchor=MSO_ANCHOR.MIDDLE)

    # ==================================================================
    # BOTTOM-LEFT: executor -> stdio MCP figure
    # ==================================================================
    e_x = Inches(0.6)
    e_w = Inches(6.7)
    e_top = Inches(5.06)
    e_h = Inches(1.56)
    theme.card(slide, e_x, e_top, e_w, e_h, fill=theme.CARD,
               line=theme.LINE, radius=0.05)
    theme.rect(slide, e_x, e_top, Inches(0.12), e_h, fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, e_x + Inches(0.34), e_top + Inches(0.16),
                  e_w - Inches(0.6), Inches(0.28),
                  {"text": "プラグイン固有のサーバー起動", "size": 12,
                   "bold": True, "color": theme.INK, "font": theme.FONT_JP_B})

    # box 1: executor プラグイン
    bx1 = e_x + Inches(0.4)
    bw1 = Inches(2.35)
    by = e_top + Inches(0.58)
    bh = Inches(0.74)
    theme.rect(slide, bx1, by, bw1, bh, fill=theme.OPENAI_L,
               line=theme.OPENAI, line_w=1.3,
               shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1)
    theme.textbox(slide, bx1 + Inches(0.1), by, bw1 - Inches(0.2), bh,
                  {"text": "executor プラグイン", "size": 12.5, "bold": True,
                   "color": theme.OPENAI_D, "font": theme.FONT_JP_B,
                   "align": PP_ALIGN.CENTER}, anchor=MSO_ANCHOR.MIDDLE)
    # arrow with stdio label
    aax1 = bx1 + bw1
    bx2 = e_x + Inches(3.95)
    theme.arrow(slide, aax1 + Inches(0.06), by + bh // 2,
                bx2 - Inches(0.06), by + bh // 2,
                color=theme.OPENAI, w=3.5, end="triangle")
    theme.textbox(slide, aax1, by - Inches(0.3),
                  bx2 - aax1, Inches(0.28),
                  {"text": "stdio", "size": 11, "bold": True,
                   "color": theme.OPENAI_D, "font": theme.FONT_MONO,
                   "align": PP_ALIGN.CENTER})
    # box 2: MCP サーバー起動
    bw2 = e_w - (bx2 - e_x) - Inches(0.4)
    theme.rect(slide, bx2, by, bw2, bh, fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    theme.textbox(slide, bx2 + Inches(0.1), by, bw2 - Inches(0.2), bh,
                  {"text": "MCP サーバー起動", "size": 12.5, "bold": True,
                   "color": theme.CARD, "font": theme.FONT_JP_B,
                   "align": PP_ALIGN.CENTER}, anchor=MSO_ANCHOR.MIDDLE)

    # ==================================================================
    # BOTTOM-RIGHT: organization note
    # ==================================================================
    o_x = Inches(7.5)
    o_w = Inches(5.23)
    o_top = Inches(5.06)
    o_h = Inches(1.56)
    theme.card(slide, o_x, o_top, o_w, o_h, fill=theme.OPENAI_L,
               line=theme.OPENAI, radius=0.05, line_w=1.3)
    theme.textbox(slide, o_x + Inches(0.3), o_top + Inches(0.16),
                  o_w - Inches(0.6), Inches(0.28),
                  {"text": "整理 / マーケットプレイス改善", "size": 12,
                   "bold": True, "color": theme.OPENAI_D,
                   "font": theme.FONT_JP_B})
    theme.textbox(slide, o_x + Inches(0.3), o_top + Inches(0.5),
                  o_w - Inches(0.6), Inches(1.0),
                  [{"runs": [
                      {"text": "リモートプラグインを ", "size": 11,
                       "color": theme.INK_SOFT, "font": theme.FONT_JP},
                      {"text": "OpenAI Curated / Workspace", "size": 11,
                       "bold": True, "color": theme.INK,
                       "font": theme.FONT_JP_B},
                      {"text": " セクションに整理", "size": 11,
                       "color": theme.INK_SOFT, "font": theme.FONT_JP}],
                    "space_after": 4},
                   {"text": "マーケットプレイスのフィルタを改善", "size": 11,
                    "color": theme.INK_SOFT, "font": theme.FONT_JP}],
                  line_spacing=1.1)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s12_codex_plugins.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
