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

  