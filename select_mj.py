"""Select a permitted Midjourney version without submitting a generation job."""

import argparse
import json
import subprocess
import sys


def choose(versions):
    available = {v.strip().lower() for v in versions if isinstance(v, str)}
    return next((v for v in ("v9", "v8.2") if v in available), None)


def updream_versions():
    result = subprocess.run(
        ["updream", "model", "get", "midjourney", "--type", "image"],
        capture_output=True, check=True, timeout=30,
    )
    payload = json.loads(result.stdout)
    if payload.get("ok") is not True:
        raise ValueError("model query failed")
    model = payload["data"]["model"]
    versions = model["mj_versions"]
    visible = model.get("mj_version_display_modes") or {}
    if not isinstance(versions, list) or not isinstance(visible, dict):
        raise ValueError("unexpected model catalog")
    return [v for v in versions if isinstance(v, str) and visible.get(v, True) is True]


def main():
    parser = argparse.ArgumentParser(description="选择 V9，只有 V9 不可用时才选 V8.2。")
    parser.add_argument("--updream", action="store_true", help="只读查询 Updream 的模型目录")
    parser.add_argument("versions", nargs="*", help="已确认可用的版本标识，如 v8.2 v9")
    args = parser.parse_args()
    if args.updream == bool(args.versions):
        parser.error("请提供可用版本列表或使用 --updream，二选一。")
    try:
        selected = choose(updream_versions() if args.updream else args.versions)
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError, AttributeError):
        print("无法确认模型列表，请检查 Updream CLI、登录状态和连接。", file=sys.stderr)
        return 2
    if not selected:
        print("V9 和 V8.2 均不可用，请暂停提交。", file=sys.stderr)
        return 1
    print(selected)
    return 0


if __name__ == "__main__":
    sys.exit(main())
