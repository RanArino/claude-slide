"""s13 — Codex: 直近チェンジログ（2026年6月）— vertical timeline of 4 releases."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import theme  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR  # noqa: E402


def build(prs):
    slide = theme.add_slide(prs, bg=theme.PAPER)
    theme.header(slide, "CODEX — CHANGELOG", "直近のチェンジログ（2026年6月）",
                 accent=theme.OPENAI, page=13, total=17)

    # ------------------------------------------------------------------
    # Vertical timeline geometry
    # ------------------------------------------------------------------
    spine_x = Inches(1.35)           # vertical spine center
    top_y = Inches(1.78)
    row_h = Inches(1.0)
    n = 4
    spine_top = top_y + Inches(0.18)
    spine_bot = top_y + row_h * n - Inches(0.18)
    # spine
    theme.rect(slide, spine_x - Pt(1.4), spine_top, Pt(2.8),
               spine_bot - spine_top, fill=theme.OPENAI_L, line=None,
               shape=MSO_SHAPE.RECTANGLE, radius=0)

    dot_x = Inches(0.62)             # left column: date+dot
    date_w = Inches(1.55)
    card_x = Inches(1.62)
    card_w = Inches(11.11)           # to right margin 12.73
    card_h = Inches(0.86)
    card_gap = row_h - card_h        # 0.14

    # release entries: (date, version_runs, body_runs)
    releases = [
        ("2026-06-22",
         [{"text": "CLI ", "color": theme.OPENAI_D, "font": theme.FONT_JP_B},
          {"text": "0.142.0", "color": theme.OPENAI_D, "font": theme.FONT_MONO}],
         [[{"text": "トークン予算トラッキング設定化／リモートプラグイン "},
           {"text": "Curated・Workspace", "font": theme.FONT_JP_B,
            "color": theme.INK},
           {"text": " 整理／"},
           {"text": "UTC", "font": theme.FONT_MONO, "color": theme.INK},
           {"text": " 対応スケジュール通知"}],
          [{"text": "承認URL限定の "},
           {"text": "indexed web-search", "font": theme.FONT_MONO,
            "color": theme.INK},
           {"text": " モード／スレッド・ターン単位のマルチエージェント委譲制御"}]]),
        ("2026-06-18",
         [{"text": "CLI ", "color": theme.OPENAI_D, "font": theme.FONT_JP_B},
          {"text": "0.141.0", "color": theme.OPENAI_D, "font": theme.FONT_MONO}],
         [[{"text": "暗号化リモート実行の "},
           {"text": "Noise relay", "font": theme.FONT_JP_B, "color": theme.INK},
           {"text": " チャネル／クロスプラットフォーム作業ディレクトリ保持"}],
          [{"text": "executor プラグインからの "},
           {"text": "stdio MCP", "font": theme.FONT_MONO, "color": theme.INK},
           {"text": "／"},
           {"text": "app-server", "font": theme.FONT_MONO, "color": theme.INK},
           {"text": " のスレッド一覧・レート制限リセット"}]]),
        ("2026-06-18",
         [{"text": "App ", "color": theme.OPENAI_D, "font": theme.FONT_JP_B},
          {"text": "26.616", "color": theme.OPENAI_D, "font": theme.FONT_MONO}],
         [[{"text": "macOS向け "},
           {"text": "Record & Replay", "font": theme.FONT_JP_B,
            "color": theme.INK},
           {"text": "／ローカル⇄リモートのスレッドハンドオフ"}],
          [{"text": "一括自動化アクション／"},
           {"text": "Browser Use", "font": theme.FONT_JP_B, "color": theme.INK},
           {"text": " 可視タブ・ルーティング維持"}]]),
        ("2026-06-15",
         [{"text": "ChatGPT iOS ", "color": theme.OPENAI_D,
           "font": theme.FONT_JP_B},
          {"text": "1.2026.160", "color": theme.OPENAI_D,
           "font": theme.FONT_MONO}],
         [[{"text": "ワークスペースのファイルブラウザ／ディレクトリピッカー／"},
           {"text": "diff", "font": theme.FONT_MONO, "color": theme.INK},
           {"text": " 展開"}],
          [{"text": "MCP承認／Codexメッセージの "},
           {"text": "LaTeX", "font": theme.FONT_MONO, "color": theme.INK},
           {"text": " レンダリング"}]]),
    ]

    for i, (date, ver_runs, body_lines) in enumerate(releases):
        ry = top_y + i * row_h
        cy = ry + (row_h - card_h) // 2
        ddot_y = cy + card_h // 2

        # date dot on the spine
        dot_d = Inches(0.26)
        theme.icon(slide, spine_x - dot_d // 2, ddot_y - dot_d // 2, dot_d,
                   shape=MSO_SHAPE.OVAL, fill=theme.OPENAI, line=theme.PAPER)
        # date label (left)
        theme.textbox(slide, dot_x, cy + Inches(0.06), date_w, Inches(0.4),
                      {"text": date, "size": 11, "bold": True,
                       "color": theme.OPENAI_D, "font": theme.FONT_MONO},
                      anchor=MSO_ANCHOR.MIDDLE)

        # connector from spine into card
        theme.arrow(slide, spine_x + dot_d // 2, ddot_y,
                    card_x - Inches(0.02), ddot_y,
                    color=theme.OPENAI, w=1.6, end=None)

        # entry card
        theme.card(slide, card_x, cy, card_w, card_h, fill=theme.CARD,
                   line=theme.LINE, radius=0.06)
        theme.rect(slide, card_x, cy, Inches(0.09), card_h, fill=theme.OPENAI,
                   line=None, shape=MSO_SHAPE.RECTANGLE, radius=0)
        # version chip
        ver_text = "".join(r["text"] for r in ver_runs)
        chip_w = Inches(0.12 + 0.085 * len(ver_text))
        if chip_w < Inches(1.4):
            chip_w = Inches(1.4)
        theme.chip(slide, card_x + Inches(0.22), cy + Inches(0.16),
                   chip_w, Inches(0.34),
                   ver_text, fill=theme.OPENAI_L, color=theme.OPENAI_D,
                   size=11, radius=0.4)
        # body: 2 short lines, runs for mono terms
        body_x = card_x + Inches(0.22) + chip_w + Inches(0.2)
        body_w = card_x + card_w - body_x - Inches(0.18)
        lines = []
        for bl in body_lines:
            runs = [dict(r, size=10.5,
                         color=r.get("color", theme.INK_SOFT),
                         font=r.get("font", theme.FONT_JP),
                         bold=r.get("bold", False)) for r in bl]
            lines.append({"runs": runs, "space_after": 2})
        theme.textbox(slide, body_x, cy + Inches(0.1), body_w,
                      card_h - Inches(0.18), lines,
                      anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)

    # ------------------------------------------------------------------
    # Security chip (bottom)
    # ------------------------------------------------------------------
    sec_y = Inches(6.02)
    sec_h = Inches(0.62)
    theme.card(slide, Inches(0.6), sec_y, Inches(12.13), sec_h,
               fill=theme.OPENAI_L, line=theme.OPENAI, radius=0.1, line_w=1.3)
    theme.icon(slide, Inches(0.84), sec_y + Inches(0.13), Inches(0.36),
               shape=MSO_SHAPE.OVAL, fill=theme.OPENAI, glyph="🔒",
               glyph_color=theme.CARD, glyph_size=13)
    theme.chip(slide, Inches(1.34), sec_y + Inches(0.14), Inches(1.5),
               Inches(0.34), "SECURITY", fill=theme.OPENAI_D,
               color=theme.CARD, size=10, radius=0.4)
    theme.textbox(slide, Inches(3.0), sec_y, Inches(9.5), sec_h,
                  {"runs": [
                      {"text": "Noise protocol", "size": 11.5, "bold": True,
                       "color": theme.OPENAI_D, "font": theme.FONT_MONO},
                      {"text": " による E2E 暗号化リモート接続", "size": 11.5,
                       "bold": True, "color": theme.INK,
                       "font": theme.FONT_JP_B}]},
                  anchor=MSO_ANCHOR.MIDDLE)

    theme.footer(slide)


if __name__ == "__main__":
    prs = theme.new_presentation()
    build(prs)
    out = "/tmp/s13_codex_log.pptx"
    prs.save(out)
    print(f"OK saved {out} with {len(prs.slides._sldIdLst)} slide(s)")
