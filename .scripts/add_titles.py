import sys

from utils import ROOT_DIR, find_md_files, _FRONTMATTER_RE, has_h1

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main():
    added = []
    total = 0

    for file_path in find_md_files():
        total += 1
        rel_path = file_path.relative_to(ROOT_DIR)

        content = file_path.read_text(encoding="utf-8")
        match = _FRONTMATTER_RE.match(content)
        if match:
            head = content[:match.end()]
            body = content[match.end():]
        else:
            head = ""
            body = content

        if has_h1(body):
            continue

        # 用文件名（不含扩展名）作为一级标题
        title = file_path.stem
        file_path.write_text(
            head + f"# {title}\n\n" + body.lstrip("\n"),
            encoding="utf-8",
        )
        added.append(str(rel_path))

    print("=" * 50)
    print("一级标题补全")
    print("=" * 50)

    if added:
        print(f"\n已为 {len(added)} 篇笔记添加标题：")
        for item in added:
            print(f"  - {item}")
    else:
        print("\n所有笔记均已有一级标题，无需添加。")

    print(f"\n共扫描 {total} 篇笔记。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
