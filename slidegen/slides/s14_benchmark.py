"""s14 — BENCHMARK: Terminal-Bench 2.1 horizontal bar chart (drawn manually)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "BENCHMARK", "Terminal-Bench 2.1（2026-06-17）",
                 accent=theme.ACCENT, page=14, total=17)

    # ---- Chart geometry ------------------------------------------------
    # Common left axis x; 100% maps to 9.0in of width.
    axis_x = Inches(3.55)
    full_w = Inches(8.9)            # width for 100% (≈9in)
    chart_top = Inches(2.35)
    bar_h = Inches(0.82)
    row_gap = Inches(0.55)
    track_h = bar_h                  # background track height

    def scale(pct):
        return Inches(full_w.inches * pct / 100.0)

    rows = [
        ("Codex", "GPT-5.5", 83.4, theme.OPENAI, theme.OPENAI_L),
        ("Claude Code", "Fable 5", 83.1, theme.ANTHROPIC, theme.ANTHROPIC_L),
    ]

    # Light vertical gridlines at 25/50/75/100 for reference scale.
    grid_top = chart_top - Inches(0.18)
    grid_bot = chart_top + (bar_h + row_gap) * len(rows) - row_gap + Inches(0.18)
    grid_h = grid_bot - grid_top
    for pct in (25, 50, 75, 100):
        gx = axis_x + scale(pct)
        theme.rect(slide, gx, grid_top, Pt(1.0), grid_h,
                   fill=theme.LINE, line=None, shape=MSO_SHAPE.RECTANGLE,
                   radius=0)
        theme.textbox(slide, gx - Inches(0.25), grid_bot + Inches(0.04),
                      Inches(0.5), Inches(0.24),
                      {"text": f"{pct}", "size": 10, "bold": True,
                       "color": theme.MUTED, "font": theme.FONT_LATIN,
                       "align": PP_ALIGN.CENTER})

    # Baseline axis (vertical line at 0).
    theme.rect(slide, axis_x, grid_top, Pt(1.8), grid_h,
               fill=theme.INK_SOFT, line=None, shape=MSO_SHAPE.RECTANGLE,
               radius=0)
    # "0" label
    theme.textbox(slide, axis_x - Inches(0.4), grid_bot + Inches(0.04),
                  Inches(0.8), Inches(0.24),
                  {"text": "0", "size": 10, "bold": True,
                   "color": theme.MUTED, "font": theme.FONT_LATIN,
                   "align": PP_ALIGN.CENTER})

    y = chart_top
    for name, model, pct, col, tint in rows:
        # Left label (tool name + model)
        theme.textbox(slide, Inches(0.6), y, Inches(2.85), bar_h,
                      [{"text": name, "size": 16, "bold": True,
                        "color": theme.INK, "font": theme.FONT_JP_B,
                        "align": PP_ALIGN.RIGHT, "space_after": 0},
                       {"text": model, "size": 11, "bold": True,
                        "color": theme.MUTED, "font": theme.FONT_LATIN,
                        "align": PP_ALIGN.RIGHT}],
                      anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

        # Full 100% track (faint) so equal length is visually grounded.
        theme.rect(slide, axis_x, y, full_w, track_h, fill=theme.CARD,
                   line=theme.LINE, line_w=1.0,
                   shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
        # Filled bar
        theme.rect(slide, axis_x, y, scale(pct), bar_h, fill=col, line=None,
                   shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
        # % label at bar end
        theme.textbox(slide, axis_x + scale(pct) + Inches(0.12), y,
                      Inches(1.4), bar_h,
                      {"text": f"{pct:.1f}%", "size": 19, "bold": True,
                       "color": col, "font": theme.FONT_JP_B},
                      anchor=MSO_ANCHOR.MIDDLE)
        y += bar_h + row_gap

    # ---- Legend --------------------------------------------------------
    # Legend: place each entry at a manually-spaced x so labels never collide
    # (theme.legend's auto-advance is tight for these labels).
    theme.legend(slide, Inches(3.55), Inches(4.55), [("Codex", theme.OPENAI)])
    theme.legend(slide, Inches(5.55), Inches(4.55),
                 [("Claude Code", theme.ANTHROPIC)])

    # ---- GOLD callout note --------------------------------------------
    note_x = Inches(3.55)
    note_y = Inches(5.25)
    note_w = Inches(9.18)
    note_h = Inches(1.25)
    theme.card(slide, note_x, note_y, note_w, note_h, fill=theme.GOLD_L,
               line=theme.GOLD, radius=0.07, line_w=1.4)
    theme.rect(slide, note_x, note_y, Inches(0.14), note_h, fill=theme.GOLD,
               line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.icon(slide, note_x + Inches(0.34), note_y + Inches(0.34),
               Inches(0.56), shape=MSO_SHAPE.OVAL, fill=theme.GOLD,
               glyph="≈", glyph_color=theme.PAPER, glyph_size=22)
    theme.textbox(slide, note_x + Inches(1.18), note_y, note_w - Inches(1.4),
                  note_h,
                  [{"text": "両者は誤差レベルでほぼ拮抗", "size": 19,
                    "bold": True, "color": theme.INK, "font": theme.FONT_JP_B,
                    "space_after": 3},
                   {"text": "83.4% と 83.1%、その差はわずか 0.3 ポイント。"
                            "実質的に同等の性能と言える。",
                    "size": 13, "bold": True, "color": theme.INK_SOFT,
                    "font": theme.FONT_JP_B}],
                  anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s14_benchmark.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
