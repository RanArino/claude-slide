"""s07 — Claude Code: Auto Mode（権限の自動判定）."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CLAUDE CODE — AUTO MODE", "Auto Mode：権限の自動判定",
                 accent=theme.ANTHROPIC, page=7, total=17)

    # ==================================================================
    # LEFT: decision-flow figure
    # ==================================================================
    fx = Inches(0.6)
    fw = Inches(6.65)
    fy = Inches(1.78)
    fh = Inches(3.55)
    theme.card(slide, fx, fy, fw, fh, fill=theme.CARD, line=theme.LINE,
               radius=0.04)
    theme.textbox(slide, fx + Inches(0.28), fy + Inches(0.16),
                  fw - Inches(0.5), Inches(0.32),
                  {"text": "判定フロー", "size": 14, "bold": True,
                   "color": theme.INK, "font": theme.FONT_JP_B})

    bw = Inches(2.05)
    bh = Inches(0.62)
    col_x = fx + Inches(0.42)              # input + classifier column
    in_y = fy + Inches(0.95)
    cls_y = fy + Inches(2.05)

    # input node
    theme.rect(slide, col_x, in_y, bw, bh, fill=theme.SLATE, line=None,
               radius=0.18)
    theme.textbox(slide, col_x, in_y, bw, bh,
                  {"text": "アクション要求", "size": 12, "bold": True,
                   "color": theme.CARD, "font": theme.FONT_JP_B,
                   "align": PP_ALIGN.CENTER}, anchor=MSO_ANCHOR.MIDDLE)

    # arrow down to classifier
    theme.arrow(slide, col_x + bw // 2, in_y + bh,
                col_x + bw // 2, cls_y, color=theme.INK_SOFT, w=2.0)

    # classifier node (accent)
    theme.rect(slide, col_x, cls_y, bw, bh, fill=theme.ANTHROPIC, line=None,
               radius=0.18)
    theme.textbox(slide, col_x, cls_y, bw, bh,
                  [{"text": "分類器", "size": 12.5, "bold": True,
                    "color": theme.CARD, "font": theme.FONT_JP_B,
                    "align": PP_ALIGN.CENTER, "space_after": 0},
                   {"text": "classifier", "size": 9, "bold": False,
                    "color": theme.ANTHROPIC_L, "font": theme.FONT_MONO,
                    "align": PP_ALIGN.CENTER}],
                  anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # two branch boxes on the right
    obw = Inches(2.7)
    obh = Inches(0.78)
    obx = fx + fw - obw - Inches(0.35)
    safe_y = fy + Inches(0.82)
    risk_y = fy + Inches(2.05)
    cls_rx = col_x + bw
    cls_cy = cls_y + bh // 2

    # safe branch (green tint)
    theme.arrow(slide, cls_rx, cls_cy, obx, safe_y + obh // 2,
                color=theme.OPENAI, w=1.8)
    theme.rect(slide, obx, safe_y, obw, obh, fill=theme.OPENAI_L,
               line=theme.OPENAI, line_w=1.2, radius=0.12)
    theme.textbox(slide, obx + Inches(0.16), safe_y, obw - Inches(0.3), obh,
                  [{"text": "✅ 安全", "size": 12, "bold": True,
                    "color": theme.OPENAI_D, "font": theme.FONT_JP_B,
                    "space_after": 2},
                   {"text": "中断なしで実行", "size": 11, "bold": False,
                    "color": theme.INK_SOFT, "font": theme.FONT_JP}],
                  anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # risk branch (danger tint)
    theme.arrow(slide, cls_rx, cls_cy, obx, risk_y + obh // 2,
                color=theme.DANGER, w=1.8)
    theme.rect(slide, obx, risk_y, obw, obh, fill=theme.GOLD_L,
               line=theme.DANGER, line_w=1.2, radius=0.12)
    theme.textbox(slide, obx + Inches(0.16), risk_y, obw - Inches(0.3), obh,
                  [{"text": "⛔ リスク", "size": 12, "bold": True,
                    "color": theme.DANGER, "font": theme.FONT_JP_B,
                    "space_after": 2},
                   {"text": "ブロック", "size": 11, "bold": False,
                    "color": theme.INK_SOFT, "font": theme.FONT_JP}],
                  anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # caption inside the card
    theme.textbox(slide, fx + Inches(0.28), fy + fh - Inches(0.5),
                  fw - Inches(0.56), Inches(0.42),
                  {"runs": [
                      {"text": "「全承認」と ", "size": 10, "bold": False,
                       "color": theme.MUTED, "font": theme.FONT_JP},
                      {"text": "--dangerously-skip-permissions", "size": 10,
                       "bold": True, "color": theme.MUTED,
                       "font": theme.FONT_MONO},
                      {"text": " の中間（2026-03-23週・研究プレビュー）", "size": 10,
                       "bold": False, "color": theme.MUTED, "font": theme.FONT_JP},
                  ]}, line_spacing=1.05)

    # ==================================================================
    # RIGHT: ブロック対象 list card (DANGER-tinted)
    # ==================================================================
    bx = Inches(7.45)
    bw2 = Inches(5.28)
    theme.card(slide, bx, fy, bw2, fh, fill=theme.GOLD_L, line=theme.DANGER,
               radius=0.04, line_w=1.3)
    theme.rect(slide, bx, fy, Inches(0.11), fh, fill=theme.DANGER, line=None,
               shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, bx + Inches(0.3), fy + Inches(0.16),
                  bw2 - Inches(0.5), Inches(0.32),
                  {"text": "⛔ ブロック対象", "size": 14, "bold": True,
                   "color": theme.DANGER, "font": theme.FONT_JP_B})

    blocks = [
        [{"text": "指示外の破壊的 git 操作", "font": theme.FONT_JP}],
        [{"text": "自分が作っていないコミットへの ", "font": theme.FONT_JP},
         {"text": "git commit --amend", "font": theme.FONT_MONO}],
        [{"text": "指定外スタックへの ", "font": theme.FONT_JP},
         {"text": "terraform/pulumi/cdk destroy", "font": theme.FONT_MONO}],
        [{"text": "Hard deny rules（allow例外を無視して無条件ブロック）",
          "font": theme.FONT_JP}],
        [{"text": "acceptEdits でもコード実行され得る書き込み前にプロンプト",
          "font": theme.FONT_JP}],
    ]
    iy = fy + Inches(0.62)
    row_h = Inches(0.54)
    for runs in blocks:
        # bullet dot
        theme.icon(slide, bx + Inches(0.32), iy + Inches(0.07), Inches(0.13),
                   shape=MSO_SHAPE.OVAL, fill=theme.DANGER)
        theme.textbox(slide, bx + Inches(0.58), iy,
                      bw2 - Inches(0.78), row_h,
                      {"runs": [dict(r, size=11, bold=False,
                                     color=theme.INK_SOFT) for r in runs]},
                      line_spacing=1.05, anchor=MSO_ANCHOR.MIDDLE)
        iy = iy + row_h

    # ==================================================================
    # 対応プラン拡大 chip row
    # ==================================================================
    py = Inches(5.6)
    theme.textbox(slide, Inches(0.6), py, Inches(2.6), Inches(0.34),
                  {"text": "対応プラン拡大", "size": 13, "bold": True,
                   "color": theme.INK, "font": theme.FONT_JP_B},
                  anchor=MSO_ANCHOR.MIDDLE)

    seq = [
        ("Pro", "Sonnet 4.6", theme.SLATE),
        ("Bedrock / Vertex / Foundry", "Opus 4.7 / 4.8", theme.ANTHROPIC),
    ]
    cx = Inches(2.95)
    cyy = py - Inches(0.05)
    chip_h = Inches(0.5)
    for i, (plan, model, color) in enumerate(seq):
        cw = Inches(2.7) if i == 0 else Inches(3.85)
        theme.rect(slide, cx, cyy, cw, chip_h, fill=theme.CARD, line=color,
                   line_w=1.3, radius=0.2)
        theme.textbox(slide, cx + Inches(0.16), cyy, cw - Inches(0.3), chip_h,
                      [{"text": plan, "size": 11.5, "bold": True,
                        "color": color, "font": theme.FONT_JP_B,
                        "space_after": 1},
                       {"text": model, "size": 10, "bold": False,
                        "color": theme.INK_SOFT, "font": theme.FONT_MONO}],
                      anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        if i < len(seq) - 1:
            theme.arrow(slide, cx + cw + Inches(0.06), cyy + chip_h // 2,
                        cx + cw + Inches(0.42), cyy + chip_h // 2,
                        color=theme.INK_SOFT, w=2.0)
        cx = cx + cw + Inches(0.5)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s07_cc_automode.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
