"""s04 — LANDSCAPE: AIコーディングエージェントの全体像 (overview map)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def _pillar(slide, x, y, w, title, sub, accent, tint, chips):
    """Draw a vendor pillar: tinted card with header + capability chips."""
    head_h = Inches(0.92)
    body_h = Inches(2.62)
    h = head_h + body_h
    # Body card (tinted)
    theme.card(slide, x, y, w, h, fill=tint, line=accent, radius=0.05, line_w=1.4)
    # Header band
    theme.rect(slide, x, y, w, head_h, fill=accent, line=None,
               shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    # Square off bottom of the header band so it sits flush on the card
    theme.rect(slide, x, y + head_h - Inches(0.18), w, Inches(0.18),
               fill=accent, line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
    theme.textbox(slide, x + Inches(0.28), y + Inches(0.14), w - Inches(0.56),
                  Inches(0.66),
                  [{"text": title, "size": 22, "bold": True,
                    "color": theme.PAPER, "font": theme.FONT_JP_B,
                    "space_after": 1},
                   {"text": sub, "size": 12, "bold": True,
                    "color": theme.PAPER, "font": theme.FONT_JP_B}],
                  line_spacing=1.0)

    # Capability chips, stacked vertically
    cx = x + Inches(0.28)
    cw = w - Inches(0.56)
    cy = y + head_h + Inches(0.22)
    ch = Inches(0.46)
    gap = Inches(0.155)
    for label in chips:
        theme.chip(slide, cx, cy, cw, ch, label, fill=theme.CARD,
                   color=accent, size=13, radius=0.28, line=accent)
        cy += ch + gap


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "LANDSCAPE", "AIコーディングエージェントの全体像",
                 accent=theme.SLATE, page=4, total=17)

    # ---- Two vendor pillars -------------------------------------------
    pillar_w = Inches(5.55)
    gap = Inches(0.5)
    total_w = pillar_w * 2 + gap
    left_x = (theme.SLIDE_W - total_w) / 2
    right_x = left_x + pillar_w + gap
    py = Inches(1.78)

    _pillar(slide, left_x, py, pillar_w,
            "Claude Code", "Anthropic",
            theme.ANTHROPIC, theme.ANTHROPIC_L,
            ["サブエージェント階層", "Dynamic Workflows",
             "Auto Mode", "Plugins + MCP + Skills"])

    _pillar(slide, right_x, py, pillar_w,
            "OpenAI Codex", "OpenAI",
            theme.OPENAI, theme.OPENAI_L,
            ["GPT-5.3-Codex", "Computer Use",
             "90+ Plugins", "Noise 暗号化リモート"])

    # ---- 共通トレンド band (full width) -------------------------------
    band_x = left_x
    band_w = total_w
    band_y = py + Inches(3.54) + Inches(0.18)
    band_h = Inches(0.86)
    theme.card(slide, band_x, band_y, band_w, band_h,
               fill=theme.ACCENT_L, line=theme.ACCENT, radius=0.06, line_w=1.2)
    theme.textbox(slide, band_x + Inches(0.26), band_y, Inches(1.35), band_h,
                  {"text": "共通\nトレンド", "size": 14, "bold": True,
                   "color": theme.ACCENT, "font": theme.FONT_JP_B},
                  anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    common = ["委譲モデル", "並列マルチエージェント", "Computer Use",
              "安全レイヤ", "Plugin + MCP"]
    cx = band_x + Inches(1.75)
    avail = band_w - Inches(1.95)
    cgap = Inches(0.16)
    cw = (avail - cgap * (len(common) - 1)) / len(common)
    ch = Inches(0.5)
    cy = band_y + (band_h - ch) / 2
    for label in common:
        theme.chip(slide, cx, cy, cw, ch, label, fill=theme.ACCENT,
                   color=theme.PAPER, size=12, radius=0.3)
        cx += cw + cgap

    # ---- 他のプレイヤー row (muted) -----------------------------------
    row_y = band_y + band_h + Inches(0.26)
    oh = Inches(0.4)
    theme.textbox(slide, band_x, row_y, Inches(2.0), oh,
                  {"text": "他のプレイヤー", "size": 13, "bold": True,
                   "color": theme.MUTED, "font": theme.FONT_JP_B},
                  anchor=MSO_ANCHOR.MIDDLE)
    others = ["GitHub Copilot", "Cursor", "Devin", "Windsurf", "Warp"]
    ox = band_x + Inches(1.95)
    for label in others:
        w = Inches(0.52 + 0.105 * len(label))
        theme.chip(slide, ox, row_y, w, oh, label, fill=theme.CARD,
                   color=theme.INK_SOFT, size=12, radius=0.3, line=theme.LINE)
        ox += w + Inches(0.16)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s04_landscape.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
