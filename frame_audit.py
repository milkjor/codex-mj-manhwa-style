"""Prepare or inspect a private one-work ledger. Standard library, no network."""
import argparse
import csv
import hashlib
from collections import defaultdict
from pathlib import Path

from lookup_board import audit as board_audit


TABLES = {
    "逐话": "话号 标题 类型 应有页 已核页 场景与取舍 复查结论",
    "人物": "人物编号 姓名或称谓 别名 出场与身份依据 眼型发型穿搭 阶段与性格",
    "画格": "画格ID 话号 页段 原框 人物编号 场景ID 景别 姿势与造型 光源和画法 用途 裁图路径",
    "画风": "观察项 同人不同场 不同人同光 跨话复现 反例 结论 固定词",
    "P值目录": "编号 作品 名称 别名 类型 在册 有效画格 备注 P值 网页复制原文 情绪板链接 核对日期",
    "实测": "轮次 盲号 场景 方案 模型 内容词 画风词 画幅 种子 s 板ID 任务版本码 任务链接 评审 皮肤 光影 色块 伪厚涂 问题与改单项",
}


def initialize(root):
    root.mkdir(parents=True, exist_ok=True)
    for table, fields in TABLES.items():
        path = root / (table + ".csv")
        if path.exists():
            continue
        with path.open("x", newline="", encoding="utf-8-sig") as out:
            csv.writer(out).writerow(fields.split())
        print("已建立", path)


def records(root, table):
    with (root / (table + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not set(TABLES[table].split()).issubset(reader.fieldnames or ()):
            raise ValueError(table + " 表头不全，请对照新建的模板")
        for row in reader:
            if None in row:
                raise ValueError(f"{table} 第 {reader.line_num} 行列数异常")
            if any((v or "").strip() for v in row.values()):
                yield reader.line_num, {k: (v or "").strip() for k, v in row.items()}


def image_header(src):
    h = src.read(32)
    src.seek(0)
    return (
        h.startswith((b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n", b"GIF87a", b"GIF89a", b"BM"))
        or (h.startswith(b"RIFF") and h[8:12] == b"WEBP")
        or (h[4:8] == b"ftyp" and h[8:12] in (b"avif", b"heic", b"mif1"))
        or h.startswith((b"II*\x00", b"MM\x00*"))
    )


def inspect(root, online=False):
    issues, chapters, people = [], {}, {}
    seen, held, selected = set(), set(), set()
    held_scenes, train_scenes = set(), set()
    files, tests, pending = {}, {}, []
    used, full, by_chapter = (defaultdict(set) for _ in range(3))
    for n, r in records(root, "逐话"):
        ch = r["话号"]
        if not ch or ch in chapters:
            issues.append(f"逐话第 {n} 行缺话号或话号重复")
            continue
        chapters[ch] = r
        if r["类型"] not in {"正文", "后记", "公告", "封面"}:
            issues.append(ch + " 类型待核")
        if not r["应有页"].isdecimal() or int(r["应有页"]) < 1 or not r["已核页"].isdecimal() or int(r["已核页"]) != int(r["应有页"]):
            issues.append(ch + " 页数未核齐")
        if not r["场景与取舍"]:
            issues.append(ch + " 缺场景记录")
    if not chapters:
        issues.append("尚无目录，请导入全书话号")
    for n, r in records(root, "人物"):
        who = r["人物编号"]
        if not who or who in people or not r["姓名或称谓"] or not r["出场与身份依据"]:
            issues.append(f"人物第 {n} 行编号重复或缺身份依据")
            continue
        people[who] = r["姓名或称谓"]
    for n, r in records(root, "画格"):
        k, ch, who, scene, mode = (r[x] for x in ("画格ID", "话号", "人物编号", "场景ID", "用途"))
        if not k or ch not in chapters or not r["页段"] or mode not in {"入选", "留测", "待核", "排除"}:
            issues.append(f"画格第 {n} 行缺出处或用途无效")
            continue
        if mode in {"排除", "待核"}:
            if mode == "待核":
                issues.append(f"{k} 待核，不计入板")
            continue
        if not scene or who not in people or r["景别"] not in {"全身", "七分身", "半身", "特写"}:
            issues.append(f"{k} 待核人物、场景或景别")
            continue
        if not r["裁图路径"] or not (root / r["裁图路径"]).is_file():
            issues.append(f"{k} 找不到裁图")
            continue
        with (root / r["裁图路径"]).open("rb") as src:
            if not image_header(src):
                issues.append(f"{k} 图像文件头异常或格式未识别，请核实原图")
                continue
            digest = hashlib.sha256(src.read()).digest()
        if mode == "留测":
            if digest in tests or k in held:
                issues.append(k + " 留测重复")
                continue
            tests[digest] = k
            held.add(k)
            held_scenes.add(scene)
            continue
        if k in seen or digest in files:
            issues.append(f"{k} 重复入选，请只保留一份最大有效取景")
            continue
        files[digest] = k
        seen.add(k)
        pending.append((who, k, ch, scene, digest, r["景别"]))
        train_scenes.add(scene)
    for digest in tests.keys() & files.keys():
        if files[digest] != tests[digest]:
            issues.append(files[digest] + " 与留测文件字节相同")
    for k in sorted(held & seen):
        issues.append(k + " 同一画格同时入选与留测")
    for scene in sorted(held_scenes & train_scenes):
        issues.append(scene + " 同一场景同时入选与留测")
    for who, k, ch, scene, digest, shot in pending:
        if k in held or scene in held_scenes or digest in tests:
            continue
        selected.add(who)
        used[who].add(k)
        by_chapter[ch].add(k)
        if shot == "全身":
            full[who].add(k)
    if not selected:
        issues.append("没有入选画格，不能送审")
    if not held:
        print("提示　尚未留测，无法独立验证新场景")
    body = [ch for ch, r in chapters.items() if r["类型"] in {"正文", "后记"}]
    if not body:
        issues.append("缺少正文或后记目录")
    for ch in body:
        if not by_chapter[ch] and not chapters[ch]["复查结论"]:
            issues.append(ch + " 零入选且未记录复查结论")
    print(f"正文及后记 {len(body)} 项，含入选画格 {sum(bool(by_chapter[ch]) for ch in body)} 项，留测 {len(held)} 格")
    eligible = {who for who in selected if len(used[who]) >= 4}
    if online:
        ids, codes, roles = set(), set(), set()
        for r, problem in board_audit(root / "P值目录.csv"):
            who = r["编号"]
            if not who or who in ids or r["P值"] in codes or not r.get("网页复制原文") or not r.get("核对日期"):
                issues.append(who + " 请检查编号、重复板码、复制原文及日期")
            ids.add(who)
            codes.add(r["P值"])
            if problem:
                issues.append(who + " " + problem)
            count, distinct = r.get("在册") or "", r.get("有效画格") or ""
            if not count.isdecimal() or int(count) < 1:
                issues.append(who + " 在册必须大于零")
            elif distinct and (not distinct.isdecimal() or not 0 < int(distinct) <= int(count)):
                issues.append(who + " 有效画格必须大于零且不超过在册")
            if not r.get("作品") or not r.get("名称"):
                issues.append(who + " 缺作品或板名")
            if r["类型"] == "角色板":
                if r.get("名称") != people.get(who):
                    issues.append(who + " 请核对板名与人物表的姓名或称谓")
                roles.add(who)
                if who not in eligible or r.get("有效画格") != str(len(used[who])):
                    issues.append(who + " 角色板与本地入选格数不一致")
            elif r["类型"] not in {"综合板", "精研板"}:
                issues.append(who + " 未知板类型")
        for who in sorted(eligible - roles):
            print(who + " 有四格以上但尚未登记正式人物板，请注明取舍")
        if not ids:
            issues.append("尚未登记线上板")
    for who, name in people.items():
        status = "可送审" if who in eligible else "本地暂存"
        if issues and who in eligible:
            status = "请先解决复查项"
        print(f"{who} {name}　{len(used[who])} 格，全身 {len(full[who])} 格　{status}")
    for issue in issues:
        print("复查　" + issue)
    print(f"需复查 {len(issues)} 项。仅检查填写的本地记录，不证明看全原页、图像合格或上传成功。")
    return int(bool(issues))


def main():
    parser = argparse.ArgumentParser(description="Codex 版 · 新作提炼台账")
    parser.add_argument("directory", type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--init", action="store_true", help="仅创建缺少的空白模板")
    modes.add_argument("--online-records", action="store_true", help="同时核对本地登记的板码与格数，不联网")
    args = parser.parse_args()
    try:
        if args.init:
            initialize(args.directory)
            return 0
        return inspect(args.directory, args.online_records)
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
