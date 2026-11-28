# StackChan K151 增强复刻｜Codex 工程实施交接（Rev D）

**状态：设计基线已确定，待工程实现和实物验证；取代 Rev A / Rev B / Rev C。**  
版本日期：2026-11-28。修订重点：原厂功能保留、Body 电池与舵机电源选择、Hub 双输入及 USB 有线通信。交付对象：Codex（KiCad / ESP-IDF / CAD / PC Agent）。本 Markdown 是唯一现行任务书，不是已完成的生产文件。以本文约束为准，旧版的 RV1103、45W、专用计算 RPC、复杂多级保护等方案全部废止。

## 0. 给 Codex 的执行指令

在用户指定的现有工作区实施，不擅自新建无关项目；首先检查 git status、已有设计、当前工具链和 AGENTS.md。保留用户现有修改，原始资料只读保存，所有修改写入独立工作分支。若缺少 KiCad、ESP-IDF、CAD 或硬件环境，先输出可执行的获取/安装说明和已完成的阶段成果，不伪造编译、ERC、DRC、实测或制造通过记录。

按本文件 §10 的阶段顺序执行。能确定的工程内容直接实施；有明确参数阻塞的工作用 `BLOCKED` 标记，继续不依赖该参数的任务。**在屏幕、摄像头、舵机、电池、隔离器件或供电路径未核实到可生产状态时，禁止生成声称可投产的 Gerber / CPL、禁止自动下单或支付。** 只允许生成标明 DRAFT 的中间工程。不要在没有确认的情况下删除原版必要功能、改变接口布局、加大外壳、增加 AI 板或采用超过 20W 的电源。

首个提交应包括 `docs/source_manifest.csv`、`docs/requirements.md`、`docs/decision_log.md`、`docs/blockers.md`、`bom/cost.csv` 以及当前工程树检查结果。此后按阶段提交，每次在 `docs/progress.md` 记录源文件、实际修改、验证命令、结果、失败原因和下一步。不要只输出新的概念方案。

## 1. 已确定的设计与边界（Rev D，优先于一切旧版）

| 类别 | 现行设计 | 状态 |
|---|---|---|
| 整机 | K151 外形、可拆 Core、原厂 Body 功能、独立滑槽 Hub；保留未明确要求改动的模块 | 锁定；原厂 PCB 源文件可得性待查 |
| Core | 54×54×15.5mm目标；ESP32-S3 裸芯片、16MB Flash、8MB Quad PSRAM | 保留原版 |
| 显示 | 用户提供 TFT+触控，22Pin，480×240（按分辨率暂记），¥20 | 接口协议、控制IC、真实外框、FPC未锁定；不是原厂320×240屏 |
| 相机 | 格士得 OV5640 DVP AF，约21mm、65° | 完整料号、FPC、AF及电源待核实 |
| 光感 / ToF | LTR-553ALS-WA；VL53L5CXV0GC/1直接贴片，C3178303，目标≤70元 | L5CX 嘉立创标准型贴装/价格须下单核对 |
| 存储及语音 | microSD（已有卡）、原双MIC/ES7210/AW88298/1W扬声器 | 保留 |
| Body | 原厂 Adapter、Power、Ring、Touch 四个功能板；社区 m5-pantilt KiCad 供替代布线/装配参考 | 保留 NFC、12 RGB、三分区触控、IR、Grove、机械与反馈功能；不默认删减或强制合板 |
| 舵机 | 用户称 sgS0009，暂按飞特 SCS0009 候选；双颗50.44元 | 核对标签、协议、角度、额定/堵转电流、安装耳；非原厂无限旋转的保证 |
| 电池 | Body 内一块1S 500–550mAh，已有电池优先 | 高倍率及保护能力未验证；仅作为备用/运动补峰；20%开始、80%停止充电 |
| Hub | 60×64×22mm目标，后 PC-C 5Gbps+外电C，左A1 5Gbps/A2 USB2、右隔离A USB2、前键盘A USB2，内部机器人USB连接 | 四外部A口不删；原厂无此Hub，新设计 |
| Hub 数据 | GL3510 + CH318T 双芯片隔离链，利用上位机非隔离下行端口接 Core；有线 USB CDC 为主，Wi-Fi 可保留 | 无额外Linux/NPU/独立管理 MCU；需核实 CH318T 级联及物料数量 |
| Hub 电源 | PC 单线默认；外电可选增强≤20W；两路5V经 TPS2117 候选自动选择；外设优先 | 不并联两路，不反灌PC；实际PC CC/PD额度决定模式 |
| Body 电源 | 原厂 TPS61088、INA226、AP20P30Q、PY32L020、半双工保留；TPS2117候选切换外电5V/电池升压5V | 不新增协调MCU或电池PCB；按原厂分板结构修改 Power |
| PCB | Core 4层；Body各板按原工艺/布线（Power 2层候选）；Hub 4层或成熟成品板 | 先核实机械、热、高速信号 |
| 手势与PC联动 | 5–10cm唤醒、20–30cm手势、环境光调亮、锁屏关背光 | 保持既定固件行为 |
| 预算 | Hub首样50–60元；整机≤500元目标 | 新增电源器件、保留全功能及标准SMT可能超预算，重新报价，不删除功能凑数 |

禁止：第二摄像头、AI算力板、45W PD、直接并联电源、在隔离侧共地、未授权增加额外控制板、为凑预算删除原厂功能。电源策略由 Core ESP32-S3 管理；Body 原有 PY32 作为执行接口（若原固件不可获得，先查公开协议并在兼容实现/原板复用之间选择，不擅自删功能）。

**资料边界：** 官方公开原理图 PDF 不等同于可编辑 PCB 工程。社区 m5-pantilt 是另一套控制底板，不是原厂四块 PCB 的原生设计。两者不得混为一个可直接覆盖的 Gerber。未明确修改部分以原厂电气功能、接口与结构为基线；若预算/真实空间不允许，记录差异，等用户决定，不自动回退为简化版。

## 2. 原始资料清单（必须归档并追踪）

先获取原件而非使用聊天截图或二手整理作为最终电气依据。Git 仓库记录实际 commit SHA/tag、获取日期、LICENSE；PDF 记录 SHA256、页数及下载 URL；实物图/规格书记录供货商型号和版本。`source_manifest.csv` 字段：`id,url,local_path,commit_or_rev,sha256,license,status,notes`。对无法访问或没有公开源工程的项目标记 `MISSING`，不得编造。

### 2.1 原厂 K151（Core/Body/机械/固件）

| ID | 原始文件 / 仓库 | 用途 / 目标位置 |
|---|---|---|
| M01 | https://docs.m5stack.com/zh_CN/StackChan/ 或 https://docs.m5stack.com/en/StackChan | K151 产品规格、图纸、舵机、结构下载索引；`references/m5stack/product/` |
| M02 | https://docs.m5stack.com/en/core/StackChan_Core | C156；屏幕版本、Core 尺寸、原理图与 DXF 下载入口 |
| M03 | https://docs.m5stack.com/en/base/StackChan_Body | A180；四块板、机身尺寸、端口及运动边界 |
| M04 | https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/490/Sch_M5_CoreS3_v1.0.pdf | Core 原理图7页；C156 官方页实际链接；`references/m5stack/schematics/` |
| M05 | https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Adapter.pdf | 原电池保护及舵机/线束接口 |
| M06 | https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Power.pdf | 原舵机升压、UART半双工、M-Bus、INA226/PY32 |
| M07 | https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Ring.pdf | 原旋转触点、USB信号与供电 |
| M08 | https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCH_Touch.pdf | 三分区触控、NFC、灯光、红外 |
| M09 | https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/Model_Size.pdf | 官方整机尺寸图 |
| M10 | https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1255/A180_StackChanBody_model_size.pdf | Body尺寸图；若直链变化以 M03 为准 |
| M11 | https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/SCS0009.pdf | 飞特参考舵机规格（不等于用户买的舵机） |
| M12 | https://github.com/m5stack/M5_Hardware/tree/master/Products/K151_StackChan/Structures | 官方 STL，核实目录、许可、实际文件名 |
| M13 | https://github.com/m5stack/StackChan | 原厂 firmware / app / server / remote；从现有仓库真实目录定位，不假设文件路径 |
| M14 | https://github.com/m5stack/StackChan-BSP | 原厂 HAL/舵机、板级外设初始化和测试 |
| M15 | https://github.com/m5stack/M5Unified 与 https://github.com/m5stack/M5GFX | 屏幕、触控、音频、板级配置复用 |
| M16 | https://docs.m5stack.com/en/homeassistant/devices/stackchan 与 https://github.com/m5stack/esphome-yaml/blob/main/examples/kit/stackchan-bsp.factory.yaml | 原厂 GPIO 与配置交叉检查；不代替原理图 |
| M17 | https://github.com/m5stack/M5IOE1 | 原厂 PY32 主机端驱动；不等于 PY32 从机固件 |
| M18 | https://docs.m5stack.com/en/arduino/stackchan/servo | 原厂舵机示例和动作边界 |

本次已核对 M04 P1/P2/P5/P6 和 M05–M08 各一页实际原理图图像；其余页/版本须由 Codex 再取得原件核实。C156 的 PCB 原生 KiCad/Altium/Gerber 未确认公开；若只有 PDF，就重建可编辑 KiCad 原理图，不声称直接取得原版布线。原厂 CAD/固件许可各自检查；不要把所有转载图纸都归入社区 Apache-2.0。

### 2.2 社区原版与国内 DIY 指南（实际复用路径）

| ID | 原文件 | 任务 |
|---|---|---|
| D01 | https://github.com/stack-chan/stack-chan/tree/v1.1.0 | 社区版本基线、动作/表情/MOD；与厂家固件为不同生态 |
| D02 | https://github.com/HeliosH/stackchan-diy-guide | 国内完整指南；本轮已读取 README、D/E 路线、自焊/贴装/BOM、Hermes 文档 |
| D03 | `scs0009-serial-route/README.md`（D02 下） | 路线 D，串行舵机、标定、半双工 |
| D04 | `k151-body-route/README.md` | 路线 E，K151 机械复刻与免打板舵机连接 |
| D05 | `pcb/m5-pantilt-v1.0/` | 开源 KiCad；通过实际目录找到 .kicad_sch/.kicad_pcb/.kicad_pro |
| D06 | `pcb/m5-pantilt-v1.0/manufacture/jlcpcb/` | Gerber ZIP、BOM/CPL、BOM.md、ASSEMBLY.md；不要用旧 `gerber/` 的不完整文件 |
| D07 | `self-solder-purchase/README.md` 与 `jlc-smt-purchase/README.md` | 采购与装配；价格是历史估算 |
| D08 | `stl/k151-body/`、`stl/scs0009/` | 外壳和舵机支架；先试装后打印 |
| D09 | `DIY_FIRMWARE.md`、`firmware-configs/` | `cores3-scs0009.json`、`scservo-calibrated-driver.js` 等实际配置；移植逻辑而非盲刷 |
| D10 | `hermes-integration/README.md`、`firmware-docs/README.md` | PC Agent、WebSocket、音频、消息事件参考 |
| D11 | https://github.com/penpenguin/stackchan-hermes | ESP-IDF 桥接候选；核实源码/许可和依赖，不强制使用 Hermes |
| D12 | https://github.com/meganetaaan/stack-chan-dock | 可选 USB 协议参考；不是本版必需依赖 |

D02 明确说明尚未实物整机验收，模拟测试不证明能投板。尤其 D03 与 D07 对 J3/J8 是否用于串行版的描述有矛盾，按 D05 的实际 netlist 和所购舵机连接器核对，不照搬文字；MAX3485 为 RS-485 收发器，必须复核社区拓扑是否确实形成单线 TTL 半双工、释放时序和电平，不把常规 RS-485 A/B 模块直接当作舵机 TTL 模块。首选从 M06 复用 SN74LVC1G125/126 半双工拓扑，或者经验证的成品转换器；D05 作为可编辑工程底稿和机械尺寸参考。

### 2.3 芯片、传感器与软件原始资料

| ID | 来源 | 需要读取内容 |
|---|---|---|
| E01 | https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html | 裸芯片、晶振、Flash/PSRAM、供电、启动、USB |
| E02 | https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html | 4层板、RF、存储和高速信号布线 |
| E03 | https://www.espressif.com/sites/default/files/documentation/esp-psram64_esp-psram64h_datasheet_en.pdf | 外置 Quad PSRAM 候选的电压、时序、封装 |
| E04 | https://github.com/espressif/esp32-camera | OV5640、DVP、JPEG、自动对焦支持；固定实测 commit |
| E05 | https://www.kailaptech.com/product.aspx?id=3122&l1=712 | 21.25×8.5mm DVP AF 候选的机械参考，不代替格士得实际模组资料 |
| E06 | https://www.st.com/resource/en/datasheet/vl53l5cx.pdf | VL53L5CX DS13754；本轮核对第8页参考电路 |
| E07 | https://www.st.com/en/embedded-software/stsw-img023.html | VL53L5CX ULD C 驱动；按许可获取并移植平台层 |
| E08 | https://www.st.com/resource/en/application_note/an5856-guidelines-for-the-cover-glass-of-the-vl53l5cx-timeofflight-8x8-multizone-sensor-with-wide-field-of-view-stmicroelectronics.pdf | AN5856 盖板、红外窗口、光学中心、串扰；本轮核对第8页机械示意 |
| E09 | https://www.st.com/en/imaging-and-photonics-solutions/vl53l5cx.html | 产品型号、封装、电源和软件索引；按此页寻找 AN5657/UM2884、封装图和最新版本 |
| E10 | https://www.st.com/en/imaging-and-photonics-solutions/vl53l8cx.html | 仅备用型号；供电/引脚/驱动不得默认与 L5 相同 |
| E11 | https://github.com/espressif/esp-dl/tree/master/models/hand_gesture_recognition | 静态手势模型及类别表 |
| E12 | https://github.com/espressif/esp-dl/tree/master/models/hand_detect | 手部检测模型；性能数据仅用于参考 |
| E13 | https://github.com/espressif/esp-sr | 语音 AFE/AEC/VAD/WakeNet；核实 Quad PSRAM/音频格式/模型资源 |
| E14 | https://github.com/espressif/esp-idf | ESP-IDF 工具链；跟随原厂兼容版本锁定；SDSPI/FatFs、I2C、FreeRTOS、USB Device |
| E15 | https://github.com/espressif/esp-usb | Espressif USB 组件；可选 CDC 实现 |
| E16 | 用户采购资料（缺失） | 屏幕数据手册、22Pin FPC 图、格士得 OV5640 料号、SCS0009 标签、电池标签、CH318T库存数量和耦合方式；全部放 `references/purchased/` |

### 2.4 Hub 原始资料（非原厂 K151，独立新设计）

| ID | 原始来源 | 任务 |
|---|---|---|
| H01 | https://atta.szlcsc.com/upload/public/pdf/source/20240312/0E124D5768D6535352E00540710AA0F1.pdf | GL3510-52 厂家数据手册的分销商镜像；向 Genesys 或供应商取得匹配订货后缀和参考原理图、EEPROM/配置资料 |
| H02 | https://www.ti.com/product/HD3SS3212 | USB-C 5Gbps 方向 MUX 候选；依据评估板/参考电路 |
| H03 | https://www.ti.com/product/TUSB320 | 上行 UFP CC/方向检测候选；选择实际可采购后缀及 IO 电平 |
| H04 | https://www.wch.cn/products/CH224.html | CH224K PD Sink；按其资料定 9V 档、PG、未协商状态 |
| H05 | https://www.ti.com/product/TPS564201 | 4A Buck 候选；实际 9V→5V 输出按热/效率验证；TPS54302 3A 不作为4A方案 |
| H06 | https://www.ti.com/product/TPS2553 | 端口限流开关候选；核对限流范围、反向电压条件、使能及故障引脚 |
| H07 | https://www.wch.cn/downloads/CH318DS1_PDF.html | CH318T 技术手册；上/下位模式、480Mbps、耦合、配置与参考设计 |
| H11 | https://www.wch.cn/products/productsCenter/mcuInterface?categoryId=1&tName=USB%E5%BB%B6%E9%95%BF | 沁恒官方产品表：上位模式1个USB2下行、下位模式2个USB2下行；不是SuperSpeed |
| H12 | https://www.ti.com/product/TPS2117 | 1.6–5.5V/4A 电源选择；查 DRLR 等完整订货型号及手册、真值表与热约束 |
| H13 | https://www.ti.com/product/TPS61088 | 原厂升压参考；实际电池低压、电流、温升及关断行为 |
| H14 | https://www.ti.com/product/INA226 | 原10mΩ采样及双向电流换算；不等于SOC计量 |
| H15 | https://github.com/lewisxhe/XPowersLib | AXP2101 驱动与充电示例；优先原M5 BSP/统一驱动，避免重复访问PMIC |
| H16 | https://jlcpcb.com/partdetail/STMicroelectronics-VL53L5CXV0GC1/C3178303 | L5CX采购和贴片入口；标准型报价/库存须复查 |
| H08 | https://www.usb.org/documents | USB2/USB3/Type-C 规范与勘误；端口角色、VBUS、CC、枚举、上行不反供电 |
| H09 | https://www.jlc.com/ | 嘉立创实际询价、层叠、阻抗、钢网、贴装及光学器件服务 |
| H10 | 可选现成 USB3 Hub 主板实际型号/原理图（待选） | 50–60元成本替代路线；必须验证与外部电源、安全供电和隔离口的兼容性 |

原厂网页、社区指南、E06/E08 已检查；H01 仅发现可获取的资料，尚未完成逐引脚原理图验证。上述芯片为工程基线候选，不是已验证成交清单。若 H01 缺少合法可用的参考设计/配置支持，优先选成熟成品板，不凭典型引脚推测造高速 Hub。

### 2.5 资料抓取示例（由 Codex 实际运行并记录）

```bash
# 先检查目录是否存在，不覆盖现有工作。
mkdir -p references/{m5stack,community,components,hub,purchased}
# 可用 git clone --branch <已核实tag> 或 git submodule add；记录 commit。
git clone https://github.com/m5stack/StackChan.git references/m5stack/StackChan
git clone https://github.com/m5stack/StackChan-BSP.git references/m5stack/StackChan-BSP
git clone --branch v1.1.0 https://github.com/stack-chan/stack-chan.git references/community/stack-chan
git clone https://github.com/HeliosH/stackchan-diy-guide.git references/community/stackchan-diy-guide
# M5_Hardware 较大，可 sparse-checkout Products/K151_StackChan，先检查路径。
# PDF 使用 curl -fL --retry 2；校验 PDF 魔数与页数，避免把错误网页保存为PDF。
# sha256sum <file>; git -C <repo> rev-parse HEAD
```

## 3. Core 设计（从 M04 重建，逐页保留/修改）

### 3.1 PCB 架构及分区

| 原图 | 主要电路与候选型号 | Rev D 操作 |
|---|---|---|
| P1 | AXP2101、原厂 PMIC 输出与充电 | 保留；重核所有电源轨额定、开启顺序、充电限流；ToF 和新相机电源负载加入预算 |
| P2 | LMV331、SY7088、BM8563、USB-C/底部 USB 引出 | 保留必要启动/升压/RTC；USB-C 以 UFP/Device 为主；两个 USB 入口不允许同时直并接不同 Host/VBUS |
| P3 | ESP32-S3、W25Q128JV、ESPSRAM（候选 ESP-PSRAM64H）、40MHz 晶振、PROANT440 候选天线 | 保持16MB/8MB Quad；重新核实存储、电压、封装、GPIO、RF匹配；禁止不核对就换 N16R8 Octal 模组 |
| P4 | ES7210、AW88298、双 MSM381A3729H9BPC 候选、原回声参考 | 复用完整音频电路；核对声孔、供电、增益、麦克风声学隔离 |
| P5 | 摄像头 J2、AW9523B、LCD1、CTP1、microSD U11、M-Bus、Grove | 主要变更：OV5640 DVP AF、独立 ALS、L5CX；适配实际屏/触控；保留 SD 与可拆 Core |
| P6 | USB 电源/OTG 和外设供电 | 保留必要功能；接Hub时禁止 Core 向 Hub 反向输出 VBUS；Body侧在原始 USB_5V 取限流外电旁路，见§4/5 |
| P7 | BMI270、BMM150 | 保留；避免扬声器/舵机干扰，装配后标定 |
| NEW | VL53L5CXV0GC/1 | 直接 SMT，不使用成品小板、不加第二相机 |

建议 KiCad 使用分层原理图 `power.kicad_sch`、`soc_rf_memory.kicad_sch`、`audio.kicad_sch`、`display_touch_sd.kicad_sch`、`camera.kicad_sch`、`sensors.kicad_sch`、`usb_mbus.kicad_sch`。原厂位号保存在 `source_ref` 属性，新增位号以实际项目为准。制作 `docs/core_netmap.csv`（原页/位号/网名/GPIO/电压/新位号/功能/证据）。所有阻容和 DNP 逐项转录、封装核验，不以本表代替完整 BOM。

### 3.2 关键 GPIO 与接口（候选映射，不是可以直接烧录的完整 pin map）

| 功能 | 原版参考 | 要求 |
|---|---|---|
| 内部 I2C | GPIO11 SCL / GPIO12 SDA | 从原图P3/P5和 BSP 交叉核对；ToF 与 ALS 共用时核对总线速率、上拉、电容、互斥和中断 |
| USB FS | GPIO19 D− / GPIO20 D+ | 90Ω差分，保留原生 USB；USB Serial/JTAG 与 OTG 的 PHY 共享关系按 ESP-IDF 验证 |
| 舵机 | GPIO6/7（原厂 M-Bus 21/22） | 用原厂 HAL 的实际 TX/RX/半双工设置；不套用社区 GPIO17/18 方案而不改硬件 |
| LCD/SD SPI | GPIO36 SCK / GPIO37 MOSI / GPIO35 MISO（原图网名） | 原厂 LCD 是否使用特殊 SPI 帧/方向复用以 M5GFX/BSP 为准；新屏若需独立 D/C 必须重新分配，不能把 SD MISO 简单接成 LCD D/C |
| LCD/SD CS | 核对原图和实际驱动 | 独立片选、释放 MISO；并发加锁，SD 插拔不应阻塞实时任务 |
| DVP 相机 | M04 P3/P5 | D0–D7/PCLK/VSYNC/HREF/SCCB/XCLK/RESET/PWDN 全部核对；注意原图网名 CAM_D2…D9 不等于模块 D0…D7 的命名 |
| 音频 I2S | M04 P3/P4 | 保持时钟、数据及 AEC 参考通道；不要根据聊天中的简表随意替换 GPIO |
| 触控 | CTP1，SDA/SCL、INT、RESET | 适配实际控制器及电压；先验证 IRQ、电容多点、坐标旋转 |
| ToF | 新增 I2C + LPn / INT / I2C_RST | INT 优先直连 ESP GPIO；无可用 GPIO 时可评估轮询/扩展器，不能假设支持深睡唤醒 |

原图 M04 P5 已核实 AW9523B `0x58`，P0_0 TOUCH_RST、P0_1 BUS_OUT_EN、P0_2 AW_RST、P0_3 ES_INT、P0_4 TF_SW、P0_5 USB_OTG_EN、P1_0 CAM_RST、P1_1 LCD_RST、P1_2 TOUCH_INT、P1_3 AW_INT、P1_7 BOOST_EN；P0_6/7、P1_4/5/6 图示未连，可候选用于 ToF 控制，需核对软件、上电默认状态、扩展器中断能力。不得将 ToF INT 直接塞到未经验证的扩展器脚并声称可唤醒深睡。

原版内部 I2C 7位地址候选：LTR-553 0x23；L5CX 0x29；AXP2101 0x34；AW88298 0x36；触控 FT6336 0x38（新屏未锁定）；ES7210 0x40；AW9523B 0x58；其他器件以实际地址表为准。SCCB/摄像头地址用具体驱动核实。生成完整地址清单并做扫描测试。

### 3.3 LCD、触控、盖板（20元屏，不允许先画死 FPC）

- 官方320×240屏有效面积约40.64×30.48mm（2英寸4:3计算）。用户最新屏为480×240、22Pin；若同为2英寸，理论2:1显示区约45.44×22.72mm，但实际尺寸/屏比例须供应商确认。不能沿用原屏外框或默认SPI。
- M04 P5 原厂 LCD1 10Pin：1 GND，2 SPI_MOSI，3 NC，4 SPI_SCK，5 LCD_CS，6 LCD_RST，7 SPI_MISO，8 VDD_3V3，9 VCC_BL，10 GND。CTP1 8Pin：1 VDD_3V3，2 GND，3 I2C_SYS_SDA，4 I2C_SYS_SCL，5 TOUCH_INT，6 TOUCH_RST，7/8 NC。**这只是原厂接口，不是20元东芝屏的接口。**
- 获取用户20元22Pin TFT屏完整商品型号、LCD 控制器、接口模式（SPI/8080/RGB）、FPC 针数/间距/接触面、引脚表、电平、背光 LED 电流及正向压降、CTP 控制器和尺寸。优先 SPI 屏；若仅 RGB 并行，必须提交 GPIO/外设资源冲突评估（LCD_CAM 资源与 DVP 相机、内存带宽等），不盲目沿用原版。必要时请用户选择另一块可用 SPI 屏或批准不同架构。
- 已包含电容触控的总成不重复购 CTP；优先原盖板或黑色打印边框首样。额外定制的 CG 丝印盖板不能未经测试叠加在原触控玻璃上。摄像头透明区、ALS 可见光区、ToF 940nm 透光区、左右 MIC 声孔互不遮挡。盖板、OCA、ITO、LCD 厚度分别建模；避免盖板与屏/镜头硬接触。
- 保留原背光控制逻辑，实际驱动按屏 LED 参数选择；锁屏时关背光而不是仅显示全黑，恢复时正确唤醒 LCD/触控。亮度标定见§7。

### 3.4 OV5640 DVP AF（原 J2 重建）

用户已找到与21mm MIPI版规格近似的 DVP AF 模组，固定选 DVP，不能只凭“24针 OV5640”购买。ESP32-S3 无原生 MIPI CSI-2；不加桥接芯片、不新增相机。要求供应商提供 DVP 模组的具体 pinout/VCM 控制、电源需求和机械图。

M04 P5 的原厂 J2（AFC34-S24FIA-00 候选）映射已核实：1 GND；2 VDDCAM_3V3；3 D4；4 D3；5 D5；6 D2；7 D6；8 PCLK；9 D7；10 GND；11 D8；12 CAM_MCLK（X2独立20MHz、串51Ω）；13 D9；14 VDDCAM_3V3；15 DVDD；16 HREF；17 PWDN（原下拉）；18 VSYNC；19 RST；20 SCL；21 AVDD；22 SDA；23 GND；24 NC。**D2…D9 是原厂网络名称。** 新 DVP 的24针、顺序、电源和时钟即使看似相同也不得直接对插。

实施：`docs/camera_pinmap.csv` 逐针比较原 J2、目标相机和 ESP GPIO，验证接触面与方向。确定是否模块内部自带 AVDD/DVDD/IOVDD/AF 稳压、是否要求新 LDO；原厂 PMIC 输出不能假设适用。XCLK 优先核对模组 20/24MHz 等实际要求；若保留原 X2，确认驱动无需 GPIO 输出；若改 GPIO XCLK，先审查资源。加去耦、适当串阻与测试点，保证上电时序。AF 使用 E04 中实际支持的接口和模组 VCM；先验证 AF 初始化、最近对焦距离、20–30cm 清晰度，再启用。

软件采集：默认 QVGA/VGA JPEG 或模型需要的低分辨率，单/双帧缓冲按内存实测；500万像素拍照为按需任务，避免持续高分辨率。高分辨率图像仅在可用 PSRAM 和驱动支持通过后开启。传图按需使用USB FS或Wi-Fi/SD，USB CDC带宽和实时性需验证。不要用未经测试的 DMA/PSRAM 模式声称并发稳定。

### 3.5 ALS + VL53L5CX（贴片）

正面从左向右：MIC-L / LTR-553 / OV5640 AF / VL53L5CX / MIC-R。L5CX 包络 6.4×3×1.5mm；ALS 料号保留，封装按实际手册；相机镜头参考 8.5×8.5×5.07mm，但格士得实际尺寸优先。先完成正面堆叠与走线检查，不能以二维图断言无碰撞。L5CX 必须直接焊在 Core PCB 的正面光学区域；若无法满足盖板距离，先调整 PCB/壳体局部高度并报告，不自动改成大模块。

L5CX 供电采用 DS13754 Fig.5 的 3.3V/3.3V 参考：

| Pad | 信号 | 处理 |
|---|---|---|
| B1/B7 | AVDD | 3.3V，4.7µF/6.3V近端去耦 |
| A4 | IOVDD | 3.3V，100nF/10V近端去耦 |
| C4/C3 | SCL/SDA | 内部 I2C；Fig.5 的2.2k上拉为参考值，先计算与原有并联后的等效阻值及总线电容；不要重复堆上拉 |
| A5 | LPn | 47k上拉参考，优先主机控制，核实上电默认 |
| A3 | INT | 47k上拉参考，按驱动电平/中断模式实现 |
| A1 | I2C_RST | 47k下拉参考，可主机控制；仅复位通信接口，不是整颗传感器复位 |
| C2 | RSVD6 | 按Fig.5 47k上拉 |
| C5 | RSVD5 | NC（按实际最新原图） |
| A6/A7/C6/A2 | RSVD1…4 | GND（按Fig.5） |
| C1/C7/B4 | GND/THERMALPAD | 地；按原厂推荐焊盘、钢网和热焊盘工艺 |

以上取自本轮已截图核对的 DS13754 Rev13 第8页。封装编号、Pin1方向和 land pattern 必须再对照实际订购料号的机械图，不仅根据表格建库。保留 DNP 上拉/测试点选项；禁止把 VL53L8CX 或 TMF882x 直接焊进 L5CX 未核实的 footprint。光学封装按厂商回流、洁净、MSL、保护膜/揭膜时机与贴片服务规则处理，不对光学窗口涂胶或清洗剂；取得嘉立创对特殊光学件的支持与报价后再下单。

AN5856 要求核对 940nm 窄带透过率（参考 >87%），玻璃涂层、气隙、发射/接收光学中心、开口尺寸和遮光垫；光学中心距离4mm，不能把几何中心当光学中心。先以小气隙为目标，用 AN5856 的公式和实测堆叠计算两个窗的开口，不照抄 L7CX 的尺寸/气隙规则。装配后做串扰校准、目标距离和视场测试，保留校准数据于 NVS。无合格红外玻璃时首样使用独立开窗/合适透光材料，而非穿过普通黑油墨测距。

ALS 只做环境照度，不需要设5–10cm检测距离；关闭 LTR 自身主动红外接近功能（需保留驱动配置），避免与 ToF 干扰。测屏幕亮暗对 ALS 的影响、灯环干扰及遮挡；根据环境照度滤波和映射背光。

### 3.6 microSD、存储与音频/传感器

保留 M04 U11 microSD SPI：MOSI/SCK/MISO 与 LCD 共享，独立 TF_CS、卡检测 TF_SW、VDD_3V3_SD；核对 CS 拉电平及读卡时屏幕总线复用。软件资源目录可含 `assets/`、`models/`、`capture/`、`logs/`、`audio/`。Flash 保留固件和关键模型，PSRAM 做实时缓冲，SD 仅文件存储；不得把 SD 当作映射 RAM 或实时 swap。缺卡/坏卡时机器人仍可启动、动作与手势可用。写入日志使用低优先队列、异常拔卡处理，避免挡住舵机任务。

保留 ES7210/AW88298 原电路及双 MIC；确认底部/顶部声孔与原厂胶垫匹配，扬声器独立音腔和 MIC 遮光/防尘，处理舵机噪音。IMU/磁力计标定在最终组装后做；RTC、按钮、扩展接口复用。不要删除原厂电池管理或安全关机功能。

### 3.7 Core 物料与独立采购清单

| 类别 | 数量/选型 | 处理 |
|---|---|---|
| PCB SMT | ESP32-S3、W25Q128JV、ESP-PSRAM64H候选、AXP2101、SY7088、LMV331、BM8563、AW9523B、ES7210、AW88298、双 MEMS、BMI270、BMM150、LTR-553、L5CX、晶振/天线/阻容 | 逐页完整 BOM、库存/封装/交叉检查；Core 优先 SMT |
| 显示总成 | 用户已选 IPS+CTP 1套（20元） | 独立 FPC 插接 |
| 摄像头 | 格士得 OV5640 DVP AF 1颗 | 独立 FPC 插接、定位槽 |
| 声学 | 1W扬声器 1颗 | 阻抗和音腔匹配 AW88298，按实物选尺寸 |
| 连接件 | LCD/CTP/CAM FPC、USB-C、microSD、M-Bus 2×15（高度实测）、Grove、按键 | 明确焊接面与装配方向；可手焊部分不重复计贴装 |
| 结构 | CG盖板/原屏盖板、黑边框、镜头/ToF/ALS窗口、遮光垫、MIC泡棉 | 按机械试装；不定制未定尺寸玻璃 |
| microSD | 已有 | 不再采购 |

## 4. Body：逐块原版 PCB 的保留及修改（优先原厂功能）

### 4.1 板级实施矩阵（本次核对 M05–M08 实际原理图）

| 板/原件 | 原版关键电路 | 修改指令 | 保持不变 |
|---|---|---|---|
| Adapter — SCH_Adapter.pdf | CON3电池；FH9261-G3Z及Q1/Q2低侧保护；CON4七针；S1/S2串行舵机接口 | 原则零改；核实原电池保护板是否重复、保护阈值及导线/连接器电流额定；不得跨接B−与系统GND绕过保护 | 连接器、VM、Servo_SIG、USB触点、LED、原板框 |
| Power — SCH_Power.pdf | U1 TPS61088、Q3 AP20P30Q、Q4 S8050、U2 INA226、R18 10mΩ、Q5 LP3218DT1G、U3 PY32L020、U4/U5 SN74LVC1G125/126 | **新增 TPS2117候选，外部USB_5V支路限流和实际供电状态检测；重核 TPS_EN、VM_EN及电池支路。** 详见4.2 | 原升压、采样、UART转换、Grove、IR发射、Touch接口、M-Bus功能 |
| Ring — SCH_Ring.pdf | USB-C 16P，Rd×2（5.1k），F1 2A/6V，TP1 GND/TP2 DP/TP3 5V/TP4 DM | 原则零改；确认滑环接触电阻、载流、瞬断、USB FS信号；未验证时限制输入至安全额度；超过额定须提出替代方案 | 原几何及旋转触点、接口、保险丝；不直接改大F1 |
| Touch — SCH_Touch.pdf | 12×WS2812C、Si12T（0x68）、ST25R3916（0x50）、IRM56384、8Pin FPC及NFC天线 | 原则零改；仅固件限亮/负载降级；如需重建PCB保持电极与天线几何、匹配并实测 | RGB、NFC、三分区触控、IR接收 |
| 社区 m5-pantilt | 可编辑 KiCad + 制造BOM/CPL/Gerber；UART/PWM选配 | 仅作为实际可编辑工程和布线参考；与原Power逐网对照，不把其当原厂替代件直接烧录；若用作载板必须把缺失功能与接口补齐 | 原文件只读归档，独立fork；未授权不简化原厂功能 |

原厂 PCB 可编辑源若未公开：按 M05–M08 分别重建原理图和板框；原板布局、NFC天线、触点几何无法仅由PDF还原，获取实物、CAD或尺寸文件后再做生产布局。**不是必须增加新PCB，优先在既有 Power 板区域修改；原厂四板是否全部制板取决于实际复用/购买方式，但所有功能必须保留。**

### 4.2 Power 板电源差异设计（最小修改，候选不是已验证原理图）

原图 U1 TPS61088 输入为 BAT+，输出带 C7 220µF、C8 470µF 后经 Q3 向 VM 供电；U3 IO1 输出 VM_EN，经 Q4 驱动 Q3。原 U1 EN 网络 `TPS_EN` 及 BUS_3V3 的 R14 上拉、R13下拉需重新核实电压阈值和控制权。U2 INA226 地址0x41，R18=10mΩ 在 BAT+ 与 BAT_IN 之间；Q5 连接 BAT_IN 与 CON4 电池端。不要把 INA226 误当作整个Hub或舵机外部支路电流计；确认实际采样方向和双向电流路径。

建议将 U1 输出、Q3 前的原电源网拆名为 `BAT_BOOST_5V`，在 Q3 之前加入 U_NEW_BODY_MUX（TPS2117候选）。`USB_5V` 从 CON1/CON4 原外电网引出，经独立限流/阻断与验证的源额度控制后形成 `EXT_SERVO_5V`；两路接 mux，输出 `SERVO_PRE_SW` 接 Q3，Q3 后保持原 `VM`。原 C7/C8 保留升压稳定所需位置，mux 输出和 VM 新增电容按 inrush/切换、舵机回馈和稳定性测试决定，禁止直接挪用大电容。U1不需要时通过经验证的 EN 控制降低待机耗电；严禁未检验关断反向通路即将电池与外电并接。

```text
Hub受限5V+USB数据 → Body Ring → Adapter/Power USB_5V
                              ├─ Core J6/VUSB → 原PMIC输入路径 → 逻辑/充电
                              └─ 外电限流开关 → EXT_SERVO_5V ───┐
Body 1S电池 → 原保护/采样 → BAT+ → TPS61088 → BAT_BOOST_5V ─┤
                                    Body TPS2117（择一，不叠加）→ Q3 → VM → 两舵机
Core AXP2101 BAT ↔ 原 M-Bus VBAT/BAT+（实测确认，禁止误接5V）
Core ESP32-S3 → 原I²C → INA226/PY32L020 → 电源状态/VM_EN/候选MUX控制
```

- 实际 USB_5V、Core J6、M-Bus VBAT/BUS_OUT 在装配版本中的连通性必须从两端原图、实际装配和通断测试三方确认。Power 图 BUS1 与通用Core引脚图存在未连接/注释差异，禁止只按引脚编号接电。`USB_5V` 不等于 `BUS_5V`（可能是Core升压输出），不允许从后者给外电选择器冒充外部供电。
- TPS2117 只选择一路；不能把 4.5W PC 电源和电池加起来形成任意输出。其4A额定不是可编程限流值；必须有适合实际电源/线缆/触点的支路限流。查最新手册 PR1/模式、状态输出、break-before-make、反向电流、热阻与启动条件，绘出真值表。禁止按旧答复凭封装尺寸直接建 footprint。
- 原 PY32L020（U3）I²C 0x6F默认/0x71可选；IO1=VM_EN、IO14=RGB，其他图示未接不意味着公开固件已支持控制。先查 M5IOE1/BSP API 和从机固件授权；能可靠控制才分配 MUX_SELECT/BOOST_EN/EXT_OK。否则优先保留原 IO 功能，用原芯片可验证协议或已有 Core GPIO/扩展接口；必要修改作为明确阻塞，不能假定从机固件存在或加第二MCU。
- 低功率模式默认外部舵机路径关闭，电池仅在电量及放电安全允许时供运动；有充足额度才启用外部舵机。若外部供电不足，在发出运动指令前切换，等待升压稳定/状态确认，不能依靠电压已经崩溃才切换。硬件限流和关断优先于软件；切换失败默认 VM_OFF。切换中避免舵机再生电压、通信反供电及舵机复位后误动作。
- 500–550mAh只确定容量目标，电芯、保护板、连接器、线径需按低SOC最坏输入电流实测。SCS0009参考两颗堵转约7.68W@4.8V，3.2V、85%效率电池约2.82A，实际留余量。高倍率候选持续≥3A，峰值≥4A，仅在厂家规格和测试满足时采用；不合格则限制运动，不强行更换或并联电池。不得进行长时间堵转测试。
- AXP2101 仍在 Core，充电与放电电源为 Body 一块电池，不另设第二个充电器或电池。原 Core P1 TS 是固定电阻分压参考，不能据此声称已具备真实电芯温度检测；核实实际电池NTC及保护，若原方案不足要补可验证的温度保护路径，否则停止充电/制造放行。电池 SOC 与充电策略见§7.6。

### 4.3 原厂与社区源工程执行步骤

1. M05–M08 原件分别归档，建立 `body_adapter_netmap.csv`、`body_power_netmap.csv`、`body_ring_netmap.csv`、`body_touch_netmap.csv`。字段包含原位号、引脚、网络、额定、装配位、改后网、理由及证据。核实原版机械结构再确定分板/线束，不改变光带、NFC、轴承和接口位置。
2. D05 中 `pcb/m5-pantilt-v1.0/m5-pantilt.kicad_sch`、`m5-pantilt.kicad_pcb` 以及实际 `.kicad_pro` 为社区可编辑参考；D06 为原版制造输出归档。比较 MAX3485 特殊用法及 R13/R14 等装配选项，不能将 RS485模块直接当 TTL 总线。原厂 U4/U5 半双工为优先电路。禁止并接TX/RX、禁止用不同 GPIO 版本不改固件。
3. 原厂 Power 的 CON4：1 USB_5V、2 USB_DM、3 USB_DP、4 GND、5 Servo_SIG、6 VM、7 电池端（Adapter标BAT+，Power经Q5/R18连接；以逐网核实为准）。Power CON1与Ring对应4线。保留接口，验证每一针、方向及电流额定。Touch FPC 两端图的引脚排列反向，实物确认排线接触面与Pin1，不凭编号对接。
4. 两舵机先逐颗核对ID、实际协议和速度；参考 SCS0009 ID1/2、1Mbps，机械中位、反馈、角度限位从实测获得。原厂360°无限水平旋转、90°俯仰并非普通市售SCS0009保证；若不匹配，保留原厂设计源及机械安全限位，并标记功能差异，待用户确认，不自动采购新舵机。
5. 交付 `docs/pcb_change_register.csv`，每行 `board,source_file,page,refdes,old_net,new_net,action,reason,verification,status`，action 只用 KEEP / MODIFY / ADD / DNP_PROPOSED（后者须用户批准）/ BLOCKED。输出 netlist diff、BOM diff、板框 diff；社区可编辑工程在独立分支修改，原厂仅PDF者清楚标记 RECONSTRUCTED。

## 5. Hub：双输入、USB有线数据、无额外算力

### 5.1 外部接口及机械

尺寸60W×64D×22H mm目标；PCB约56×60mm候选，需实测连接器、隔离距离与机械装配。后侧PC-C（UFP，5Gbps）、PD-C（受电-only），左侧A1（5Gbps）和A2（USB2），前A4键盘口（USB2），右A3隔离口（最高USB2 HS）。内部一根短 USB 线连接 Body 固定底座USB-C，数据+受限5V，滑槽只作机械固定。原Core自身USB口只作独立调试：若原J1/J6并联，禁止两个Host同时插；需明确切换/互锁或机械提示，不允许并联双Host。USB-C下行口若为实际可插拔C口，须实现正确Source CC/VBUS attach检测和供电广告。

### 5.2 五个下行设备的数据拓扑

```text
PC-C（USB3 UFP） → GL3510 四口
  port1 → 左 A1 USB3/USB2
  port2 → 左 A2 USB2
  port3 → 前 A4 键盘 USB2
  port4 → CH318T 上位机模式
            ├ 非隔离 USB2 下行 → 内部短线 → Body Ring → Core USB FS Device
            └ 隔离耦合链 → CH318T 下位机模式 → 右 A3 隔离 USB2
```

沁恒官方 H11 明确上位模式提供1个USB2下行，下位模式提供2个；实际参考图/strap、枚举树、端口供电、隔离电源和是否可与GL3510级联须逐项验证。下位机未用口按数据手册处置。不要把CH318T说成5Gbps隔离器，也不要假设已有一颗即可完成完整隔离；核对库存，通常需要2颗及耦合件。隔离两侧地、电源与屏蔽均按隔离等级设计，不跨接。无认证前不宣称医疗级/安全隔离。若 CH318T 拓扑实测不成立，采用独立USB2 Hub级联分出内部端口并重新核价，保留全部外部端口，不用 Wi-Fi 代替已锁定的有线功能。Wi-Fi 仍可作为并行的可选应用通信，不增加USB Host芯片。

### 5.3 供电拓扑（两种工作模式必须实现）

```text
PC-C VBUS → CC/实际枚举供电能力识别 → 上行输入限流/阻断 → PC_5V ─┐
PD-C → CH224K 受电（有效协商）→ 4A级Buck → EXT_5V ────────────┤
                                      Hub TPS2117（外电优先） → HUB_5V
                                        ├ Hub芯片与端口供电/隔离电源
                                        └ 机器人支路限流 → Body USB_5V
```

- 外电限制≤20W；CH224K真实协商9V，按实际 9V/2A 或2.22A；降压后5V进入 mux，绝不把9V接TPS2117。低电压或PD未成功时以实际5V额度运行，Buck 需验证5V输入的压差/旁路行为；必要时采用合适buck-boost或明确禁用该档，不自动提高功率。
- PC输入能力按CC的默认/1.5A/3A声明、USB枚举及挂起规则、线缆和Host实际供电限制确定；2.5W USB2、4.5W USB3是适用配置下常见上限，不是插入瞬间可无条件取用。Hub控制器的bus-powered/self-powered描述符和每口电源管理需符合实际模式；必要时限制端口启用或重新枚举。15W只是5V/3A已声明的场景，不承诺所有电脑。
- 双输入TPS2117为4A电源选择，不是输入限流器，不把两路功率相加。按datasheet选择优先级、欠压阈值、滞回、状态，验证热/压降/反灌及切换瞬断。若切换不能保持USB稳定，明确要求外电切换前安全卸载高耗电存储，改进并重新测试；不得宣称无感切换已实现。
- 外设优先必须有硬件预算：按当前输入额度保留Hub自耗、声明的外设电流及余量，再限制机器人支路；在低额度下可以关闭部分高功耗端口或机器人支路，不能保证全部同时工作。支路电流限制、软启动、欠压关断、故障恢复需要电路级验证。固定限流不足以动态知道外设消耗；使用CC档位/外电PG和可验证的限流/状态逻辑，或保守固定功率分配。不新增独立 MCU。
- Core 不能凭收到5V推断有15W。定义 `source_mode`/`robot_budget_mA` 合同：优先用合法USB设备配置/供电能力、Hub已验证的状态传递机制（例如已有可读管理接口或经核实的PC Agent读取），无法可靠传递则使用最保守模式，需用户明确允许增强模式且硬件限流兜底。不得虚构 GL3510/CH318T 可直接读整个Hub功率或把I²C穿过USB线。Body电池补峰只保证其独立舵机支路，不可向Hub/PC反向供电。

| 输入模式 | 机器人策略 | 外设/充电 |
|---|---|---|
| 默认/USB2低额度 | 仅可用逻辑功能；不足时由电池本地运行或关闭机器人支路 | 外设按额度，禁止充电/电机外电 |
| USB3 4.5W | Core低功耗、ToF/触摸按剩余功率；电池可承担受限运动 | 默认禁止充电，SSD不保证 |
| 7.5W | 限运动及摄像头并发；电池仅在安全时补峰 | 余量经过验证才充电 |
| 15W | 可启用外电舵机，仍限制双轴峰值 | 正常外设按预算，充电最低优先 |
| 外电18–20W | 约16–18W可用（效率示例，实测为准） | 负载总额受限，舵机堵转和硬盘满载不保证同时 |
| 断开Hub | 电池供机器人本地运行 | 不对Hub输出，不充电 |

### 5.4 选型/复用及预算

| 模块 | 候选/来源 | 实施 |
|---|---|---|
| GL3510 | H01完整后缀和参考设计 | 4口，只有A1需SuperSpeed；按真实资料配置未用SS端口 |
| PC-C CC/高速MUX | H02/H03 HD3SS3212、TUSB320候选 | 双插向、CC/电流识别，90Ω，正确VBUS检测 |
| 隔离 | CH318T×2，H07/H11，C42387966候选 | 完整耦合、两侧独立3.3V/5V按参考电路，隔离端口独立供电 |
| 电源选择 | TPS2117×1，H12 | 外电优先，禁止反灌，真实订货封装 |
| PD/Buck | CH224K+4A级Buck候选 H04/H05 | ≤20W，核对输出电流、热和转换效率 |
| 限流 | TPS2553等 H06，按真实额度选 | PC输入/机器人支路和各外设适当分配，3A级总输入不能靠单颗低额定限流器 |
| 稳压、晶振、USB保护 | 参考原厂图 | 低压轨、ESD、滤波、去耦完整；不堆无必要器件 |

优先对比成熟USB3成品板复用（验证电源改造/隔离/端口配置）和GL3510自研4层。保留高速原布局，不飞线延长SS差分。新设计需有可合法复用的参考资料和配置支持；缺失则BLOCKED。50–60元首样目标包括外壳和板；新增TPS2117、第二颗CH318T、耦合和限流、贴装可能超标，真实报价前不保证。详见§8。

## 6. PCB 和机械实现

| 板 | 层数建议 | 布线与制造 |
|---|---:|---|
| Core | 4层 | 推荐 L1信号 / L2连续GND / L3电源与必要信号 / L4信号；射频、Flash/PSRAM、DVP、USB、音频参考地与天线禁布遵循 E01/E02；光学面空间优先 |
| Body | 原板层数/Power 2层候选 | 连续回流，舵机电流与逻辑地路径合理；高电流铜宽按电流/温升计算；不跨分割地布信号 |
| Hub | 4层（或复用成品） | 5Gbps USB3 和 USB2 均按制造商层叠控制90Ω差分阻抗；连续参考地、少过孔、避免不必要 stub；方向切换/AC耦合/ESD 按芯片资料；隔离区按器件规范 keepout |

四层不是逻辑必需，但在 54mm 裸ESP32-S3+RF/存储与5Gbps Hub 的密度下推荐。1.6mm 免费打样条件需实时报价且机械匹配；Core 若需1.0/1.2mm应优先满足堆叠和连接器高度，不为了免费券强行加厚。Hub 4层可与 Core 同批比较拼板，但不同设计/阻抗/工艺可能增加费用，分别列价。PCB 制造文件需：Gerbers、钻孔、层叠、阻抗说明、板框、装配图、BOM/CPL（带制造商料号/立创编号/装配面/DNP/旋转角度）、ERC/DRC 报告。未确认光学 LGA 贴装前只导出 DRAFT。

### 6.1 结构原件与修改

官方结构文件候选（获取 M12/D08 后验证实际文件名）：`StackChan-Base.stl`、`StackChan-BaseCover.stl`、`StackChan-BearingFixture.stl`、`StackChan-LightGuideBar-A.stl`、`StackChan-LightGuideBar-B.stl`、`StackChan-MainBody.stl`、`StackChan-ServoArm.stl`、`StackChan-ServoBody.stl`、`StackChan-ServoCover.stl`、`StackChan-ServoSideCover.stl`。另参考社区 `shell_SCS0009`、`feet_SCS0009`、`bracket_SCS0009_f/b`（如实际选用舵机匹配）。

官方整机 54W×61.5D×70.5H mm；Core 54×54×15.5；Hub 60×64×22 目标，组合高度约92.5mm（未扣滑槽嵌入高度）。以原 DXF/STL 的孔位和实际零件模型为准，不直接从图片估坐标。机械交付建议 FreeCAD/STEP 可编辑源+STL，记录单位/原点/修改参数；在获取原始 STL 后生成不可变副本。只修改相机槽、正面光学窗口、PCB固定点、声学结构、舵机支架（如真实型号不兼容）及底部 Hub 滑槽。保留可拆 Core 与原厂外观；不自行放大尺寸或增加外接相机。

先做 Core 纸模/局部3D打印试装：LCD 模组外框厚度、触控玻璃、摄像头 AF 镜头和排线弯曲半径、ToF 光窗间距、MIC/扬声器、USB/SD 插拔、M-Bus叠高、固定柱和天线净空。再做舵机支架、轴承和旋转扫掠试装；Hub 做 USB A/C 插头外壳干涉、隔离区、散热、短线弯折测试。候选 50×50 Core PCB、56×60 Hub PCB 不是最终板框；从实际测量生成 `mechanical/fit_report.md`。原厂无限旋转为保留目标，但普通SCS0009实际能力可能不满足；此差异必须报告并按实测限位，不能宣称已实现。

## 7. 固件与 PC Agent 实施（不增加计算板）

### 7.1 软件复用顺序

1. 优先使用 M13 原厂固件 + M14 BSP + M15 显示/触控作为母版。实际 clone 后列出构建入口、目标板、ESP-IDF 版本、submodule 和依赖；先构建未修改的基线并记录日志。找不到公开源码或依赖则列明阻塞，参考 D01 的社区实现，不把两套固件直接混编。
2. 建立自制硬件 `board_rev_d` 配置（名称为本项目建议，不是原厂已有文件），保留原版表情/屏幕、音频、运动和外围初始化，新增真实 pinmap；仅替换摄像头、ToF/ALS、Body HAL、USB/充电策略和 PC 联动。
3. D09 的 JS 标定驱动可作为协议与算法参考；如果以 C/C++ ESP-IDF 为母版，应在 C++ HAL 实现等价 raw 标定逻辑，不能直接引用 JS 作为 C 驱动。M13 若含官方云/App 代码，只替换相应业务通道，不破坏硬件初始化。无必须的官方 App 认证依赖。
4. 软件层建议如下（根据真实仓库目录落位，不重复构建原来已有模块）：

| 功能模块 | 源码来源 | 修改/新增交付 |
|---|---|---|
| Board HAL | M14/M15/E14 | board_rev_d、pinmap、设备初始化、错误状态 |
| Display/Touch | M13/M15 | 实际屏控制器、背光控制、触控映射 |
| Camera | E04/M14 | OV5640 DVP、AF、JPEG、capture on demand |
| ToF | E07 | ULD 平台层（I2C read/write、delay、分包）、校准、阈值中断 |
| Gesture | 新增；E11/E12可选 | 深度矩阵算法、状态机、轻量静态识别，不依赖Hub |
| ALS | M14/M15 或真实 LTR 驱动 | lux、滤波、自动背光、关闭主动PS |
| Servo | M14、D03/D09 | 实际协议、半双工、限位、堵转/断线保护 |
| Audio | M13/M14/E13 | 双MIC、回声参考、AFE/VAD、语音服务 |
| Storage | E14 | SDSPI/FatFs、日志和按需图片保存 |
| Connectivity | M13/D10/D11 | USB CDC主链路、Wi-Fi可选配网/重连、PC Agent事件 |
| Power | M14/M04/M06 | 外电/电池状态、20–80%充电、Body电源选择、舵机功率限制、背光 |

为避免硬件还没到位便重写全部 firmware，先在用户已有的 XIAO ESP32-S3 Sense 或其他可用 ESP32-S3 板测试 ToF ULD（若有 ToF 评估硬件）、ESP-DL 静态手势、OV5640 驱动（仅接口实际匹配时）。测试板和目标 Core 的 PSRAM 类型、引脚、摄像头和内存条件可能不同，不把测试板结果当目标板成绩。无需专门购买新开发板。

### 7.2 本地手势算法及事件定义

L5CX 默认待机 4×4/5Hz 候选，交互阶段 8×8/15Hz，快速动作可测试 4×4/30–60Hz（按 ULD 支持的分辨率/模式/积分时间约束设置）。先使用 ToF 阈值中断或低频轮询，不把屏幕待机等同于 ESP32 deep sleep；普通 Wi-Fi 连接/通知/语音是否持续在线需要任务级电源管理。睡眠时只有在明确中断唤醒及传感器保持供电支持后才启用。

原始数据包括多区距离、状态、信号质量/有效目标数（以 ULD 返回结构为准）；使用有效区域而非简单平均全部64格。按传感器实际方向标定矩阵坐标、排除固定桌面/背景、选择最近连通目标区域；计算加权质心 (x,y)、中值 z、面积、轨迹和速度；必要时轻量滤波。以 50–100mm 作为接近唤醒区域、200–300mm 作为主要手势区域；在进入/退出阈值、有效区域数、去抖时间、动作最小位移、置信度上做参数化，近区触摸/唤醒和远区动作避免重复触发。设置退出滞后（例如唤醒退出150mm），测试从远处手势区进入时的交互策略；电脑锁屏则禁止唤醒优先级反转。

| 事件 | 初步检测逻辑 | 说明 |
|---|---|---|
| `presence.near` | 近区有效目标连续 N 帧 | 屏幕唤醒，不立即执行快捷键 |
| `gesture.swipe_left/right` | 质心水平位移超过阈值，纵向变化受限 | 方向按用户视角标定 |
| `gesture.swipe_up/down` | 质心垂直位移 | 同上 |
| `gesture.push/pull` | z 连续变化，结合目标面积与轨迹 | 排除单帧跳变 |
| `gesture.hover` | 位置/距离稳定并超过停留时间 | 确认/激活 |
| `gesture.cancel/none` | 无有效目标、冲突或超时 | 不发出误操作 |
| `gesture.pose_*` | 可选 ESP-DL 轻量分类；ToF 触发后按需取图 | 张手/握拳等需使用模型真实支持的类别；不声称 ToF 8×8 能区分单根手指 |

仅识别用户定义的指令集合，默认只发事件，由 PC Agent 做映射；不因检测置信度不足执行危险或不可逆操作。一个挥手只触发一次，设置冷却/重新武装条件。初始阈值为待标定参数，不伪称准确率。采集标注数据集：5/10/20/25/30cm、左右手、日光/夜间、桌面物品、玻璃装配前后；保留正常无手背景和负样本；回放测试输出混淆矩阵、误触发次数/小时、端到端延迟。ToF+OV5640 简单融合只需时间戳与触发关联；真正空间配准如有需求再标定相机内外参，当前不做复杂三维重建。

### 7.3 屏幕状态机

| 状态 | 背光 / 屏幕 | ToF/相机/语音 | 进入和退出 |
|---|---|---|---|
| `ACTIVE` | 环境光自动亮度 | ToF交互频率；相机按需；语音按用户配置 | 解锁、交互、通知 |
| `DIM` | 5–10%初始值 | ToF低频近区；相机停止连续采集 | 30s无交互候选；手进入近区或通知返回ACTIVE |
| `PC_LOCKED` | 背光关闭，可发LCD休眠命令 | 停止手势操作；按用户隐私/语音配置处理相机MIC；近区/通知不得开屏 | PC锁屏优先，解锁恢复 |
| `OFFLINE` | 本地待机策略；最近PC锁定状态持久/安全保守 | 本地唤醒及运动安全，不执行PC快捷指令 | PC Agent断开、重连后同步锁屏状态再进入ACTIVE |
| `FAULT` | 显示错误（若PC锁屏则仍不亮） | 停止异常舵机，不影响USB外设 | 电压/过流/设备异常，显式恢复 |

状态优先级：硬件保护始终最高；显示控制 `PC_LOCKED` 高于通知、近区、触控。锁屏事件来源 PC Agent（Windows 会话锁定/解锁通知，具体 API 按实际 OS 实现）；不可用时不伪造 PC 状态。Wi-Fi 断线时定义超时和本地降级，不把断开直接解释成锁屏。亮度曲线首样可按 `clamp(10 + 30*log10(1+lux/10), 10,100)`，使用实际光感和PWM实测校准、平滑和迟滞，夜间降低最小亮度，避免屏幕自身光照导致正反馈。不得将此曲线当作实测最优参数。

### 7.4 任务优先级及资源预算

- 高优先：舵机/电源异常处理、低延迟输入；中：ToF采样、手势状态机、音频帧；低：画面渲染、SD日志、图片传输和视觉推理（真实优先级通过 trace 调整）。I2C/SPI 共享总线互斥；单次 I2C 传输和 ULD 初始化不能长期阻塞实时运动。
- 4×4/8×8 输出本身计算量小，但 ULD 有启动固件、通信缓冲、栈/堆需求，记录真实 Flash 占用、最大内部堆块、PSRAM、栈余量及 I2C 吞吐；仅开启必要输出字段。模型在 ESP32-S3 的性能需以实际 Quad PSRAM 测试，不直接引用 Octal 测试的 FPS。
- OV5640 不持续全分辨率；低分辨率或 JPEG 采集按需进行，图像处理与 SPI LCD/SD、Wi-Fi、音频同时运行时记录 dropped frames、任务延迟、温度和功耗。失败时降低采样率/图像尺寸、关闭非必要静态模型，不自动采购 NPU。
- 自定义模型或完整 LLM/STT/TTS 可使用 PC/远程服务；基础接近、动态手势、屏幕与舵机脱离 PC/Hub 仍工作（电池供电能力通过验收后）。

### 7.5 PC Agent 最小接口合同

优先复用 D10/D11 或 M13 已有传输层。新增应用协议只需版本化事件，以下为本项目初步合同（并非原厂已有接口）。局域网发现、认证配对、断线重连、心跳、序号和幂等；不对公网开放默认控制端口，不提交 token/Wi-Fi 密钥，不记录敏感通知或音频原文。

```json
{"v":1,"type":"pc.session","seq":17,"payload":{"locked":true}}
{"v":1,"type":"pc.notification","seq":18,"payload":{"id":"local-42","priority":"normal"}}
{"v":1,"type":"robot.gesture","seq":55,"payload":{"name":"swipe_left","confidence":0.85}}
{"v":1,"type":"robot.status","seq":56,"payload":{"display":"DIM","external_power":true}}
```

实际置信度数值必须由算法定义/标定，上例仅展示格式。PC Agent 接收手势并映射到用户配置的媒体/快捷键操作；锁屏时不发送可执行指令。USB CDC 作为默认有线传输；Wi-Fi为可选并行通道。按§5.2实现；GL3510及CH318T不是AI计算器，不假设其提供功率遥测。

### 7.6 电池管理与协调（新增软件合同）

不增加协调MCU。Core 复用原 M5 BSP / M5Unified AXP2101 驱动，结合 H15 核查充电使能、终止、输入电流限制、SOC接口；仅一个组件拥有PMIC配置写权限。INA226按10mΩ真实阻值校准、记录正负方向及电流积分，验证Core AXP2101 电量计是否遗漏外部升压负载；若误差过大先建立可靠SOC估算与校准，不默认单靠电压判断20%。20%/80%为策略阈值，硬件欠压/过温/过流保护始终独立。温度信息失效不得继续充电。

建议抽象 `PowerPolicy`, `PmicHal`, `BodyPowerHal`, `SourceBudget`（实际目录跟随仓库）：

```text
inputs: soc_valid, soc, battery_temp_ok, vbat_ok, source_valid,
        robot_budget_mA, ext_present, servo_busy, body_status, faults
persist: charge_cycle_latched  # 低于20%开始的完整周期，断电重启不误开启
if fault or invalid required sensor: charger_off; servo_off as applicable
if valid_soc and soc <=20: latch_charge_cycle = true
if valid_soc and soc >=80: latch_charge_cycle = false
charge_allowed = latch_charge_cycle AND external_power AND verified_power_margin
                 AND battery_temp_ok AND vbat_ok AND NOT servo_high_load AND NOT fault
set_charger_enable(charge_allowed)  # 按真实驱动方法；默认禁用
select_servo_source_before_motion() # 外电预算足则外电，否则安全电池；不够则停运动
```

这里 latch 在因外设/运动暂时暂停时不清除，恢复有余量后继续至80%。启动时未知历史状态按禁止充电、安全降级处理；低SOC时优先保护电池，不能让电量低于安全阈值还补峰。充电电流初步200–250mA，仅在实际电芯/温度/输入额度允许时采用。充电关闭不等于断开电池电源；外电供Core逻辑由原PMIC系统路径保证，关闭充电后是否仍通过BAT补电必须实测。没有可靠的源额度通信时不自动允许增强充电。锁屏控制显示，不应关闭电池安全监测。

测试：SOC 19/20/21/79/80/81、断线/重启、充电周期暂停恢复、无效SOC、过温、低压、双轴同时启动、电源切换；mock 单元测试与实物电流方向/电量误差测试分别记录。不得声称已经实测。

## 8. 预算与采购执行

以用户原Core 137.50元、屏幕40→20元、L5CX目标50元（≤70元）、光学/外围5元、Body历史100.44元、Hub历史目标55元、线材20元为历史基线：347.94元；额外制造预留100元时447.94元。**这不是 Rev D 完整报价**：旧Body按简化板估价，不含全部原厂Touch/Ring/Adapter功能的真实制造；旧Hub未充分计入双输入切换、第二颗CH318T和全套耦合；Core 22Pin新屏适配、L5CX标准型SMT也可能增加费用。

| 增量 | 暂定处理 |
|---|---|
| Body TPS2117及限流外围 | 历史估算6–13元，仅占位，按实际BOM核实 |
| Body 原厂全功能复用/重建 | 单独核价：原厂已有板按复用成本，重建则列每板、保护、Touch/RGB/NFC/天线、连接件、贴装 |
| Hub TPS2117、输入/机器人限流 | 单独核价，不把4A mux当限流器 |
| CH318T第二颗、耦合及隔离电源 | 仅已有器件计0；库存数量核实 |
| 电池 | 已有且满足倍率/保护/NTC要求计0；否则列替换候选成本，用户批准 |
| 屏、相机、L5CX | 屏20元已提供；其他正式报价；L5CX C3178303，标准型贴装/库存/工艺需核验 |

因此不再承诺447.94元已完成锁价。保持Hub 50–60元、整机500元的目标；超额先比较复用原板、成熟Hub板、同批SMT和合理采购，不删除原厂功能或保护、不额外增加算力。若保留全部功能确实超预算，提交逐项差额供用户选择。

`bom/cost.csv` 字段：`board,refdes,manufacturer,mpn,lcsc,qty_per_unit,min_order_qty,unit_price,batch_cost,owned,assembly_cost,shipping_share,source_url,quote_date,status,notes`。分别列单台和首批现金成本；扣除原预算已包含的裸板/壳体/制造费用，避免重复计价。区分真实报价、用户提供、暂估、未报价。不得自动下单。

## 9. 验收矩阵（以下均为目标，不是已完成测试）

| ID | 验收项 | 实施方法与通过条件 |
|---|---|---|
| V01 | 来源/许可证 | 所用 PDF、代码、机械模型和完整 BOM 可追溯；原厂 vs 社区明确；缺失项记录 |
| V02 | 原理图/PCB | 每页 netmap 核对；GPIO、电源、启动、AF/ToF、M-Bus 不冲突；ERC/DRC 无未解释错误；实际制造层叠及阻抗文件齐全 |
| V03 | 物料和装配 | 精确型号、封装、排线方向、LGA钢网/光学工艺确认；BOM/CPL预览人工检查；完整3D干涉检查 |
| V04 | Core 上电 | 限流稳压台架先单板测短路/各电压轨/启动电流；Flash/PSRAM容量与压力测试；USB下载恢复可用 |
| V05 | 显示触控/SD | 全屏颜色和方向正确；触控坐标/边缘有效；自动背光可全关和恢复；SD读写/拔卡/显示并发不死锁 |
| V06 | 摄像头 | 读取传感器ID；QVGA/VGA/JPEG、AF初始化、20–30cm成像；高分辨率拍照写入SD并能解码；实测内存和延迟 |
| V07 | ALS/ToF | I2C稳定、有效区方向正确；装盖板前后串扰校准；5/10/20/25/30cm近距与手势测试；环境光标定、红外串扰和夜间/日光负样本 |
| V08 | 手势 | 连续采集标注数据，逐类至少30次为初始目标，含无手/桌面物体；输出混淆矩阵、延迟和误触率；建议基础动作识别≥90%、无手误触≤1次/小时为初始目标，达不到记录并调参，不宣称已达标 |
| V09 | 舵机 | 逐颗真实型号/电压/峰值/ID/方向、空载反馈、小角度装配；机械限位、失联停机、双轴启动峰值与电池能力；严禁长时间堵转测试 |
| V10 | Core并发 | 音频、显示、ToF、舵机、相机低分辨率、Wi-Fi/SD 联合运行30分钟候选；无异常复位/持续堆泄漏/舵机失控；记录每任务堆栈、延迟、功耗和降级策略 |
| V11 | Hub数据 | PC-C两种插入方向均枚举；A1协商到SuperSpeed（系统枚举速度/实测传输），A2/A4 HS/FS按设备，隔离口按隔离芯片速度；四口同时连接稳定；内部Core通过CH318T非隔离下行与四个外部A口同时枚举 |
| V12 | Hub供电 | USB协议/角色正确；9V协商成功、5V稳压、各端口限流、外电断开/插拔/上行反灌测试；分别测真实5V母线电流、压降和热状态；隔离两侧不共地 |
| V13 | 外设优先 | 使用可替换测试盘/测试数据：键盘连续输入、存储文件持续读写、机器人双轴重复运动及屏幕/摄像头工作、充电开关；USB不掉线、文件校验一致；受控异常机器人支路先限流/停机，不使其他端口掉电；超额负载不能宣称所有端口无条件工作 |
| V14 | 电池回退 | 拔Hub后本地基本交互/运动；确认锂电保护及温升、低电压关机、插回无反供电；外电不从电池/Boost倒流；单根短线时供电路径实测 |
| V15 | PC联动 | 锁屏关闭背光，通知/手靠近不覆盖锁屏；解锁状态同步；无交互变暗、靠近/触控/通知唤醒，Wi-Fi断线重连、本地降级；快捷指令不重复触发 |
| V16 | 最终结构与成本 | Core可拆、滑槽固定、完整角度运动不碰线/外壳，USB插拔可靠；记录实物外形、重量、预算/实际开支、差异与已知局限 |

| V17 | 充电滞回 | 19/20/21/79/80/81%及重启、暂停/恢复；确认充电禁用时实际电池电流；保护/NTC/SOC失效进入安全状态 |
| V18 | Body电源切换 | 外电↔电池切换前后VM、VBUS、BAT及各支路电流；无反灌、无错误动作，故障默认禁用VM；示波器记录瞬断、舵机回馈及峰值 |
| V19 | Hub双输入 | PC单线各合法额度、外电接入/拔出、PD失败、挂起、短时过载；验证限流、反灌、描述符与设备枚举；不可用档位显式限制 |
| V20 | 原厂功能回归 | Touch三分区、NFC、12 RGB、IR收发、Grove、按钮/RTC/音频/SD、可拆及旋转结构逐一验收；缺失不标PASS |
| V21 | 电池/触点能力 | 500–550mAh电池倍率及保护、电池充电温控、Ring和线束额定、接触压降/温升、低SOC下双轴峰值；记录实际允许模式 |

涉及高电流、电池、异常负载的测试应使用有适当保护的台架、电子负载或短时受控测试，不用用户重要存储设备作为首个负载，也不长时间使舵机堵转。所有实测结果包含日期、仪器/条件、固件 commit、板版本、日志和复现步骤。

## 10. Codex 分阶段任务、文件交付与停止条件

### Phase 0 — 获取并冻结原始资料（立即执行）

- [ ] 检查用户工作区、现有仓库和工具版本，创建独立分支；不覆盖已有文件。
- [ ] 获取 §2 全部可访问的原件；实际 commit/版本/hash/license 写入 manifest。
- [ ] 从 M04/M06/M14/M16 建立原厂逐页 netmap；从 D05/D06 获取 KiCad/BOM/CPL，生成差异记录；从 M12/D08 获取可编辑或 STL 模型。
- [ ] 输出选型/参数缺失清单，优先请求 E16 的商品链接/规格图；没有精确料号继续软件、机械参考、Hub资料检索，但不锁封装。
- [ ] 核对原厂固件与社区基线可构建性；记录真实命令、依赖、日志。

### Phase 1 — 成本锁定与接口合同

- [ ] 依据实物参数确定屏幕和触控、OV5640 AF、电池、舵机、L5CX装配供应；完整料号与来源加入 BOM。
- [ ] 完成 Core pin map、屏/相机排线映射、ToF电源/中断与SPI共享检查。
- [ ] 完成 USB Hub 选择：H-A成品板 vs H-B GL3510 自研实际报价与板框；确认后C上行定义及CH318T级联的内部第五下行口。
- [ ] 确认9V/18–20W电源、USB端口供电能力/隔离速率、机器人支路和外电到舵机的板间路径；出具电源预算和器件选型计算。验证Body/Hub两颗MUX、源额度传递、充电滞回、限流和电池峰值；若不足，提交安全限制，不擅自增功率。
- [ ] 记录 50–60 元 Hub 与500元整机预算是否可行，所有价格含报价日期和起订条件。

### Phase 2 — 硬件、机械工程

- [ ] Core 按 §3 重建可编辑 KiCad 原理图/PCB，真实符号封装/3D；输出逐页原版与改版差异，不把原理图 PDF 直接当 PCB 布局。
- [ ] Body 按§4逐块建立原厂基线；仅Power优先改电源，Adapter/Ring/Touch保持；社区KiCad作参考或兼容载板，保留所有功能；输出逐板diff。
- [ ] Hub 按 §5 复用成熟板或自研，完成 CC/MUX、PD、Buck、限流及隔离电路；不增加AI板。
- [ ] CAD 完成正面堆叠、可拆Core、光窗、滑槽/锁扣、线缆固定和 USB 插头检查。
- [ ] ERC/DRC/完整 netlist diff；所有错误修复或书面解释，提供3D和装配检查图、BOM/CPL预览。参数不全时标 DRAFT。

### Phase 3 — 软件（可与 Phase 2 并行）

- [ ] 先原厂基线构建，再逐项移植新板级配置与驱动；缺硬件时先写 mock、协议和回放单元测试，不能声称硬件已跑通。
- [ ] 实现 ULD、ALS、手势状态机、屏幕亮度/锁屏优先级、真实舵机驱动和电源降级。
- [ ] 完成 PC Agent 事件、发现/认证、断线重连；USB CDC为默认，Wi-Fi可选图像/语音；实现§7.6并单独测试。
- [ ] 运行可执行测试：实际 `idf.py build`（在正确工具链中）、主机单元测试、静态检查、模拟/回放；保存日志。生成烧录与恢复说明、分区表和依赖版本。

### Phase 4 — 制造审批（用户明确确认后才开始实际制造）

- [ ] 完成精确元件的购买/样品验证、贴装服务确认、真实下单报价、功能差异确认；用户确认 BOM 和成本。
- [ ] 才生成 release 版 Gerber/drill/BOM/CPL、装配图、STEP/STL、固件二进制及 hash；不自动支付或提交工厂订单。
- [ ] 先制作必要试装件/测试样板，分板限流上电，依 §9 验收，记录实测后再合壳。

### Phase 5 — 实机与最终交接

- [ ] 完成 V01–V21，未测试标 `NOT_RUN`，失败标 `FAIL` 并记录原因；通过须有真实证据。
- [ ] 输出实际成本、零件来源、原厂差异、下一版改进与已知限制；明确哪些功能依赖PC、哪些可独立运行。
- [ ] 在用户工作区提供可重建的工程，而不是只有 PDF 或图片。

建议工程树（如果已有同类目录则复用，不无条件重建）：

```text
project/
  references/                 # 原件只读；按许可决定是否提交大文件
    m5stack/ community/ components/ hub/ purchased/
  docs/
    source_manifest.csv       # URL, commit/hash, revision, license
    requirements.md          # Rev D 基线与真实决策
    decision_log.md          # 已确认/待确认/取舍理由
    blockers.md              # 缺失型号/工具/未验证项
    core_netmap.csv          # 原图与实际GPIO、网名、位号差异
    camera_pinmap.csv        # 原J2与目标FPC逐针对应
    display_pinmap.csv
    power_budget.md
    pcb_change_register.csv  # KEEP/MODIFY/ADD/待核实
    body_*_netmap.csv        # 逐板原图与改版对应
    power_interface.md      # 电源额度、MUX控制、充电状态合同
    progress.md
  hardware/
    core/                    # .kicad_pro/.kicad_sch/.kicad_pcb、库、3D
    body/                    # adapter/power/ring/touch；社区参考独立保存
    hub/                     # 成品板集成文档或可编辑PCB
  mechanical/                # 原始STL、修改源/STEP/STL、fit_report.md
  firmware/                  # 原厂fork或已有工程、板级配置与驱动
  pc-agent/                  # 锁屏、通知、手势事件与映射
  bom/                       # 完整BOM、cost.csv、采购截图/报价索引
  tests/                     # mock、回放、硬件日志、验收结果
  manufacturing/             # DRAFT 与 RELEASE 分目录
```

## 11. 当前仍未解决的硬性阻塞与决策记录

| ID | 状态 | 必要输入或行动 |
|---|---|---|
| B01 | BLOCKED：屏幕 | 20元480×240、22Pin已提供；完整料号、控制IC、协议、FPC/触控/背光、外形未定；RGB并行需核对DVP资源冲突 |
| B02 | BLOCKED：相机 | 格士得DVP AF完整料号、pinout、电源/VCM、最近对焦和机械图 |
| B03 | BLOCKED：舵机、电池 | sgS0009/SCS0009标签与协议，50.44元双颗的真实峰值及尺寸；已有500–550mAh保护、倍率、温度检测 |
| B04 | PARTIAL：隔离 | CH318T已定；库存是否两颗、完整WCH参考电路、耦合件和隔离电源、级联枚举未验证 |
| B05 | PARTIAL：L5CX采购 | C3178303已指定；实际库存/≤70元报价、标准型SMT及光学工艺、盖板待实测 |
| B06 | BLOCKED：USB/源额度 | 有线数据已锁定；CH318T级联、Hub描述符、PC端口真实CC/PD额度和Core如何获取预算未验证；未知时保守降级 |
| B07 | BLOCKED：电源 | Body Ring/Adapter/Power/Core实际连接、电流额定、BAT路径和PMIC充电/NTC、TPS2117控制/切换/反灌、硬件限流需确认 |
| B08 | BLOCKED：Hub报价 | GL3510参考/配置、成熟板可得性，TPS2117及CH318T双芯片完整成本、实际板框；50–60元未锁价 |
| B09 | BLOCKED：原厂PCB | 原厂可编辑 PCB/Gerber、机械/天线/电极尺寸、PY32从机固件可得性未确认；功能保留为默认，缺件不得偷偷删减 |
| B10 | NOT_RUN：验证 | 当前只是实施任务书；未在用户工作区运行KiCad/ESP-IDF/实物测试 |

**本轮证据：** M05–M08原图、M04 P1/P2/P5/P6、TI TPS2117产品资料、WCH CH318产品表、社区 m5-pantilt公开路径已在文档修订时核对。其余链接继承Rev C索引，实际获取/许可证/commit/hash及精确封装仍由Codex Phase 0核实；不把参考索引当实际本地下载文件。

**完成定义：** Codex 应依据原始文件实际创建/修改工程、输出差异和验证记录。若某阶段被阻塞，明确列出所需的商品型号/文件或测试条件，交付其余已经完成的可检查工作。不得重复展开已取消的 NPU、额外相机、45W、复杂保护等旧方案；不得隐瞒任何原厂功能、机械或电路差异；用户未批准的删减不能作为默认交付。最终目标是可以维护、可以复现、可在预算内完成的桌面机器人及供电 Hub，而非未经验证的采购清单。
