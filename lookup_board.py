"""Local-only lookup of Codex moodboard CSV exports. No network or image generation."""
import argparse
import csv
import re
from pathlib import Path

def lookup(path, query):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    q = query.strip().casefold()
    if not q:
        raise ValueError("请填写角色名或编号")
    for row in rows:
        match = re.fullmatch(r"--p m([0-9]+)", row["P值"])
        if not match or row["情绪板链接"] != "https://www.midjourney.com/moodboards/" + match[1]:
            raise ValueError("板码和链接不一致，请从 Midjourney 重新核验")
    exact = [row for row in rows if row["编号"].casefold() == q]
    return exact or [
        row for row in rows
        if q in " ".join(row.get(key, "") for key in ("作品", "名称", "别名", "类型")).casefold()
    ]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="查本地角色板、综合板和精研板")
    parser.add_argument("query", help="角色名、作品、板编号或别名")
    parser.add_argument("--index", type=Path, default=Path("Codex/人物风格库/Codex_人物图谱/P值目录.csv"))
    args = parser.parse_args()
    try:
        found = lookup(args.index, args.query)
    except (KeyError, OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    if not found:
        parser.exit(1, "无匹配项，请检查编号或别名。\n")
    for row in found:
        print(" · ".join(row.get(key, "") for key in
            ("编号", "作品", "名称", "类型", "在册", "备注", "P值", "情绪板链接")))

