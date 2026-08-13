import sys
from pathlib import Path

from utils import (
    ROOT_DIR, LAYERS, VALID_STATUSES,
    load_tags, find_md_files, parse_frontmatter,
)

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def get_layers_dir(dir_path: Path) -> str | None:
    """判断一个路径属于哪个层级，返回层级目录名"""
    for layer_dir in LAYERS.values():
        layer_path = ROOT_DIR / layer_dir
        try:
            dir_path.relative_to(layer_path)
            return layer_dir
        except ValueError:
            continue
    return None


def main():
    allowed_tags = load_tags()
    issues = []

    for file_path in find_md_files():
        rel_path = file_path.relative_to(ROOT_DIR)
        data, raw_fm, body = parse_frontmatter(file_path)

        if data is None:
            # 摄取层允许无 frontmatter（原始素材可直接扔入）
            if file_path.parent.name == LAYERS["摄取"]:
                continue
            issues.append(f"{rel_path}: 无法解析 YAML frontmatter")
            continue

        # --- status 字段检查 ---
        status = data.get("status")
        if not status:
            issues.append(f"{rel_path}: 缺少 status 字段")
        elif status not in VALID_STATUSES:
            issues.append(f"{rel_path}: 非法 status '{status}'")

        # --- 中文逗号检测（只报不修，由 fix_commas.py 修复）---
        if "，" in raw_fm:
            issues.append(f"{rel_path}: tags 中含中文逗号")

        # --- tags 字段检查 ---
        layer_name = file_path.parent.name
        is_intake = layer_name == LAYERS["摄取"]
        tags = data.get("tags")

        if tags is None or tags == [] or tags == "":
            if not is_intake:
                issues.append(f"{rel_path}: 非摄取层文件 tags 不能为空")
        else:
            tag_list = tags if isinstance(tags, list) else [tags]
            for tag in tag_list:
                tag_str = str(tag).strip()
                if not tag_str:
                    continue
                if tag_str not in allowed_tags:
                    issues.append(f"{rel_path}: 非法标签 '{tag_str}'")

        # --- status 与所在目录一致性检查 ---
        if status in VALID_STATUSES:
            current_layer = get_layers_dir(file_path)
            expected_dir = LAYERS.get(status)
            if expected_dir and current_layer and expected_dir != current_layer:
                issues.append(
                    f"{rel_path}: status 为 '{status}' 但文件在 {current_layer}/ 中，"
                    f"应移至 {expected_dir}/"
                )

            # 1-消化 和 2-大便 的文件须在 tag 子目录中
            if current_layer in (LAYERS["消化"], LAYERS["大便"]):
                if file_path.parent.name == current_layer:
                    issues.append(
                        f"{rel_path}: 文件在 {current_layer}/ 根目录，应放入 tag 子目录"
                    )

            # 3-呕吐物 的文件须直接放在根目录下（扁平化，无子目录）
            if current_layer == LAYERS["呕吐"]:
                if file_path.parent.name != current_layer:
                    issues.append(
                        f"{rel_path}: 3-呕吐物为扁平结构，文件应直接放在 {current_layer}/ 下"
                    )

    # 输出报告
    print("=" * 50)
    print("合规检查报告")
    print("=" * 50)

    if issues:
        print(f"\n发现 {len(issues)} 个问题：")
        for item in issues:
            print(f"  - {item}")
    else:
        print("\n未发现合规问题。")

    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
