# 社区参考工程的直接 KiCad 基线

KiCad CLI 10.0.7 对 `work/community-pantilt` 和 `work/helios-pantilt` 的独立文件副本执行。各自的 XML、ERC、DRC JSON 保存在本目录。打开父目录的 Rev D 进度可找到命令和结果摘要。

两份网表上，`R13.2` 接 `J3.3`，`R13.1` 接 `J8.3`，`R14.2` 同接 `J8.3`，`R14.1` 接 `/TTL`（`U1.6`）。这是可编辑社区参考的连接关系，装配极性、通信时序与 K151 原版兼容性需另验。
