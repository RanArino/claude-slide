"""s09 — CLAUDE CODE: 新コマンド & 機能ハイライト (feature card grid)."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CLAUDE CODE — COMMANDS", "新コマンド & 機能ハイライト",
                 accent=theme.ANTHROPIC, page=9, total=17)

    # Each entry: (name, mono?, description)
    features = [
        ("/cd", True, "プロンプトキャッシュを壊さず\n作業ディレクトリ移動"),
        ("--safe-mode", True, "全カスタマイズ無効で起動\n（トラブルシュート）"),
        ("/code-review", True, "正しさのバグを報告"),
        ("/ultrareview", True,
         "クラウド上でバグハント艦隊が走り\n結果がCLI/Desktopへ"),
        ("/usage", True,
         "プラン上限を skill / subagent /\nplugin / MCP 別に内訳表示"),
        ("/goal", True, "完了条件までターンをまたいで\n作業を継続"),
        ("Artifacts", False,
         "セッション作業をライブ共有Web化\n（PR / インシデント / ダッシュボード）"),
        ("Computer use", False,
         "CLIからネイティブアプリ操作し\nUI検証（研究プレビュー）"),
        ("Monitor", False, "バックグラウンドイベントを\n会話にストリーム"),
        ("Windows強化", False,
         "Git for Windows 不要、Bash無ければ\nPowerShell をシェルに"),
    ]

    # ---- 5 x 2 grid ----------------------------------------------------
    cols = 5
    rows = 2
    grid_x = Inches(0.6)
    grid_y = Inches(1.82)
    grid_w = Inches(12.13)
    col_gap = Inches(0.2)
    row_gap = Inches(0.26)
    cw = (grid_w - col_gap * (cols - 1)) / cols
    grid_h = Inches(4.55)
    ch = (grid_h - row_gap * (rows - 1)) / rows

    for idx, (name, mono, desc) in enumerate(features):
        r = idx // cols
        c = idx % cols
        x = grid_x + c * (cw + col_gap)
        y = grid_y + r * (ch + row_gap)

        theme.card(slide, x, y, cw, ch, fill=theme.CARD, line=theme.LINE,
                   radius=0.06, line_w=1.0)
        # top accent bar
        theme.rect(slide, x, y, cw, Inches(0.09), fill=theme.ANTHROPIC,
                   line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)

        name_font = theme.FONT_MONO if mono else theme.FONT_JP_B
        name_size = 15 if len(name) <= 11 else 13
        # command / feature name
        theme.textbox(slide, x + Inches(0.2), y + Inches(0.26),
                      cw - Inches(0.4), Inches(0.5),
                      {"text": name, "size": name_size, "bold": True,
                       "color": theme.ANTHROPIC_D, "font": name_font},
                      anchor=MSO_ANCHOR.MIDDLE)
        # hairline divider
        theme.rect(slide, x + Inches(0.2), y + Inches(0.82),
                   cw - Inches(0.4), Pt(1.0), fill=theme.LINE, line=None,
                   shape=MSO_SHAPE.RECTANGLE, radius=0)
        # description
        theme.textbox(slide, x + Inches(0.2), y + Inches(0.96),
                      cw - Inches(0.4), ch - Inches(1.12),
                      {"text": desc, "size": 11.5, "bold": False,
                       "color": theme.INK_SOFT, "font": theme.FONT_JP},
                      line_spacing=1.12, anchor=MSO_ANCHOR.TOP)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s09_cc_commands.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
