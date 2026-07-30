import argparse
import shutil
import sys
from pathlib import Path

from utils import ROOT_DIR, LAYERS, VALID_STATUSES, VOMIT_SUBDIRS, load_tags, find_md_files, parse_frontmatter, get_first_tag

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def resolve_target_path(file_path: Path, status: str, first_tag: str | None, mode: str) -> Path | None:
    current_layer_dir = file_path.parent
    layer_key = None
    for key, val in LAYERS.items():
        if current_layer_dir == ROOT_DIR / val or current_layer_dir.name == val:
            layer_key = key
            break

    if mode == "organize":
        # 只整理 1-消化 和 2-大便
        if layer_key not in ("消化", "大便"):
            return None
        if not first_tag:
            return None
        return ROOT_DIR / LAYERS[layer_key] / first_tag / file_path.name

    # full 模式：按 status 完全归类
    if status not in VALID_STATUSES:
        return None

    base_dir = ROOT_DIR / LAYERS[status]
    if status == "摄取":
        return base_dir / file_path.name
    if status in ("呕吐", "呕吐物", "反刍"):
        subdir = VOMIT_SUBDIRS[status]
        return base_dir / subdir / file_path.name

    if not first_tag:
        return None
    return base_dir / first_tag / file_path.name


def main():
    parser = argparse.ArgumentParser(description="按 tag 和 status 自动归类笔记")
    parser.add_argument("--organize", action="store_true", help="仅整理现有层级（1-消化、2-大便）")
    parser.add_argument("--full", action="store_true", help="按 status 完全归类")
    parser.add_argument("--apply", action="store_true", help="真正执行移动（默认仅 dry-run）")
    args = parser.parse_args()

    if not (args.organize or args.full):
        parser.error("请选择模式：--organize 或 --full")
    if args.organize and args.full:
        parser.error("--organize 和 --full 不能同时使用")

    allowed_tags = load_tags()
    mode = "organize" if args.organize else "full"
    moves = []
    skipped = []

    for file_path in find_md_files():
        rel_path = file_path.relative_to(ROOT_DIR)
        data, _, _ = parse_frontmatter(file_path)

        if data is None:
            skipped.append(f"{rel_path}: 无法解析 frontmatter")
            continue

        status = data.get("status")
        if not status or status not in VALID_STATUSES:
            skipped.append(f"{rel_path}: 缺少或非法 status")
            continue

        first_tag = get_first_tag(data)
        if status in ("消化", "大便") and not first_tag:
            skipped.append(f"{rel_path}: 消化/大便 层需要非空 tags")
            continue

        if first_tag and first_tag not in allowed_tags:
            skipped.append(f"{rel_path}: 第一个标签 '{first_tag}' 不在白名单中")
            continue

        target = resolve_target_path(file_path, status, first_tag, mode)
        if target is None:
            continue

        target_rel = target.relative_to(ROOT_DIR)
        if target == file_path:
            continue

        if target.exists():
            skipped.append(f"{rel_path}: 目标位置已存在文件 {target_rel}")
            continue

        moves.append((file_path, target))

    # 输出报告
    print("=" * 50)
    print(f"归类模式：{'仅整理现有层级' if mode == 'organize' else '按 status 完全归类'}")
    print(f"执行方式：{'真实移动' if args.apply else 'dry-run（预览）'}")
    print("=" * 50)

    if moves:
        print(f"\n将移动 {len(moves)} 个文件：")
        for src, dst in moves:
            print(f"  {src.relative_to(ROOT_DIR)} -> {dst.relative_to(ROOT_DIR)}")
    else:
        print("\n无需移动任何文件。")

    if skipped:
        print(f"\n跳过 {len(skipped)} 个文件：")
        for item in skipped:
            print(f"  - {item}")

    if args.apply and moves:
        for src, dst in moves:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
        print(f"\n已完成 {len(moves)} 个文件的移动。")
    elif moves:
        print("\n这是 dry-run，未真正移动。如需执行请加上 --apply。")

    return 0


if __name__ == "__main__":
    sys.exit(main())
