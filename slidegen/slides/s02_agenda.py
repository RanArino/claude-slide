"""s02 — Agenda / 目次 slide."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import MSO_ANCHOR  # noqa: E402


AGENDA = [
    ("01", "エグゼクティブサマリー / 全体像",
     "2026年の潮流と本デッキの読み方", theme.ACCENT),
    ("02", "Claude Code:モデル・サブエージェント",
     "Auto Mode と委譲ワークフロー", theme.ANTHROPIC),
    ("03", "Claude Code:プラグイン / MCP",
     "新コマンドと拡張エコシステム", theme.ANTHROPIC),
    ("04", "OpenAI Codex:方向性・Computer Use",
     "製品ロードマップと操作自動化", theme.OPENAI),
    ("05", "OpenAI Codex:プラグイン / MCP",
     "チェンジログと連携の最新動向", theme.OPENAI),
    ("06", "ベンチマーク・業界動向",
     "市場規模・投資・トレンド総括", theme.GOLD),
]


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "AGENDA", "本日の構成", accent=theme.SLATE,
                 page=2, total=17)

    # 2-column x 3-row grid of cards.
    left = Inches(0.6)
    top = Inches(1.85)
    col_w = Inches(5.96)
    gap_x = Inches(0.21)
    card_h = Inches(1.42)
    gap_y = Inches(0.27)

    for idx, (num, title, desc, accent) in enumerate(AGENDA):
        col = idx % 2
        row = idx // 2
        x = left + col * (col_w + gap_x)
        y = top + row * (card_h + gap_y)

        theme.card(slide, x, y, col_w, card_h, fill=theme.CARD,
                   line=theme.LINE, radius=0.05)
        # accent spine on the left edge of the card
        theme.rect(slide, x, y, Inches(0.1), card_h, fill=accent, line=None,
                   shape=MSO_SHAPE.RECTANGLE, radius=0)

        # number circle
        circ = Inches(0.78)
        cx = x + Inches(0.34)
        cy = int(y + (card_h - circ) // 2)
        theme.icon(slide, cx, cy, circ, shape=MSO_SHAPE.OVAL, fill=accent,
                   glyph=num, glyph_color=theme.CARD, glyph_size=22)

        # text block
        tx = cx + circ + Inches(0.34)
        tw = x + col_w - tx - Inches(0.28)
        theme.textbox(slide, tx, y + Inches(0.28), tw, Inches(0.95),
                      [{"text": title, "size": 16, "bold": True,
                        "color": theme.INK, "font": theme.FONT_JP_B,
                        "space_after": 4},
                       {"text": desc, "size": 12, "bold": False,
                        "color": theme.MUTED, "font": theme.FONT_JP}],
                      line_spacing=1.05, anchor=MSO_ANCHOR.TOP)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s02_agenda.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
