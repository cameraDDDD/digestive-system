## 打包

```shell
mvn clean package
```

+ `clean`：删除 `target/` 目录（清理旧构建）
+ `package`：编译、测试、打包成 JAR 或 WAR

## 运行

```shell
nohup java -jar target/demo-0.0.1-SNAPSHOT.jar > log.txt 2>&1 &
```

