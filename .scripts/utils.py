import json
import re
from pathlib import Path

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
NOTES_DIR = ROOT_DIR / "笔记"
TAGS_FILE = ROOT_DIR / ".resources" / "标签.json"
LAYERS = {
    "摄取": "0-摄取",
    "消化": "1-消化",
    "大便": "2-大便",
    "呕吐": "3-呕吐物",
}
VALID_STATUSES = set(LAYERS.keys())


def load_tags() -> set[str]:
    with TAGS_FILE.open("r", encoding="utf-8") as f:
        return set(json.load(f))


def find_md_files():
    seen = set()
    for layer_dir in LAYERS.values():
        path = NOTES_DIR / layer_dir
        if not path.exists():
            continue
        for file_path in sorted(path.rglob("*.md")):
            if file_path in seen:
                continue
            seen.add(file_path)
            yield file_path


_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def parse_frontmatter(file_path: Path) -> tuple[dict | None, str, str]:
    content = file_path.read_text(encoding="utf-8")
    match = _FRONTMATTER_RE.match(content)
    if not match:
        return None, "", content
    raw_fm = match.group(1)
    body = content[match.end():]
    try:
        data = yaml.safe_load(raw_fm) or {}
    except yaml.YAMLError:
        data = None
    return data, raw_fm, body


def write_frontmatter(file_path: Path, data: dict, body: str) -> None:
    fm_text = yaml.safe_dump(data, allow_unicode=True, sort_keys=False)
    file_path.write_text(f"---\n{fm_text}---\n{body}", encoding="utf-8")


# 匹配 ``` 代码块（含 mermaid），避免把代码里的 #include 等误判为标题
_CODE_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
# 行首单个 #（后面不能再是 #），后跟非空白字符，即一级标题
_H1_RE = re.compile(r"^#(?!#)\s*\S", re.MULTILINE)


def has_h1(body: str) -> bool:
    """判断正文是否已有一级标题（忽略代码块中的 # 行）"""
    text = _CODE_FENCE_RE.sub("", body)
    return bool(_H1_RE.search(text))


def get_first_tag(data: dict) -> str | None:
    tags = data.get("tags")
    if not tags:
        return None
    if isinstance(tags, list):
        return str(tags[0]).strip() if tags else None
    if isinstance(tags, str):
        return tags.strip()
    return None
