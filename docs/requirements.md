# Rev D 冻结要求

规范正文为 [用户提供的 Rev D 原件](StackChan_K151_Codex_Handoff_RevD.md)。原件 SHA-256 为 `c40eb8afdf1f25f829e6e26e3f3ac1e35b6685bd173323fd959259468c35848f`。本页是导航和实施索引。

| 模块 | 锁定范围 | 来源 |
| --- | --- | --- |
| Core | 原厂功能、可拆、54×54×15.5 mm 目标。裸 ESP32-S3、16 MB Flash 和 8 MB Quad PSRAM。改用户 22Pin 屏、OV5640 DVP AF、LTR-553 ALS 及贴装 VL53L5CX。保留原音频、SD、IMU、RTC 和扩展。 | §1、§3 |
| Body | Adapter、Power、Ring、Touch 四板。Power 增加外电与电池升压择一和保护。保留灯光、NFC、触控、IR、Grove、反馈舵机和电池保护。 | §4 |
| Hub | PC 单线默认，外电可选且 ≤20 W。外部四个 A 口和内部 Core 同时保留。独立滑槽和固定底座短 USB 线。GL3510 + CH318T 候选按实际拓扑验证。 | §5–6 |
| 交互 | Core 处理 ToF，5–10 cm 唤醒、20–30 cm 手势。USB CDC 为主链路，PC 锁屏关背光，断线后本地降级。 | §7.2–7.5 |
| 电源策略 | 有效 SOC ≤20% 开始充电周期，≥80% 停止。充电依赖有效温度、外电和可验证的剩余额度。外设优先，独立硬件保护优先。 | §5、§7.6 |
| 边界 | 单相机、单 Core MCU 加原有 PY32 执行接口。Hub 首样 ¥50–60、整机 ≤¥500 为目标。实物及器件未验证阶段为 DRAFT。 | §1、§8–10 |
