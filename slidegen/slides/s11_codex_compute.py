"""s11 — Codex: Computer Use (sees/clicks/types loop + parallel agents + region)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CODEX — COMPUTER USE", "Computer Use（コンピュータ操作）",
                 accent=theme.OPENAI, page=11, total=17)

    # ==================================================================
    # LEFT: "sees -> clicks -> types" loop around a stylized desktop
    # ==================================================================
    L_x = Inches(0.6)
    L_w = Inches(6.05)
    L_top = Inches(1.78)
    L_h = Inches(3.55)
    theme.card(slide, L_x, L_top, L_w, L_h, fill=theme.CARD,
               line=theme.LINE, radius=0.05)
    theme.rect(slide, L_x, L_top, L_w, Inches(0.1), fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, L_x + Inches(0.3), L_top + Inches(0.24),
                  L_w - Inches(0.6), Inches(0.3),
                  {"text": "操作ループ", "size": 13, "bold": True,
                   "color": theme.INK, "font": theme.FONT_JP_B})

    # stylized desktop / app window (center)
    win_x = L_x + Inches(1.78)
    win_w = Inches(2.5)
    win_y = L_top + Inches(1.5)
    win_h = Inches(1.55)
    theme.rect(slide, win_x, win_y, win_w, win_h, fill=theme.PAPER,
               line=theme.OPENAI, line_w=1.6,
               shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    # window title bar
    theme.rect(slide, win_x, win_y, win_w, Inches(0.3), fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    for d in range(3):
        theme.icon(slide, win_x + Inches(0.12) + d * Inches(0.16),
                   win_y + Inches(0.1), Inches(0.1),
                   shape=MSO_SHAPE.OVAL, fill=theme.OPENAI_L, glyph="")
    theme.textbox(slide, win_x, win_y + Inches(0.42), win_w, Inches(0.7),
                  {"text": "アプリ / デスクトップ", "size": 11, "bold": True,
                   "color": theme.INK_SOFT, "font": theme.FONT_JP_B,
                   "align": PP_ALIGN.CENTER}, anchor=MSO_ANCHOR.MIDDLE)
    # Codex cursor on the app window
    theme.icon(slide, win_x + win_w - Inches(0.5),
               win_y + win_h - Inches(0.52), Inches(0.34),
               shape=MSO_SHAPE.OVAL, fill=theme.OPENAI_D, glyph="↖",
               glyph_color=theme.CARD, glyph_size=14)

    # Codex agent node (left of window)
    ag_x = L_x + Inches(0.3)
    ag_y = win_y + Inches(0.25)
    ag_d = Inches(1.05)
    theme.icon(slide, ag_x, ag_y, ag_d, shape=MSO_SHAPE.OVAL,
               fill=theme.OPENAI, glyph="◎", glyph_color=theme.CARD,
               glyph_size=26)
    theme.textbox(slide, ag_x - Inches(0.15), ag_y + ag_d + Inches(0.04),
                  ag_d + Inches(0.3), Inches(0.26),
                  {"text": "Codex", "size": 11, "bold": True,
                   "color": theme.OPENAI_D, "font": theme.FONT_JP_B,
                   "align": PP_ALIGN.CENTER})

    # three verb chips going around (sees / clicks / types)
    verbs = [
        ("見る", "sees", L_top + Inches(0.7)),
        ("クリック", "clicks", L_top + Inches(1.42)),
        ("入力", "types", L_top + Inches(2.14)),
    ]
    vc_x = L_x + Inches(4.5)
    for jp, en, vy in verbs:
        theme.chip(slide, vc_x, vy, Inches(1.32), Inches(0.42),
                   f"{jp} / {en}", fill=theme.OPENAI_L, color=theme.OPENAI_D,
                   size=11, radius=0.5)
    # loop arrows: agent -> window -> verbs -> back (curved feel via straights)
    midy = win_y + win_h // 2
    theme.arrow(slide, ag_x + ag_d, midy, win_x - Inches(0.04), midy,
                color=theme.OPENAI, w=3.0, end="triangle")
    theme.arrow(slide, win_x + win_w + Inches(0.04), midy,
                vc_x - Inches(0.04), midy,
                color=theme.OPENAI, w=3.0, end="triangle")
    # return loop arrow under window back to agent
    rly = win_y + win_h + Inches(0.22)
    theme.arrow(slide, vc_x + Inches(0.66), L_top + Inches(2.56),
                vc_x + Inches(0.66), rly, color=theme.OPENAI_D, w=2.0,
                end=None)
    theme.arrow(slide, vc_x + Inches(0.66), rly, ag_x + ag_d // 2, rly,
                color=theme.OPENAI_D, w=2.0, end=None)
    theme.arrow(slide, ag_x + ag_d // 2, rly, ag_x + ag_d // 2,
                ag_y + ag_d + Inches(0.02),
                color=theme.OPENAI_D, w=2.0, end="triangle")
    theme.textbox(slide, vc_x - Inches(0.3), rly + Inches(0.04),
                  Inches(1.9), Inches(0.24),
                  {"text": "ループで自律操作", "size": 9.5, "bold": True,
                   "color": theme.MUTED, "font": theme.FONT_JP,
                   "align": PP_ALIGN.CENTER})

    # ==================================================================
    # RIGHT: parallel agents on a single Mac
    # ==================================================================
    R_x = Inches(6.88)
    R_w = Inches(5.85)
    R_top = Inches(1.78)
    R_h = Inches(3.55)
    theme.card(slide, R_x, R_top, R_w, R_h, fill=theme.CARD,
               line=theme.LINE, radius=0.05)
    theme.rect(slide, R_x, R_top, R_w, Inches(0.1), fill=theme.OPENAI,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, R_x + Inches(0.3), R_top + Inches(0.24),
                  R_w - Inches(0.6), Inches(0.3),
                  {"text": "並列エージェント（1台のMac上で同時実行）",
                   "size": 13, "bold": True, "color": theme.INK,
                   "font": theme.FONT_JP_B})

    # Mac container
    mac_x = R_x + Inches(0.34)
    mac_y = R_top + Inches(0.74)
    mac_w = R_w - Inches(0.68)
    mac_h = Inches(2.55)
    theme.rect(slide, mac_x, mac_y, mac_w, mac_h, fill=theme.PAPER,
               line=theme.OPENAI, line_w=1.4,
               shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    theme.textbox(slide, mac_x + Inches(0.2), mac_y + Inches(0.12),
                  mac_w - Inches(0.4), Inches(0.26),
                  {"text": "Mac（1台）", "size": 10.5, "bold": True,
                   "color": theme.MUTED, "font": theme.FONT_JP_B})

    # 3 agent nodes + 1 "your work" node coexisting
    nodes = [
        ("Agent A", theme.OPENAI, theme.CARD),
        ("Agent B", theme.OPENAI, theme.CARD),
        ("Agent C", theme.OPENAI_D, theme.CARD),
        ("あなたの作業", theme.GOLD, theme.INK),
    ]
    nn = len(nodes)
    inner_x = mac_x + Inches(0.26)
    inner_w = mac_w - Inches(0.52)
    nb_w = Inches(1.14)
    nb_gap = (inner_w - nb_w * nn) // (nn - 1)
    nb_y = mac_y + Inches(0.95)
    nb_h = Inches(1.18)
    for i, (label, col, txtc) in enumerate(nodes):
        nx = inner_x + i * (nb_w + nb_gap)
        is_user = (label == "あなたの作業")
        theme.rect(slide, nx, nb_y, nb_w, nb_h,
                   fill=(theme.GOLD_L if is_user else theme.OPENAI_L),
                   line=col, line_w=1.4,
                   shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1)
        theme.icon(slide, nx + nb_w // 2 - Inches(0.22),
                   nb_y + Inches(0.16), Inches(0.44),
                   shape=MSO_SHAPE.OVAL, fill=col,
                   glyph=("☺" if is_user else "◎"),
                   glyph_color=(theme.INK if is_user else theme.CARD),
                   glyph_size=15)
        theme.textbox(slide, nx - Inches(0.05), nb_y + Inches(0.7),
                      nb_w + Inches(0.1), Inches(0.42),
                      {"text": label,
                       "size": (10 if is_user else 11), "bold": True,
                       "color": (theme.GOLD if is_user else theme.OPENAI_D),
                       "font": theme.FONT_JP_B, "align": PP_ALIGN.CENTER},
                      anchor=MSO_ANCHOR.TOP, line_spacing=1.0)
    theme.textbox(slide, mac_x + Inches(0.2),
                  mac_y + mac_h - Inches(0.34), mac_w - Inches(0.4),
                  Inches(0.28),
                  {"text": "ユーザー自身のアプリをブロックせず共存",
                   "size": 10, "bold": True, "color": theme.INK_SOFT,
                   "font": theme.FONT_JP, "align": PP_ALIGN.CENTER})

    # ==================================================================
    # Region-availability chip row
    # ==================================================================
    reg_y = Inches(5.62)
    reg_h = Inches(1.0)
    theme.card(slide, Inches(0.6), reg_y, Inches(12.13), reg_h,
               fill=theme.OPENAI_L, line=theme.OPENAI, radius=0.06, line_w=1.4)
    theme.rect(slide, Inches(0.6), reg_y, Inches(0.12), reg_h,
               fill=theme.OPENAI, line=None, shape=MSO_SHAPE.RECTANGLE,
               radius=0)
    theme.icon(slide, Inches(0.92), reg_y + Inches(0.27), Inches(0.46),
               shape=MSO_SHAPE.OVAL, fill=theme.OPENAI, glyph="🌐",
               glyph_color=theme.CARD, glyph_size=16)
    theme.textbox(slide, Inches(1.56), reg_y + Inches(0.14),
                  Inches(4.2), Inches(0.72),
                  [{"text": "地域拡大", "size": 14, "bold": True,
                    "color": theme.OPENAI_D, "font": theme.FONT_JP_B,
                    "space_after": 2},
                   {"text": "EEA・UK・スイスでも利用可能に", "size": 11,
                    "bold": True, "color": theme.INK_SOFT,
                    "font": theme.FONT_JP}],
                  anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.04)
    feat_chips = ["Computer Use", "Chrome拡張", "Memories"]
    cw = [Inches(2.0), Inches(1.7), Inches(1.6)]
    cx = Inches(6.05)
    for txt, w in zip(feat_chips, cw):
        theme.chip(slide, cx, reg_y + Inches(0.31), w, Inches(0.42), txt,
                   fill=theme.OPENAI, color=theme.CARD, size=12, radius=0.5)
        cx += w + Inches(0.2)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s11_codex_compute.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
