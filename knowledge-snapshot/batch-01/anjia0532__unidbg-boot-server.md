# anjia0532/unidbg-boot-server

- 来源 URL: https://github.com/anjia0532/unidbg-boot-server
- 采集方式: web_fetch https://raw.githubusercontent.com/anjia0532/unidbg-boot-server/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 基于 unidbg 0.9.9 + Spring Boot 2.6.3 的高并发 server 封装。把 unidbg 模拟执行（如 Android so 加密算法）封装为 Web 接口，支持 GET/POST 调用，压测 QPS ~4000（i7-9750H/32G）。默认禁用多线程（async=false 可开）。
- 用法要点: 环境 Java8 + Maven3.5+（无 maven 用 ./mvnw）+ IDEA2021+ + Lombok 插件；`git clone` → `mvn package -T10 -DskipTests` → `java -jar target/unidbg-boot-server-0.0.1-SNAPSHOT.jar`；Docker `docker run --restart=always -d -p9999:9999 anjia0532/unidbg-boot-server`；调用 `curl http://127.0.0.1:9999/api/tt-encrypt/encrypt`；定制 unidbg 改 pom 的 unidbg.version。
- 限制: 仅 Java8；作者已两年不用 unidbg 少维护；多线程支持不佳默认关闭；问题先看 QA.md；仅供学习研究。
- 验证状态: ok（README 完整抓取）