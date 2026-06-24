"""s06 — Claude Code: サブエージェント & エージェントチーム."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CLAUDE CODE — SUBAGENTS",
                 "サブエージェント & エージェントチーム",
                 accent=theme.ANTHROPIC, page=6, total=17)

    # ==================================================================
    # LEFT figure: nesting hierarchy / tree
    # ==================================================================
    lx = Inches(0.6)
    lw = Inches(5.55)
    theme.card(slide, lx, Inches(1.78), lw, Inches(3.35),
               fill=theme.CARD, line=theme.LINE, radius=0.04)
    theme.textbox(slide, lx + Inches(0.28), Inches(1.95), lw - Inches(0.5),
                  Inches(0.32),
                  {"text": "ネスト構造（最大5階層まで）", "size": 14,
                   "bold": True, "color": theme.INK, "font": theme.FONT_JP_B})

    node_d = Inches(0.5)
    col_x = lx + Inches(0.55)        # leftmost node column
    indent = Inches(0.95)
    rows_y = [Inches(2.5), Inches(3.1), Inches(3.7), Inches(4.3)]
    tiers = [
        (0, theme.ANTHROPIC, "メインセッション", theme.INK),
        (1, theme.ANTHROPIC_D, "サブエージェント", theme.INK),
        (2, theme.SLATE, "サブエージェント", theme.INK),
        (3, theme.MUTED, "… さらにネスト", theme.INK_SOFT),
    ]
    prev_center = None
    for depth, (lvl, color, label, tcol) in enumerate(tiers):
        nx = col_x + lvl * indent
        ny = rows_y[depth]
        # elbow connector from parent node down-right to this node
        if prev_center is not None:
            px, py = prev_center
            theme.arrow(slide, px, py + node_d // 2,
                        px, ny + node_d // 2, color=theme.LINE, w=1.6,
                        end=None)
            theme.arrow(slide, px, ny + node_d // 2,
                        nx, ny + node_d // 2, color=color, w=1.6)
        theme.icon(slide, nx, ny, node_d, shape=MSO_SHAPE.OVAL, fill=color,
                   glyph=str(lvl + 1), glyph_color=theme.CARD, glyph_size=15)
        theme.textbox(slide, nx + node_d + Inches(0.12), ny,
                      lx + lw - (nx + node_d + Inches(0.12)) - Inches(0.15),
                      node_d,
                      {"text": label, "size": 12.5, "bold": True,
                       "color": tcol, "font": theme.FONT_JP_B},
                      anchor=MSO_ANCHOR.MIDDLE)
        prev_center = (nx + node_d // 2, ny)

    # depth badge
    theme.chip(slide, lx + lw - Inches(1.85), Inches(4.78), Inches(1.6),
               Inches(0.3), "最大 5 階層まで", fill=theme.ANTHROPIC_L,
               color=theme.ANTHROPIC_D, size=10.5, radius=0.5)

    # ==================================================================
    # RIGHT figure: Dynamic Workflows fan-out
    # ==================================================================
    rx = Inches(6.35)
    rw = Inches(6.38)
    theme.card(slide, rx, Inches(1.78), rw, Inches(3.35),
               fill=theme.CARD, line=theme.LINE, radius=0.04)
    theme.textbox(slide, rx + Inches(0.28), Inches(1.95), rw - Inches(0.5),
                  Inches(0.32),
                  {"text": "Dynamic Workflows（研究プレビュー）", "size": 14,
                   "bold": True, "color": theme.INK, "font": theme.FONT_JP_B})

    # orchestrator node (top center of card)
    orch_w = Inches(1.9)
    orch_h = Inches(0.5)
    orch_x = rx + (rw - orch_w) // 2
    orch_y = Inches(2.45)
    theme.rect(slide, orch_x, orch_y, orch_w, orch_h, fill=theme.ANTHROPIC,
               line=None, radius=0.3)
    theme.textbox(slide, orch_x, orch_y, orch_w, orch_h,
                  {"text": "オーケストレータ", "size": 11.5, "bold": True,
                   "color": theme.CARD, "font": theme.FONT_JP_B,
                   "align": PP_ALIGN.CENTER}, anchor=MSO_ANCHOR.MIDDLE)

    # grid of small parallel worker rects (2 rows x 6 cols = 12)
    cols, rows = 6, 2
    sw = Inches(0.82)
    sh = Inches(0.42)
    gx = Inches(0.135)
    gy = Inches(0.26)
    grid_w = cols * sw + (cols - 1) * gx
    grid_x0 = rx + (rw - grid_w) // 2
    grid_y0 = Inches(3.55)
    orch_cx = orch_x + orch_w // 2
    orch_by = orch_y + orch_h
    for r in range(rows):
        for c in range(cols):
            wx = grid_x0 + c * (sw + gx)
            wy = grid_y0 + r * (sh + gy)
            if r == 0:
                # fan connector from orchestrator to each top-row worker
                theme.arrow(slide, orch_cx, orch_by,
                            wx + sw // 2, wy, color=theme.ANTHROPIC_L,
                            w=1.1, end=None)
            theme.rect(slide, wx, wy, sw, sh, fill=theme.ANTHROPIC_L,
                       line=theme.ANTHROPIC, line_w=0.75, radius=0.18)
            theme.textbox(slide, wx, wy, sw, sh,
                          {"text": "SA", "size": 9, "bold": True,
                           "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO,
                           "align": PP_ALIGN.CENTER},
                          anchor=MSO_ANCHOR.MIDDLE)

    theme.textbox(slide, rx + Inches(0.28), Inches(4.74), rw - Inches(0.5),
                  Inches(0.34),
                  {"text": "数十〜数百の並列サブエージェント／コードベース規模のマイグレーション",
                   "size": 10.5, "bold": True, "color": theme.MUTED,
                   "font": theme.FONT_JP_B})

    # ==================================================================
    # --agents frontmatter chip cloud
    # ==================================================================
    fy = Inches(5.45)
    theme.textbox(slide, Inches(0.6), fy, Inches(6.0), Inches(0.3),
                  {"runs": [
                      {"text": "--agents", "size": 12.5, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO},
                      {"text": " frontmatter キー", "size": 12.5, "bold": True,
                       "color": theme.INK, "font": theme.FONT_JP_B},
                  ]})

    keys = ["description", "prompt", "tools", "model", "permissionMode",
            "mcpServers", "hooks", "maxTurns", "skills", "memory", "effort",
            "background", "isolation"]
    cx = Inches(0.6)
    cy = Inches(5.84)
    ch = Inches(0.3)
    pad = Inches(0.13)
    gap = Inches(0.1)
    row_gap = Inches(0.12)
    max_x = Inches(12.73)
    for k in keys:
        cw = pad * 2 + Inches(0.078 * len(k))
        if cx + cw > max_x:
            cx = Inches(0.6)
            cy = cy + ch + row_gap
        # mono chip (theme.chip forces FONT_JP_B, so build manually)
        theme.rect(slide, cx, cy, cw, ch, fill=theme.ANTHROPIC_L,
                   line=theme.ANTHROPIC, line_w=0.6,
                   shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
        theme.textbox(slide, cx, cy, cw, ch,
                      {"text": k, "size": 10.5, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO,
                       "align": PP_ALIGN.CENTER}, anchor=MSO_ANCHOR.MIDDLE)
        cx = cx + cw + gap

    # ==================================================================
    # one-line note
    # ==================================================================
    ny = cy + ch + Inches(0.18)
    theme.rect(slide, Inches(0.6), ny + Inches(0.04), Inches(0.09),
               Inches(0.24), fill=theme.ANTHROPIC, line=None,
               shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, Inches(0.8), ny, Inches(11.9), Inches(0.32),
                  {"runs": [
                      {"text": "claude agents", "size": 11.5, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO},
                      {"text": "（Agent view）で全セッションを「実行中／ユーザー待ち／完了」で俯瞰。",
                       "size": 11.5, "bold": False, "color": theme.INK_SOFT,
                       "font": theme.FONT_JP},
                  ]}, anchor=MSO_ANCHOR.MIDDLE)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s06_cc_subagents.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
