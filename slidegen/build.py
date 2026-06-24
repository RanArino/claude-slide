"""Orchestrator: assembles the full deck from per-slide builder modules.

Each module in slides/ exposes one or more `build(prs)` functions registered
in SLIDE_BUILDERS below, in final slide order. Run:

    venv/bin/python slidegen/build.py

Output: ai-agent-tech-news-2026-06.pptx in the repo root.
"""

import os
import sys
import importlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import theme  # noqa: E402

# (module_name, function_name) in final slide order.
SLIDE_BUILDERS = [
    ("slides.s01_title",        "build"),
    ("slides.s02_agenda",       "build"),
    ("slides.s03_summary",      "build"),
    ("slides.s04_landscape",    "build"),
    ("slides.s05_cc_models",    "build"),
    ("slides.s06_cc_subagents", "build"),
    ("slides.s07_cc_automode",  "build"),
    ("slides.s08_cc_plugins",   "build"),
    ("slides.s09_cc_commands",  "build"),
    ("slides.s10_codex_dir",    "build"),
    ("slides.s11_codex_compute","build"),
    ("slides.s12_codex_plugins","build"),
    ("slides.s13_codex_log",    "build"),
    ("slides.s14_benchmark",    "build"),
    ("slides.s15_industry",     "build"),
    ("slides.s16_trends",       "build"),
    ("slides.s17_sources",      "build"),
]


def main():
    prs = theme.new_presentation()
    built = 0
    for mod_name, fn_name in SLIDE_BUILDERS:
        try:
            mod = importlib.import_module(mod_name)
            importlib.reload(mod)
            getattr(mod, fn_name)(prs)
            built += 1
        except Exception as e:
            print(f"[WARN] {mod_name}.{fn_name} failed: {e}", file=sys.stderr)
            raise
    out = os.path.join(ROOT, "ai-agent-tech-news-2026-06.pptx")
    prs.save(out)
    print(f"Built {built} builder(s) -> {len(prs.slides.__iter__.__self__._sldIdLst)} slides")
    print(f"Saved: {out}")


if __name__ == "__main__":
    main()
