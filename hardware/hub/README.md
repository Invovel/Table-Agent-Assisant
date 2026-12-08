# Hub hardware · 充电与更新底座

[中文主页](../../README.zh-CN.md) · [English home](../../README.md) · [Credits / 作者与参考](../../docs/credits.md)

| Checkpoint / 阶段 | Files / 文件 | Scope / 范围 |
| --- | --- | --- |
| B+ layout review / 布局审查 | [76 × 46 mm top view](pcb-layout-76x46.png) | Saved layout review image showing placement and mounting geometry. 布局审查阶段的保存顶视图。 |
| Dec 3 Board1 USB7 CC | [EasyEDA Pro archive](board1-usb7-cc.epro2) · [Embedded PCB preview](board1-pcb-thumbnail.png) · [Readback](board1-usb7-cc-readback.json) | Open Board1 → PCB1 for the editable board. The picture is the archive thumbnail. 打开 Board1 → PCB1 查看可编辑板，图片为工程内置缩略图。 |
| Dec 3 Board1 single sheet / 单页版 | [EasyEDA Pro archive](board1-single-sheet.epro2) · [Schematic image](board1-schematic.png) · [ERC](board1-schematic-erc.json) | Separate schematic reading checkpoint. 独立原理图阅读版本。 |
| Earlier 42 mm assembly / 较早板卡装配 | [STEP draft](hub-42mm-draft.step) | Packaging reference for the earlier board. The enclosure and fit remain open. 较早板卡的包络参考，外壳与装配仍待设计验证。 |

The B+ changes retain portions of the local V1.3 baseline. See the credits for attribution. B+ 改版沿用部分本地 V1.3 基线，署名范围见来源页。

## Project improvements · 本项目改进项

1. Resolve the added USB-C front end and verify USB2/USB3 orientation, switching and enumeration. 收敛新增 USB-C 前端，验证正反插、切换及枚举。
2. Confirm the four-layer stack with the board shop, then check differential impedance, ground return and remaining DRC findings. 与板厂确认四层叠层，检查差分阻抗、地回流和剩余 DRC。
3. Match the dock enclosure to the selected PCB outline and actual mounting, connectors and cable clearances. Record material and fit decisions in the fit report. 按选定板框、实际安装孔和接口净空完成底座外壳，在配合报告登记材料和试装结果。 [Fit report](../../mechanical/fit_report.md)
