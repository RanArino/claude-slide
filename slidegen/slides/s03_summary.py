"""s03 — Executive summary slide: 「補完」から「委譲」へ."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "EXECUTIVE SUMMARY",
                 "2026年は「補完」から「委譲」へ", accent=theme.ACCENT,
                 page=3, total=17)

    # ---- Central transition diagram -----------------------------------
    dia_top = Inches(1.95)
    dia_h = Inches(2.45)

    # Left card: 補完 (completion) — muted.
    lx = Inches(0.6)
    lw = Inches(4.55)
    theme.card(slide, lx, dia_top, lw, dia_h, fill=theme.CARD,
               line=theme.LINE, radius=0.05)
    theme.chip(slide, lx + Inches(0.3), dia_top + Inches(0.28),
               Inches(1.5), Inches(0.4), "FROM", fill=theme.MUTED,
               size=12, radius=0.5)
    theme.textbox(slide, lx + Inches(0.3), dia_top + Inches(0.86),
                  lw - Inches(0.6), Inches(0.85),
                  [{"text": "補完", "size": 34, "bold": True,
                    "color": theme.INK_SOFT, "font": theme.FONT_JP_B,
                    "space_after": 0},
                   {"text": "completion", "size": 14, "bold": True,
                    "color": theme.MUTED, "font": theme.FONT_LATIN,
                    "space_before": 2}],
                  line_spacing=1.0)
    theme.textbox(slide, lx + Inches(0.3), dia_top + Inches(1.95),
                  lw - Inches(0.6), Inches(0.4),
                  {"text": "コードの一行・一関数を補助", "size": 13,
                   "bold": False, "color": theme.MUTED,
                   "font": theme.FONT_JP})

    # Big arrow in the middle.
    ax1 = lx + lw + Inches(0.18)
    ax2 = ax1 + Inches(1.05)
    ay = int(dia_top + dia_h // 2)
    theme.arrow(slide, ax1, ay, ax2, ay, color=theme.ACCENT, w=5.0,
                end="triangle")

    # Right card: 委譲 (delegation) — highlighted ACCENT, extends to right margin.
    rx = ax2 + Inches(0.18)
    rw = Inches(13.333) - Inches(0.6) - rx
    theme.card(slide, rx, dia_top, rw, dia_h, fill=theme.ACCENT,
               line=theme.ACCENT, radius=0.05)
    theme.chip(slide, rx + Inches(0.32), dia_top + Inches(0.28),
               Inches(1.5), Inches(0.4), "TO", fill=theme.GOLD,
               color=theme.INK, size=12, radius=0.5)
    theme.textbox(slide, rx + Inches(0.32), dia_top + Inches(0.82),
                  Inches(2.7), Inches(0.85),
                  [{"text": "委譲", "size": 34, "bold": True,
                    "color": theme.CARD, "font": theme.FONT_JP_B,
                    "space_after": 0},
                   {"text": "delegation", "size": 14, "bold": True,
                    "color": theme.ACCENT_L, "font": theme.FONT_LATIN,
                    "space_before": 2}],
                  line_spacing=1.0)

    # Chips under the right card (delegation targets).
    chips = ["Issue", "テスト", "マイグレーション", "リファクタ",
             "クリーンアップ"]
    cw_each = [0.95, 1.0, 1.85, 1.35, 1.65]
    cy = dia_top + Inches(1.78)
    ccx = rx + Inches(0.32)
    avail_right = rx + rw - Inches(0.32)
    line2_x = ccx
    line1_x = ccx
    # place first row
    row1 = chips[:3]
    row1_w = cw_each[:3]
    cur = line1_x
    for txt, w in zip(row1, row1_w):
        theme.chip(slide, cur, cy, Inches(w), Inches(0.36), txt,
                   fill=theme.CARD, color=theme.ACCENT, size=11.5, radius=0.5)
        cur += Inches(w) + Inches(0.14)
    # second row
    cy2 = cy + Inches(0.46)
    cur = line2_x
    for txt, w in zip(chips[3:], cw_each[3:]):
        theme.chip(slide, cur, cy2, Inches(w), Inches(0.36), txt,
                   fill=theme.CARD, color=theme.ACCENT, size=11.5, radius=0.5)
        cur += Inches(w) + Inches(0.14)

    # ---- Three stat callout cards along the bottom --------------------
    stat_top = Inches(4.85)
    stat_h = Inches(1.95)
    s_left = Inches(0.6)
    s_w = Inches(3.97)
    s_gap = Inches(0.21)

    stats = [
        ("$206.5B", theme.ANTHROPIC,
         "2026年のAIエージェント支出予測",
         "前年比 +139% ・ Gartner"),
        ("拮抗", theme.ACCENT,
         "Terminal-Bench 2.1 の接戦",
         "Codex 83.4% vs Claude 83.1%"),
        ("Workspace 化", theme.OPENAI,
         "コーディングエージェントの進化",
         "長時間エンジニアリング作業の拠点へ"),
    ]

    for i, (num, col, label, sub) in enumerate(stats):
        x = s_left + i * (s_w + s_gap)
        theme.card(slide, x, stat_top, s_w, stat_h, fill=theme.CARD,
                   line=theme.LINE, radius=0.05)
        # top accent bar
        theme.rect(slide, x, stat_top, s_w, Inches(0.1), fill=col, line=None,
                   shape=MSO_SHAPE.RECTANGLE, radius=0)
        # big colored number
        num_size = 40 if num.startswith("$") else (30 if num == "拮抗" else 26)
        theme.textbox(slide, x + Inches(0.28), stat_top + Inches(0.32),
                      s_w - Inches(0.56), Inches(0.85),
                      {"text": num, "size": num_size, "bold": True,
                       "color": col, "font": theme.FONT_JP_B},
                      anchor=MSO_ANCHOR.MIDDLE)
        # label + sub
        theme.textbox(slide, x + Inches(0.28), stat_top + Inches(1.18),
                      s_w - Inches(0.56), Inches(0.7),
                      [{"text": label, "size": 13, "bold": True,
                        "color": theme.INK, "font": theme.FONT_JP_B,
                        "space_after": 3},
                       {"text": sub, "size": 11, "bold": False,
                        "color": theme.MUTED, "font": theme.FONT_JP}],
                      line_spacing=1.05)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s03_summary.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
