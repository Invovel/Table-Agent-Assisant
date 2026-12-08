# Table-Agent-Assisant

[English](README.md) · [Hub 工程](hardware/hub/) · [3D 模型](mechanical/k151-m5stack/) · [作者与参考资料](docs/credits.md)

这是一个以 M5Stack StackChan K151 为基础的桌面机器人项目。下方底座计划提供充电、PC 有线通信、固件更新和 USB 外设扩展。仓库收录 Hub 设计阶段成果，以及与 K151 整机集成的 Rev D 方案。

## Hub PCB 布局

![B+ 76 × 46 mm 阶段 PCB 保存后的顶视布局](hardware/hub/pcb-layout-76x46.png)

图中是 B+ 的 76 × 46 mm 阶段布局。上边扩展后放置 USB7，USB6 位于右侧；U10 位于两上行口和 U2 之间，U11 位于该区域左上方。四个安装孔的孔心间距为 70 × 36 mm。四层布线计划为 L1 走接口扇出和高速差分，L2 作地参考，L3 分配电源与局部地，L4 放原有背面器件和低速信号。阻抗、回流路径和外壳净空仍待核对。

- **PCB 布线检查点** · 在嘉立创 EDA 专业版打开 Board1 → PCB1。USB7 CC 保存后的回读记录显示，全板有 837 项 DRC，所查局部范围为 0 项。 [PCB 可编辑工程](hardware/hub/board1-usb7-cc.epro2) · [回读记录](hardware/hub/board1-usb7-cc-readback.json)
- **单页原理图** · 12 月 3 日另存的单页快照，用于查阅电路。ERC 记录有一条 U1 属性警告。 [原理图预览](hardware/hub/board1-schematic.png) · [原理图可编辑工程](hardware/hub/board1-single-sheet.epro2) · [ERC 记录](hardware/hub/board1-schematic-erc.json)

[Board1 工程缩略图与 Hub 文件索引](hardware/hub/README.md)

## 3D 模型与装配

- **Hub** · 较早的 42 mm 板卡装配 STEP 草模，可在 CAD 中检查连接器位置、器件高度和初步包络。最终外壳、固定和装配检查记录在配合报告。 [下载 STEP](hardware/hub/hub-42mm-draft.step) · [装配配合报告](mechanical/fit_report.md)
- **K151** · M5Stack 原厂十个 STL，覆盖底座、主体外壳、轴承支架、导光件与舵机总成。 [浏览与预览模型](mechanical/k151-m5stack/) · [零件索引及许可](mechanical/k151-m5stack/README.md)

## 功能拆分与复用

| 模块 | 功能与当前进度 | 可复用内容与后续改进 |
| --- | --- | --- |
| Hub 上行与端口扩展 | B+ 工程包含 VL812 Hub 及 USB6／USB7 前端。Rev D 目标为四个外部 USB-A 口及一条到 Core 的内部 USB 链路。 | 复用前先复核接口扇出、ESD、CC。后续完成高速布线、隔离拓扑和枚举验证。 |
| 底座供电、充电与更新 | 计划支持 PC 供电、可选不超过 20 W 的辅助供电，以及到 Core 的 USB CDC。充电控制和固件更新流程待集成。 | 复用电源预算与策略原型。接电池前验证反灌、限流和充电温度。 [电源预算](docs/power_budget.md) · [策略原型](firmware/rev-d/power_policy.hpp) |
| K151 Core | 原厂 Core 负责控制、显示、音频与传感。显示、相机和 ToF 调整仍为方案。 | 复用原厂 HAL 和已记录的接口。先确认屏幕针脚、相机 FPC 和光学净空，再定选型。 [原厂板实施矩阵](docs/factory_baseline.md) |
| Body 机身 | 保留 Adapter、Ring、Touch 功能和原厂结构。Power 板与舵机供电调整仍为方案。 | 以原厂板为连接器、NFC、灯效和触摸的基准，核对电池保护和舵机电流。 [电路板变更台账](docs/pcb_change_register.csv) |
| 结构与材料 | Hub 计划在静止底座侧做成可拆总成。材料和公差待定。 | 用原厂模型核对安装基准、走线弯曲空间和舵机扫掠。材料选择和样件结果留在配合报告与 BOM。 [装配配合报告](mechanical/fit_report.md) · [成本表](bom/cost.csv) |

## 后续工作与参考

[Rev D 需求](docs/requirements.md) · [设计决策](docs/decision_log.md) · [待验证事项](docs/blockers.md) · [来源清单](docs/source_manifest.csv) · [作者与参考资料](docs/credits.md)
