# Rev D 实施与验证记录

## 2026-11-28 · Phase 0 / Phase 1 · DRAFT

- 已保留原始三个源码目录，并初始化本地 `rev-d`。Rev D 原件以 SHA-256 冻结，来源状态逐项见 `source_manifest.csv`。
- 已获取 K151 官方 Core、Adapter、Power、Ring、Touch 原理图和尺寸资料、十个 K151 结构 STL、StackChan-BSP。Core 和 Body 关键接口已在分别的 netmap 中登记。
- 已记录 C7 的源文档差异、GPIO35 的原图/固件差异和原厂 700 mA 充电初始化位置。原厂板的目标改动与待验证范围见 `pcb_change_register.csv`。屏幕 22 个目标针位和相机 J2 的目标接线保持待确认。
- 已定位 GL3510 数据表中的参考电路页。完整 USB 级联、实际描述符、两侧隔离电源、装配成本及功率分配仍未通过。仅提交设计电源预算和报价台账。

## 原件与工具验证

| 检查 | 命令 / 版本 | 实际结果 |
| --- | --- | --- |
| 社区 develop 原板副本网表 | KiCad CLI 10.0.7 `sch export netlist --format kicadxml` | 成功，可逐位号追踪。 |
| HeliosH 原板副本网表 | 同上 | 成功，与社区参考在 R13/R14、J3/J8、U1 关键连线上一致。 |
| 社区 develop ERC / DRC | `sch erc`、`pcb drc`，JSON 与退出码 | ERC 31 条警告；DRC 42 条警告，0 个未连接。 |
| HeliosH ERC / DRC | 同上 | ERC 29 条库符号失配警告；DRC 0 条、0 个未连接。 |
| HeliosH 现有舵机校准测试 | Node `node --test tests/calibrated-driver.test.mjs` | 7 项通过，使用模拟接口。 |
| 原厂固件工具链与构建 | ESP-IDF v6.1.0，`fetch_repos.py`、`idf.py -D IDF_TARGET=esp32s3 build` | 沙箱内依赖拉取和编译器启动失败。沙箱外重试通过编译器探测，依赖在 Smooth UI Toolkit 的 Git TLS 断开，构建停在 ESP 组件注册表请求 `78/uart-uhci.json`。依赖命令退出 1，构建退出 2。原始日志保存在 `work/verification/`。 |

## Phase 2 / Phase 3

- Phase 2 已完成源图与可编辑参考板的独立基线校验，正式 Rev D 布板仍受 B01–B09 中相应器件和测试证据阻塞。社区 ERC/DRC 只对应各自源副本。
- Phase 3 已实现纯 C++ 充电滞回及舵机供电选择，位于 `firmware/rev-d/power_policy.hpp`，以 ESP-Clang 的编译期断言测试阈值、暂停与恢复、未知额度、拔线和故障。尚待接入原厂 HAL、NVS 和真实电源检测，也尚无设备固件镜像。

复现策略检查：`clang++ -std=c++17 -Wall -Wextra -Werror -fsyntax-only tests/rev-d/power_policy_test.cpp`。ESP-Clang 21.1.3 返回 0。

## Phase 4 / Phase 5

没有 Rev D 工程的制造放行或实物验收。V01 只完成已有来源的部分冻结；V02 的结果来自社区参考板；V03–V21 的 Rev D 实板验证均为 `NOT_RUN`。发布需以实际板、器件、信号/电源台架和批准的 BOM 为前提。
