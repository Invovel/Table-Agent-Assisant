# Table-Agent-Assisant

本仓库记录两个相关硬件方向：USB 3.0 Hub 充电/更新底座，以及 StackChan K151 Rev D 整机集成研究。当前实际修改集中在 Hub；K151 机身电路、材料选择与制造决策仍属于文档方案或待验证事项，除非对应记录明确标为已完成。

## USB 3.0 Hub 底座

Hub 是桌面机器人下方的充电/更新底座。嘉立创 EDA Pro 可编辑工程位于 [`work/usb3-hub-42mm/run_20261203_single_sheet/USB3_HUB_Board1_single_sheet.epro2`](work/usb3-hub-42mm/run_20261203_single_sheet/USB3_HUB_Board1_single_sheet.epro2)。同一轮目录还包含单页原理图预览、暂存导出与回读证据。权威可编辑设计应以嘉立创 EDA Pro 打开的工程为准。

2026-12-03 快照曾在嘉立创 EDA Pro 中重新打开并回读为单页原理图。ERC 返回一条警告（U1 子部件属性 `ATTRMATCHCODE`）；因此该设计并非 ERC 全通过，也不代表可投产。此快照仅涉及 Hub，不表示机器人机身电路、材料选型、机械集成、充电安全或制造文件已更新或验证。

较早的 B+ 执行说明和证据见 [`USB3_HUB_Bplus_PCB_First_Execution_Standard.md`](USB3_HUB_Bplus_PCB_First_Execution_Standard.md) 与 [`bplus_handoff_evidence/`](bplus_handoff_evidence/)，仅作为历史背景。它们不能证明其中每项 B+ 建议都已进入当前 EDA 源文件。引用任何历史连接、布局或 DRC 结论前，应与当前工程逐项对照。

## StackChan K151 Rev D

Rev D 文档描述了整机方向，以及对原厂 Core/Body 功能的复用意图、电源架构、接口、候选器件、预算和待验证事项。请先阅读 [`docs/StackChan_K151_Codex_Handoff_RevD.md`](docs/StackChan_K151_Codex_Handoff_RevD.md)，再参考 [`docs/requirements.md`](docs/requirements.md)、[`docs/decision_log.md`](docs/decision_log.md)、[`docs/blockers.md`](docs/blockers.md)、[`docs/source_inventory.md`](docs/source_inventory.md) 和 [`docs/progress.md`](docs/progress.md)。

这些记录会区分锁定要求、草案、来源冲突和阻塞项。显示屏、相机、舵机、电池等候选信息，机身电路板修改、USB 隔离拓扑、电源限制、材料、成本和机械适配，都不能默认视为已完成或已获生产批准的选型。实施前应保留原始参考，并依据实物版本和当前权威资料核实。

## 仓库目录

- `work/usb3-hub-42mm/`：Hub EDA 快照、导出文件和迭代证据。
- `docs/`：K151 要求、来源清单、决策、阻塞项和进度记录。
- `firmware/`、`mechanical/`、`bom/`、`tests/`：配套草案与项目记录。
- `Reference/`、`references/`、`deliverables/`：来源与参考资料；再分发前应检查各自的声明和来源。

## 当前状态

本仓库包含设计文档和工作中的 EDA 快照，不声明已完成 DRC/ERC 全项清零、电气安全验证、热性能验证、最终材料采购、机身整合或制造放行。每项检查的具体范围以带日期的进度记录和对应证据为准。
