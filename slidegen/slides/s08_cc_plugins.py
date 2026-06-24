"""s08 — CLAUDE CODE: プラグイン / MCP / Skills (bundle diagram)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CLAUDE CODE — PLUGINS", "プラグイン / MCP / Skills",
                 accent=theme.ANTHROPIC, page=8, total=17)

    # ====================================================================
    # LEFT: bundle diagram — central container enclosing 5 component chips
    # ====================================================================
    bx = Inches(0.6)
    by = Inches(1.78)
    bw = Inches(6.95)
    bh = Inches(3.05)

    # Outer container (the "plugin" version-managed bundle)
    theme.card(slide, bx, by, bw, bh, fill=theme.ANTHROPIC_L,
               line=theme.ANTHROPIC, radius=0.05, line_w=1.6)
    # Container label band
    theme.rect(slide, bx, by, bw, Inches(0.52), fill=theme.ANTHROPIC,
               line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    theme.rect(slide, bx, by + Inches(0.34), bw, Inches(0.18),
               fill=theme.ANTHROPIC, line=None, shape=MSO_SHAPE.RECTANGLE,
               radius=0)
    theme.textbox(slide, bx + Inches(0.28), by, bw - Inches(0.56),
                  Inches(0.52),
                  {"text": "プラグイン（バージョン管理バンドル）", "size": 15,
                   "bold": True, "color": theme.PAPER, "font": theme.FONT_JP_B},
                  anchor=MSO_ANCHOR.MIDDLE)

    # 5 component chips inside the container (3 + 2 grid)
    comps = ["skills", "subagents", "commands", "hooks", "MCP定義"]
    inner_x = bx + Inches(0.3)
    inner_w = bw - Inches(0.6)
    cgap = Inches(0.22)
    cw = (inner_w - cgap * 2) / 3
    ch = Inches(0.92)
    row1_y = by + Inches(0.74)
    row2_y = row1_y + ch + Inches(0.22)

    # row 1: three chips
    for i, label in enumerate(comps[:3]):
        x = inner_x + i * (cw + cgap)
        theme.card(slide, x, row1_y, cw, ch, fill=theme.CARD,
                   line=theme.ANTHROPIC, radius=0.10, line_w=1.2)
        theme.textbox(slide, x, row1_y, cw, ch,
                      {"text": label, "size": 16, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO,
                       "align": PP_ALIGN.CENTER},
                      anchor=MSO_ANCHOR.MIDDLE)
    # row 2: two chips, centered under
    row2_total = cw * 2 + cgap
    row2_x0 = inner_x + (inner_w - row2_total) / 2
    for i, label in enumerate(comps[3:]):
        x = row2_x0 + i * (cw + cgap)
        font = theme.FONT_MONO if label == "hooks" else theme.FONT_JP_B
        theme.card(slide, x, row2_y, cw, ch, fill=theme.CARD,
                   line=theme.ANTHROPIC, radius=0.10, line_w=1.2)
        theme.textbox(slide, x, row2_y, cw, ch,
                      {"text": label, "size": 16, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": font,
                       "align": PP_ALIGN.CENTER},
                      anchor=MSO_ANCHOR.MIDDLE)

    # Callout: /plugin 1コマンドで一括導入
    co_y = by + bh + Inches(0.18)
    co_h = Inches(0.62)
    theme.card(slide, bx, co_y, bw, co_h, fill=theme.SLATE,
               line=None, radius=0.10)
    theme.textbox(slide, bx + Inches(0.28), co_y, bw - Inches(0.56), co_h,
                  {"runs": [
                      {"text": "/plugin", "size": 16, "bold": True,
                       "color": theme.GOLD_L, "font": theme.FONT_MONO},
                      {"text": "  1コマンドで 5要素を一括導入",
                       "size": 14, "bold": True, "color": theme.PAPER,
                       "font": theme.FONT_JP_B}]},
                  anchor=MSO_ANCHOR.MIDDLE)

    # ====================================================================
    # RIGHT COLUMN
    # ====================================================================
    rx = Inches(7.78)
    rw = Inches(4.95)

    # ---- 読み込み元 mini-figure ----------------------------------------
    ld_y = Inches(1.78)
    ld_h = Inches(1.78)
    theme.card(slide, rx, ld_y, rw, ld_h, fill=theme.CARD,
               line=theme.LINE, radius=0.05)
    theme.rect(slide, rx, ld_y, Inches(0.1), ld_h, fill=theme.ANTHROPIC,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, rx + Inches(0.28), ld_y + Inches(0.16),
                  rw - Inches(0.56), Inches(0.3),
                  {"text": "読み込み元", "size": 13, "bold": True,
                   "color": theme.ANTHROPIC_D, "font": theme.FONT_JP_B})

    # source chips -> arrow -> plugin
    src_y = ld_y + Inches(0.52)
    sch = Inches(0.42)
    theme.chip(slide, rx + Inches(0.28), src_y, Inches(1.2), sch, ".zip",
               fill=theme.ANTHROPIC_L, color=theme.ANTHROPIC_D, size=13,
               radius=0.3, line=theme.ANTHROPIC)
    theme.chip(slide, rx + Inches(0.28), src_y + Inches(0.48), Inches(1.2),
               sch, "URL", fill=theme.ANTHROPIC_L, color=theme.ANTHROPIC_D,
               size=13, radius=0.3, line=theme.ANTHROPIC)
    # arrow to plugin target
    amid_y = src_y + Inches(0.45)
    theme.arrow(slide, rx + Inches(1.6), amid_y, rx + Inches(2.5), amid_y,
                color=theme.ANTHROPIC, w=2.4, end="triangle")
    theme.chip(slide, rx + Inches(2.62), src_y + Inches(0.03), Inches(1.95),
               Inches(0.78), "プラグイン", fill=theme.ANTHROPIC,
               color=theme.PAPER, size=14, radius=0.18)

    # flags line (mono)
    theme.textbox(slide, rx + Inches(0.28), ld_y + Inches(1.50),
                  rw - Inches(0.56), Inches(0.3),
                  {"runs": [
                      {"text": "--plugin-dir", "size": 11, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO},
                      {"text": " が .zip 受理 ／ ", "size": 11, "bold": False,
                       "color": theme.INK_SOFT, "font": theme.FONT_JP},
                      {"text": "--plugin-url", "size": 11, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO},
                      {"text": " で取得", "size": 11, "bold": False,
                       "color": theme.INK_SOFT, "font": theme.FONT_JP}]})

    # ---- Skills × スラッシュコマンド統合 card --------------------------
    sk_y = ld_y + ld_h + Inches(0.2)
    sk_h = Inches(1.62)
    theme.card(slide, rx, sk_y, rw, sk_h, fill=theme.GOLD_L,
               line=theme.GOLD, radius=0.05, line_w=1.2)
    theme.textbox(slide, rx + Inches(0.28), sk_y + Inches(0.16),
                  rw - Inches(0.56), Inches(0.3),
                  {"text": "Skills × スラッシュコマンド統合", "size": 13,
                   "bold": True, "color": theme.INK, "font": theme.FONT_JP_B})
    theme.textbox(slide, rx + Inches(0.28), sk_y + Inches(0.54),
                  rw - Inches(0.56), Inches(1.0),
                  [{"runs": [
                      {"text": ".claude/commands/", "size": 11.5, "bold": True,
                       "color": theme.INK, "font": theme.FONT_MONO},
                      {"text": " も動作。推奨は ", "size": 11.5, "bold": False,
                       "color": theme.INK_SOFT, "font": theme.FONT_JP},
                      {"text": ".claude/skills/", "size": 11.5, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO}],
                    "space_after": 4},
                   {"runs": [
                      {"text": "各 skill に ", "size": 11.5, "bold": False,
                       "color": theme.INK_SOFT, "font": theme.FONT_JP},
                      {"text": "/slash-command", "size": 11.5, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO},
                      {"text": " インターフェース", "size": 11.5, "bold": False,
                       "color": theme.INK_SOFT, "font": theme.FONT_JP}]}],
                  line_spacing=1.1)

    # ====================================================================
    # BOTTOM: DANGER-tinted security note (full width)
    # ====================================================================
    sec_y = Inches(5.74)
    sec_h = Inches(1.18)
    sec_w = Inches(12.13)
    theme.card(slide, Inches(0.6), sec_y, sec_w, sec_h,
               fill=theme.ANTHROPIC_L, line=theme.DANGER, radius=0.05,
               line_w=1.4)
    theme.rect(slide, Inches(0.6), sec_y, Inches(0.1), sec_h, fill=theme.DANGER,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.icon(slide, Inches(0.86), sec_y + Inches(0.34), Inches(0.5),
               shape=MSO_SHAPE.OVAL, fill=theme.DANGER, glyph="!",
               glyph_color=theme.PAPER, glyph_size=22)
    theme.textbox(slide, Inches(1.56), sec_y + Inches(0.16),
                  sec_w - Inches(1.2), Inches(0.86),
                  [{"runs": [
                      {"text": "安全制約：", "size": 13, "bold": True,
                       "color": theme.DANGER, "font": theme.FONT_JP_B},
                      {"text": "プラグイン由来サブエージェントは ",
                       "size": 12.5, "bold": False, "color": theme.INK,
                       "font": theme.FONT_JP},
                      {"text": "hooks / mcpServers / permissionMode",
                       "size": 12, "bold": True, "color": theme.DANGER,
                       "font": theme.FONT_MONO},
                      {"text": " frontmatter 非対応", "size": 12.5,
                       "bold": False, "color": theme.INK, "font": theme.FONT_JP}],
                    "space_after": 3},
                   {"runs": [
                      {"text": "security-guidance", "size": 12, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": theme.FONT_MONO},
                      {"text": " プラグインが作業中に脆弱性レビューを実行",
                       "size": 12.5, "bold": False, "color": theme.INK_SOFT,
                       "font": theme.FONT_JP}]}],
                  line_spacing=1.1)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s08_cc_plugins.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
