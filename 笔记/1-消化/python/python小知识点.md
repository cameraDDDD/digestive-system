---
tags: [python]
date: 2026-08-25
source: []
status: 消化
---

# python小知识点

+ python的import语句可以不写在文件开头

+ 可以通过python-doteenv库的load_dotenv函数将目录下.env文件里的环境变量导入到环境中，搭配os的getenv方法即可获取环境变量，避免硬编码

  ```python
  from dotenv import load_dotenv
  import os
  load_dotenv() # 导入
  api_key = os.getenv("DEEPSEEK_API_KEY")
  ```

+ `__init__.py` 的作用：①标记文件夹为可被 import 的包；②首次导入包时执行其中的代码（只执行一次，结果缓存在 `sys.modules`）；③在包的 `__init__.py` 里用相对导入导出子模块内容（如 `from .math_utils import add`），让使用者直接 `from mytools import add` 而不用写完整路径；④用 `__all__ = ["add"]` 控制 `from 包 import *` 导出哪些名字（只影响 `import *`）。写在新手包里建议一律放 `__init__.py`，但里面代码越少越好，不要放耗时操作

  