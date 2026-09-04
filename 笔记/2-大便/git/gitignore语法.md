---
tags: [git]
date: 2026-07-29
source: ""
status: 大便
---

# gitignore语法

文件名`.gitignore`(无后缀)

举例：

```
# 这是注释
*.a			#忽略所有以.a为拓展名的文件
!lib.a		#但是lib.a文件或目录不忽略，即使前面设置了对*.a的忽略
/TODO		#只忽略此目录下的TODO文件，子目录的TODO文件不忽略
build/		#忽略所有build/目录下的文件
doc/*.txt	
#忽略doc目录下的txt文件，但是文件如docx/server/arch.txt不被忽略									
```

