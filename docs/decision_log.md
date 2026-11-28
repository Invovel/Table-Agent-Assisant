# Rev D 修改意见与取舍

用户补充确认采用 M5Stack 成品改版路线。实施对象和复用方式见[原厂板实施矩阵](factory_baseline.md)。

| ID | 状态 | 意见与实施边界 |
| --- | --- | --- |
| RD-01 | LOCKED | Core 按官方 7 页及工厂固件建立母版。先记录原版显示、触控和摄像头接口。目标屏、相机的引脚、电源和光学尺寸待确认，期间不分配其 footprint。 |
| RD-02 | LOCKED | Adapter、Ring 和 Touch 优先复用实物原板，保持接口、触点、NFC、触摸电极和配光；Power 先单独复核 `USB_5V`、`BAT+`、`TPS_EN`、`VM_EN` 和 `VM`。拟增加的 MUX 放在原 Q3 之前。 |
| RD-03 | BLOCKED | HeliosH 路线 D 与自焊采购页对 `J3/J8`、`R13/R14` 给出不同装配建议。两份实测网表一致，R13 连接两个舵机数据网，R14 把 J8 数据网接 `/TTL`。这只证明连线，实际电平、方向释放与反馈时序仍待台架验证。K151 保留原厂 `SN74LVC1G125/126` 半双工。 |
| RD-04 | BLOCKED | 验证 `GL3510 port 4 → CH318T 上位` 后能同时枚举机体和隔离端口。布局前取得两端 strap、耦合与实例枚举。若验证失败，按 Rev D 核价独立 USB2 Hub 级联。 |
| RD-05 | DRAFT | 先按固定底座接口分配电源。Ring F1 2 A 标称是核对对象，须同时测触点、短线、保护及温升。PC 额度未知时不允许外部舵机和充电。 |
| RD-06 | DRAFT | 原厂 `stackchan.cc` 在 PMIC 初始化中设置 700 mA 充电电流。Rev D 板级配置必须在有效温度、SOC、额度之前默认禁止充电。先落实只计算决策的可测试策略，再接真实 HAL。 |
| RD-07 | LOCKED | 官方结构 STL 用于整机尺寸和外形母版。Hub 先单独建滑槽和端口包络，确认实物连接器、热和扫掠后确定孔位。 |
| RD-08 | LOCKED | XIAO 仅可作为试验开发板。成品手势在 Core 侧实现，PC 联动默认走 USB CDC。 |
| RD-09 | SOURCE_CONFLICT | Rev D §4.2 将 C7 写为 220 µF，M06 电源板图中 C7 标为 `226/10V`（22 µF），C8 为 470 µF。保留原图和实物验证位置，改版 BOM 锁定前核实装配实值。 |
| RD-10 | SOURCE_CONFLICT | M04 P5 把 GPIO35 对应的 LCD 网络标成 `SPI_MISO`，而原厂当前 `stackchan.cc` 的 ILI9342E 初始化把 GPIO35 用作 D/C，MISO 设置为 NC。必须按实物板版号确认显示与 SD 的时分复用或版本差异。 |
