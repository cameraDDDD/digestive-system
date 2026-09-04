import shutil
import sys
from pathlib import Path

from utils import (
    ROOT_DIR, NOTES_DIR, LAYERS, VALID_STATUSES,
    load_tags, find_md_files, parse_frontmatter, get_first_tag,
)

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def resolve_target_path(file_path: Path, status: str, first_tag: str | None) -> Path | None:
    if status not in VALID_STATUSES:
        return None

    base_dir = NOTES_DIR / LAYERS[status]
    if status == "摄取" or status == "呕吐":
        return base_dir / file_path.name

    if not first_tag:
        return None
    return base_dir / first_tag / file_path.name


def main():
    allowed_tags = load_tags()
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

        target = resolve_target_path(file_path, status, first_tag)
        if target is None:
            continue

        if target == file_path:
            continue

        target_rel = target.relative_to(ROOT_DIR)
        if target.exists():
            skipped.append(f"{rel_path}: 目标位置已存在文件 {target_rel}")
            continue

        moves.append((file_path, target))

    if moves:
        for src, dst in moves:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))

    # 输出报告
    print("=" * 50)
    print("归类结果")
    print("=" * 50)

    if moves:
        print(f"\n已移动 {len(moves)} 个文件：")
        for src, dst in moves:
            print(f"  {src.relative_to(ROOT_DIR)} -> {dst.relative_to(ROOT_DIR)}")
    else:
        print("\n无需移动任何文件。")

    if skipped:
        print(f"\n跳过 {len(skipped)} 个文件：")
        for item in skipped:
            print(f"  - {item}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
