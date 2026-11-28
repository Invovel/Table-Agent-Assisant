# K151 结构基线 · DRAFT

M5_Hardware 的十个 STL 已按上游 commit 归档。以下为逐件解析二进制 STL 顶点所得包络，轴按各文件局部坐标。按官方工程的毫米单位记录。完整装配外形以官方整机尺寸图和实物复测为准。

| 官方件 | 三角面 | 局部包络 X × Y × Z（mm） |
| --- | ---: | --- |
| Base | 17446 | 47.964 × 55.964 × 11.100 |
| BaseCover | 5400 | 44.400 × 52.400 × 3.151 |
| BearingFixture | 1164 | 3.100 × 16.000 × 14.000 |
| LightGuideBar-A | 576 | 5.000 × 31.000 × 5.318 |
| LightGuideBar-B | 708 | 5.000 × 31.000 × 5.318 |
| MainBody | 16494 | 54.000 × 46.700 × 54.000 |
| ServoArm | 3744 | 4.500 × 23.983 × 14.000 |
| ServoBody | 6478 | 46.498 × 45.992 × 35.800 |
| ServoCover | 1280 | 30.100 × 35.050 × 8.800 |
| ServoSideCover | 1216 | 34.504 × 3.000 × 26.000 |

改版定位先在原厂 `Base` 和 `BaseCover` 上建立底座装配基准，再把 Hub 作为可拆滑槽总成。保留轴承、舵机轴线、光带和原厂线束路径。短 USB 线在静止底座侧安排固定、插拔行程和弯曲体积。LCD/CTP 和镜头窗取决于来料尺寸，当前尚未分配孔位。装配公差、旋转扫掠、结构干涉和插拔均 `NOT_RUN`。

[官方结构数据](https://github.com/m5stack/M5_Hardware/tree/master/Products/K151_StackChan/Structures) · [官方整机尺寸图](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1205/Model_Size.pdf)
