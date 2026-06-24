"""s16 — KEY TAKEAWAYS: 技術トレンドの要点 (6 numbered takeaway cards)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


# (number, accent, title, muted detail line)
# accent color-coded: Claude-related = ANTHROPIC, Codex-related = OPENAI,
# neutral / both = ACCENT.
TAKEAWAYS = [
    ("1", theme.ACCENT, "委譲モデルへの移行",
     "補完でなく Issue / テスト / マイグレーション / リファクタ単位の委譲が主流に。"),
    ("2", theme.ANTHROPIC, "並列マルチエージェント",
     "Claude の Dynamic Workflows（数百並列）、Codex のマルチエージェント委譲制御。"),
    ("3", theme.ACCENT, "コンピュータ操作の標準化",
     "両ツールとも GUI 操作でループを閉じる Computer Use を備える。"),
    ("4", theme.OPENAI, "安全レイヤの成熟",
     "Auto mode / hard deny（Claude）、Noise暗号化・承認URL限定web-search（Codex）。"),
    ("5", theme.ANTHROPIC, "プラグイン + MCP が中心",
     "skills / subagents / hooks / MCP をバンドル配布する形が定着。"),
    ("6", theme.ACCENT, "課金モデルの変化",
     "クレジット課金（Copilot）、fast mode の MTok 課金（Claude）など従量化が進む。"),
]


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "KEY TAKEAWAYS", "技術トレンドの要点",
                 accent=theme.ACCENT, page=16, total=17)

    # 2 columns x 3 rows grid of takeaway cards.
    left = Inches(0.6)
    top = Inches(1.82)
    col_w = Inches(5.96)
    gap_x = Inches(0.21)
    card_h = Inches(1.5)
    gap_y = Inches(0.24)

    for idx, (num, accent, title, detail) in enumerate(TAKEAWAYS):
        col = idx % 2
        row = idx // 2
        x = left + col * (col_w + gap_x)
        y = top + row * (card_h + gap_y)

        theme.card(slide, x, y, col_w, card_h, fill=theme.CARD,
                   line=theme.LINE, radius=0.05)
        # accent spine on the left edge of the card
        theme.rect(slide, x, y, Inches(0.1), card_h, fill=accent, line=None,
                   shape=MSO_SHAPE.RECTANGLE, radius=0)

        # number badge (circle)
        circ = Inches(0.7)
        bx = x + Inches(0.34)
        by = y + (card_h - circ) / 2
        theme.icon(slide, bx, by, circ, shape=MSO_SHAPE.OVAL, fill=accent,
                   glyph=num, glyph_color=theme.CARD, glyph_size=24)

        # title + muted detail line
        tx = bx + circ + Inches(0.34)
        tw = x + col_w - tx - Inches(0.28)
        theme.textbox(slide, tx, y + Inches(0.26), tw, card_h - Inches(0.5),
                      [{"text": title, "size": 16.5, "bold": True,
                        "color": theme.INK, "font": theme.FONT_JP_B,
                        "space_after": 5},
                       {"text": detail, "size": 11.5, "bold": False,
                        "color": theme.MUTED, "font": theme.FONT_JP}],
                      line_spacing=1.1, anchor=MSO_ANCHOR.MIDDLE)

    # ---- legend / color key (bottom) ----------------------------------
    theme.legend(slide, Inches(0.62), Inches(6.88),
                 [("Claude", theme.ANTHROPIC),
                  ("Codex", theme.OPENAI),
                  ("共通 / 業界", theme.ACCENT)])


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s16_trends.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
