import sys
from pathlib import Path

from utils import (
    ROOT_DIR, NOTES_DIR, LAYERS, VALID_STATUSES,
    load_tags, find_md_files, parse_frontmatter, has_h1,
)

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# 问题类别 -> 修复脚本，顺序即建议执行顺序（空目录固定最后，归类可能产生新空目录）
FIX_SCRIPTS = {
    "逗号": "python .scripts/fix_commas.py",
    "归类": "python .scripts/categorize.py",
    "标题": "python .scripts/add_titles.py",
    "空目录": "python .scripts/clean_empty_dirs.py",
}


def get_layers_dir(dir_path: Path) -> str | None:
    """判断一个路径属于哪个层级，返回层级目录名"""
    for layer_dir in LAYERS.values():
        layer_path = NOTES_DIR / layer_dir
        try:
            dir_path.relative_to(layer_path)
            return layer_dir
        except ValueError:
            continue
    return None


def find_empty_dirs() -> list[Path]:
    """找出各层级下不含任何文件的子目录（含嵌套空目录，及只包含空目录的目录）"""
    empty = []
    for layer_dir in LAYERS.values():
        layer_path = NOTES_DIR / layer_dir
        if not layer_path.exists():
            continue
        for sub in layer_path.rglob("*"):
            if sub.is_dir() and not any(p.is_file() for p in sub.rglob("*")):
                empty.append(sub)
    return empty


def main():
    allowed_tags = load_tags()
    issues = []

    for file_path in find_md_files():
        rel_path = file_path.relative_to(ROOT_DIR)
        data, raw_fm, body = parse_frontmatter(file_path)

        # --- 一级标题检查 ---
        if not has_h1(body):
            issues.append(("标题", f"{rel_path}: 缺少一级标题"))

        if data is None:
            # 摄取层允许无 frontmatter（原始素材可直接扔入）
            if file_path.parent.name == LAYERS["摄取"]:
                continue
            issues.append(("手动", f"{rel_path}: 无法解析 YAML frontmatter"))
            continue

        # --- status 字段检查 ---
        status = data.get("status")
        if not status:
            issues.append(("手动", f"{rel_path}: 缺少 status 字段"))
        elif status not in VALID_STATUSES:
            issues.append(("手动", f"{rel_path}: 非法 status '{status}'"))

        # --- 中文逗号检测（只报不修，由 fix_commas.py 修复）---
        if "，" in raw_fm:
            issues.append(("逗号", f"{rel_path}: tags 中含中文逗号"))

        # --- tags 字段检查 ---
        layer_name = file_path.parent.name
        is_intake = layer_name == LAYERS["摄取"]
        tags = data.get("tags")

        if tags is None or tags == [] or tags == "":
            if not is_intake:
                issues.append(("手动", f"{rel_path}: 非摄取层文件 tags 不能为空"))
        else:
            tag_list = tags if isinstance(tags, list) else [tags]
            for tag in tag_list:
                tag_str = str(tag).strip()
                if not tag_str:
                    continue
                if tag_str not in allowed_tags:
                    issues.append(("手动", f"{rel_path}: 非法标签 '{tag_str}'"))

        # --- status 与所在目录一致性检查 ---
        if status in VALID_STATUSES:
            current_layer = get_layers_dir(file_path)
            expected_dir = LAYERS.get(status)
            if expected_dir and current_layer and expected_dir != current_layer:
                issues.append((
                    "归类",
                    f"{rel_path}: status 为 '{status}' 但文件在 {current_layer}/ 中，"
                    f"应移至 {expected_dir}/"
                ))

            # 1-消化 和 2-大便 的文件须在 tag 子目录中
            if current_layer in (LAYERS["消化"], LAYERS["大便"]):
                if file_path.parent.name == current_layer:
                    issues.append((
                        "归类",
                        f"{rel_path}: 文件在 {current_layer}/ 根目录，应放入 tag 子目录"
                    ))

            # 3-呕吐物 的文件须直接放在根目录下（扁平化，无子目录）
            if current_layer == LAYERS["呕吐"]:
                if file_path.parent.name != current_layer:
                    issues.append((
                        "归类",
                        f"{rel_path}: 3-呕吐物为扁平结构，文件应直接放在 {current_layer}/ 下"
                    ))

    # --- 空目录检查 ---
    for empty_dir in find_empty_dirs():
        issues.append(("空目录", f"{empty_dir.relative_to(ROOT_DIR)}: 空目录"))

    # 输出报告
    print("=" * 50)
    print("合规检查报告")
    print("=" * 50)

    if issues:
        print(f"\n发现 {len(issues)} 个问题：")

        fixable_cats = [cat for cat in FIX_SCRIPTS if any(c == cat for c, _ in issues)]
        if fixable_cats:
            print("\n可自动修复（按顺序执行）：")
            for cat in fixable_cats:
                print(f"\n  {FIX_SCRIPTS[cat]}")
                for c, msg in issues:
                    if c == cat:
                        print(f"    - {msg}")

        manual = [msg for c, msg in issues if c not in FIX_SCRIPTS]
        if manual:
            print("\n需手动处理：")
            for msg in manual:
                print(f"  - {msg}")
    else:
        print("\n未发现合规问题。")

    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
