# 原件与工作区索引

2026-11-28 首次检查。根目录原来没有 Git 元数据，也没有根级 `AGENTS.md`。已有三个展开源码目录均保留原位置。已读取社区树自己的 `AGENTS.md` 和原厂固件构建说明。根工作区初始化为 `rev-d`，原件目录单独保存在工作区并通过 `.gitignore` 保护，避免误纳入工程提交。

| 材料 | 本地入口 | 用途 |
| --- | --- | --- |
| M5Stack 原厂源码 | `StackChan-main/firmware/`、`app/`、`remote/`、`server/` | 以 `firmware/` 为复用母版。分目录检查许可。 |
| 社区 Stack-chan | `stack-chan-develop/`，`schematics/m5-pantilt/` | develop 工作区原件。Rev D 的 v1.1.0 需按 manifest 同 develop 区分。 |
| HeliosH 指南 | `stackchan-diy-guide-main/pcb/m5-pantilt-v1.0/` | 可编辑参考板，含本地库和 `manufacture/jlcpcb/` 的完整参考输出。 |
| 官方 K151 资料 | `references/m5stack/` | Core/Body 原理图、结构 STL、尺寸图、BSP 和相关驱动，以实际下载记录为准。 |
| 器件依据 | `references/components/`、`references/hub/` | 存放下载到的原始数据表。 |
| 采购依据 | `references/purchased/` | 用实际商品链接、规格书、带尺寸实物图、标签及报价填充。 |
| 验证 | `work/verification/` | 未修改的源码及社区板副本产生的本机基线日志。 |

原件中的制造文件和历史 ERC/DRC 属于对应参考板。Rev D 的工程、制造文件及验证需由本分支重新产生。

`source_manifest.csv` 的 `LOCAL_VERIFIED` 表示该上游 commit 的所有常规 Git blob 都与已有本地目录一致。GitHub 归档读到的额外导出目录继续原样保留。M5_Hardware 归档范围是 K151 的十个结构文件，未记录为整仓镜像。原厂 StackChan 仓库许可按 `firmware/LICENSE`、`remote/code/LICENSE`、`server/LICENSE` 与第三方子目录分别核对，再决定发布范围。
