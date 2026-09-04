import os
import sys
from pathlib import Path

from utils import ROOT_DIR, NOTES_DIR, LAYERS

# Windows 终端默认可能使用 GBK，强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def clean_layer(layer_dir: Path) -> list[str]:
    removed = []
    # 自底向上遍历，嵌套的空目录也能一次清掉
    for dirpath, _dirnames, _filenames in os.walk(layer_dir, topdown=False):
        current = Path(dirpath)
        if current == layer_dir:
            continue
        try:
            current.rmdir()
        except OSError:
            continue
        removed.append(str(current.relative_to(ROOT_DIR)))
    return removed


def main():
    print("=" * 50)
    print("清理空目录")
    print("=" * 50)

    removed = []
    for layer_dir in LAYERS.values():
        path = NOTES_DIR / layer_dir
        if not path.exists():
            continue
        removed.extend(clean_layer(path))

    if removed:
        print(f"\n已删除 {len(removed)} 个空目录：")
        for item in removed:
            print(f"  - {item}")
    else:
        print("\n各层目录下没有空目录，无需清理。")

    return 0


if __name__ == "__main__":
    sys.exit(main())
