import sys
from pathlib import Path

from utils import ROOT_DIR, LAYERS, VALID_STATUSES, load_tags, find_md_files, parse_frontmatter

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main():
    allowed_tags = load_tags()
    issues = []
    fixed = []

    for file_path in find_md_files():
        rel_path = file_path.relative_to(ROOT_DIR)
        data, raw_fm, body = parse_frontmatter(file_path)

        if data is None:
            issues.append(f"{rel_path}: 无法解析 YAML frontmatter")
            continue

        # 检查 status
        status = data.get("status")
        if not status:
            issues.append(f"{rel_path}: 缺少 status 字段")
        elif status not in VALID_STATUSES:
            issues.append(f"{rel_path}: 非法 status '{status}'")

        # 中文逗号修复
        if "，" in raw_fm:
            new_raw_fm = raw_fm.replace("，", ", ")
            fixed.append(f"{rel_path}: tags 中的中文逗号已替换为英文逗号")
            full_content = file_path.read_text(encoding="utf-8")
            new_content = full_content.replace(raw_fm, new_raw_fm, 1)
            file_path.write_text(new_content, encoding="utf-8")
            data, raw_fm, body = parse_frontmatter(file_path)
            if data is None:
                issues.append(f"{rel_path}: 修复逗号后无法解析 frontmatter")
                continue

        # 检查 tags
        layer_name = file_path.parent.name
        is_intake = layer_name == LAYERS["摄取"]
        tags = data.get("tags")

        if tags is None or tags == [] or tags == "":
            if not is_intake:
                issues.append(f"{rel_path}: 非摄入层文件 tags 不能为空")
            continue

        tag_list = tags if isinstance(tags, list) else [tags]
        for tag in tag_list:
            tag_str = str(tag).strip()
            if not tag_str:
                continue
            if tag_str not in allowed_tags:
                issues.append(f"{rel_path}: 非法标签 '{tag_str}'")

    # 输出报告
    print("=" * 50)
    print("tag 合规检查报告")
    print("=" * 50)

    if fixed:
        print(f"\n已自动修复 {len(fixed)} 处中文逗号：")
        for item in fixed:
            print(f"  - {item}")

    if issues:
        print(f"\n发现 {len(issues)} 个问题：")
        for item in issues:
            print(f"  - {item}")
    else:
        print("\n未发现 tag/status 合规问题。")

    if fixed and not issues:
        print("\n已修复中文逗号，请重新运行脚本确认无其他问题。")

    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
