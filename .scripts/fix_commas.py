import sys
import yaml

from utils import ROOT_DIR, find_md_files, parse_frontmatter, write_frontmatter

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main():
    fixed = []

    for file_path in find_md_files():
        rel_path = file_path.relative_to(ROOT_DIR)
        data, raw_fm, body = parse_frontmatter(file_path)

        if data is None:
            continue

        if "，" not in raw_fm:
            continue

        new_raw = raw_fm.replace("，", ", ")
        new_data = yaml.safe_load(new_raw) or {}
        write_frontmatter(file_path, new_data, body)
        fixed.append(str(rel_path))

    print("=" * 50)
    print("中文逗号修复")
    print("=" * 50)

    if fixed:
        print(f"\n已修复 {len(fixed)} 个文件：")
        for item in fixed:
            print(f"  - {item}")
    else:
        print("\n未发现中文逗号。")

    return 0


if __name__ == "__main__":
    sys.exit(main())
