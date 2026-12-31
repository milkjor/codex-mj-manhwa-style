"""Read a private Codex board index locally. Never uploads or deletes anything."""
import argparse
import csv
import re
from pathlib import Path


def check(row):
    match = re.fullmatch(r"--p m([0-9]+)", row.get("P值", "").strip())
    if not match or row.get("情绪板链接") != "https://www.midjourney.com/moodboards/" + match[1]:
        return "板码与链接不一致"
    raw = row.get("网页复制原文", "").strip()
    if raw and raw not in (row["P值"], "--profile m" + match[1]):
        return "网页原文与板码不一致"
    if row.get("类型", "").strip() not in ("综合板", "精研板"):
        try:
            count = int(row["在册"])
            frames = int(row.get("有效画格", count))
        except (KeyError, ValueError, TypeError):
            return "在册或有效画格缺失"
        if min(count, frames) < 4:
            return "不足四张，回查原页或暂存本地"
        if frames > count:
            return "有效画格超过在册数"
    return ""


def audit(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not {"编号", "类型", "在册", "P值", "情绪板链接"}.issubset(reader.fieldnames or ()):
            raise ValueError("请检查目录表头")
        for row in reader:
            yield row, check(row)


def lookup(path, query):
    q = query.strip().casefold()
    if not q:
        raise ValueError("请填写角色名或编号")
    rows = [row for row, issue in audit(path) if not issue]
    return [r for r in rows if r["编号"].casefold() == q] or [
        r for r in rows if q in " ".join(
            r.get(key, "") for key in ("作品", "名称", "别名", "类型")
        ).casefold()
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="查本地情绪板或核对四张门槛与板码")
    parser.add_argument("query", nargs="?", help="角色名、作品、板编号或别名")
    parser.add_argument("--audit", action="store_true")
    parser.add_argument("--index", type=Path, default=Path("Codex/人物风格库/Codex_人物图谱/P值目录.csv"))
    args = parser.parse_args()
    try:
        if args.audit:
            rows = list(audit(args.index))
            if not rows:
                parser.error("目录为空")
            issues = [(r["编号"], msg) for r, msg in rows if msg]
            for key, detail in issues:
                print(key, detail)
            print(f"共 {len(rows)} 块板，需复查 {len(issues)} 块。仅核对本地记录。")
            if "有效画格" not in rows[0][0]:
                print("未提供有效画格，数量仅按在册检查。")
            raise SystemExit(int(bool(issues)))
        found = lookup(args.index, args.query or "")
    except (KeyError, OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    if not found:
        parser.exit(1, "无达标匹配项，可运行 --audit 检查。\n")
    for row in found:
        print(" · ".join(row.get(key, "") for key in
            ("编号", "作品", "名称", "类型", "在册", "备注", "P值", "情绪板链接")))
