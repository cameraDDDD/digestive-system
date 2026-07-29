import sys
from pathlib import Path

from utils import ROOT_DIR, LAYERS, VALID_STATUSES, find_md_files, parse_frontmatter

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# status → 对应目录名的映射
STATUS_DIR_MAP = {
    "摄取": "0-摄取",
    "消化": "1-消化",
    "大便": "2-大便",
    "呕吐": "3-呕吐物",
    "呕吐物": "3-呕吐物",
}


def get_layers_dir(dir_path: Path) -> str | None:
    """判断一个目录属于哪个层级，返回层级目录名"""
    for layer_dir in LAYERS.values():
        layer_path = ROOT_DIR / layer_dir
        try:
            dir_path.relative_to(layer_path)
            return layer_dir
        except ValueError:
            continue
    return None


def main():
    issues = []

    for file_path in find_md_files():
        rel_path = file_path.relative_to(ROOT_DIR)
        data, _, _ = parse_frontmatter(file_path)

        if data is None:
            issues.append(f"{rel_path}: 无法解析 YAML frontmatter")
            continue

        status = data.get("status")
        current_layer = get_layers_dir(file_path)

        # 检查 status 是否存在
        if not status:
            issues.append(f"{rel_path}: 缺少 status 字段")
            continue

        # 检查 status 是否合法
        if status not in VALID_STATUSES:
            issues.append(f"{rel_path}: 非法 status '{status}'")
            continue

        # 检查 status 与所在目录是否一致
        expected_dir = STATUS_DIR_MAP.get(status)
        if expected_dir and current_layer and expected_dir != current_layer:
            expected_rel = str(ROOT_DIR / expected_dir / file_path.name)
            issues.append(
                f"{rel_path}: status 为 '{status}' 但文件在 {current_layer}/ 中，"
                f"应移至 {expected_dir}/"
            )

        # 检查 1-消化 和 2-大便 的文件是否在 tag 子目录中
        if current_layer in (LAYERS["消化"], LAYERS["大便"]):
            parent = file_path.parent
            if parent.name == current_layer:
                issues.append(
                    f"{rel_path}: 文件在 {current_layer}/ 根目录，应放入 tag 子目录"
                )

    # 输出报告
    print("=" * 50)
    print("status 合规检查报告")
    print("=" * 50)

    if issues:
        print(f"\n发现 {len(issues)} 个问题：")
        for item in issues:
            print(f"  - {item}")
    else:
        print("\n所有文件 status 与所在目录一致。")

    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
