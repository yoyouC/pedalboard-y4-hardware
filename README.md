# Y4 · MYGO Pedalboard 硬件

60 × 75 mm 自制效果器 PCB。配 ESP32-A1S-ES8388 模组、ST7789 竖屏、SW1 / SW2 双键和 CH340C。对应固件仓 esp32-a1s-guitar-pedalboard 的 boards/y4 分支，构建目标 build-y4-v3。请参考 [Y4 板型指南](https://github.com/yoyouC/esp32-a1s-guitar-pedalboard/blob/boards/y4/docs/boards/y4.md) 和 [项目主页](https://github.com/yoyouC/esp32-a1s-guitar-pedalboard) 选择相同版次的配套源码。

| 文件 | 用途 |
|---|---|
| [EasyEDA Pro 源工程](design/Y4-60x75.epro2) | 原理图、PCB 和项目内引用的库，参考编辑器 4.1.117 |
| [Gerber](fabrication/Compact-60x75-Gerber.zip) | 两层板制板文件 |
| [BOM](fabrication/Compact-60x75-BOM.csv) | 物料和供应商料号 |
| [CPL](fabrication/Compact-60x75-CPL.csv) | 元件坐标、朝向及贴装面 |

## 复刻前请读

1. 生产资料对应 60 × 75 mm 版本。源工程内部沿用早期名称 Guitar Pedal Rev D Sampler。请按本目录文件和尺寸识别，不要混用旧板数据。
2. BOM 与 CPL 各含 54 个位号。U3 列入坐标表，但没有供应商料号。参考样机使用另购的 ESP32-A1S-ES8388（8 MB Flash，ESP32-D0WD-V3），手工补焊。确认模组版本、天线方向和贴装选项，逐项核实替代料、插座、屏幕和模块是否包含在订单内。
3. J3 是乐器输入，对应左声道。J4 是单声道输出，接音箱。J7 顺序为 GND、3V3、SCK、MOSI、RST、DC、CS、BL。按屏幕规格确认 J8 的背光选择。J2 的三个标识为 BOOT、GND、EN。请结合原理图和丝印核对。
4. 板上两个按键接 GPIO36、GPIO34。屏幕竖装 240 × 320。固件与 Audio Kit 不可混刷。
5. 运行 `python3 verify.py` 核对摘要、工程文档、制板文件及位号。源设计有实物样机。公开包只将编辑器 client 和 user 元数据通用化，保留原理图与布线记录和生产文件。该检查不能代替在 EDA 编辑器中重新打开、检查 DRC、对照实物和首件验收。

## 许可

自有硬件设计按 [CERN-OHL-P-2.0](LICENSE) 提供。项目内 LCSC 元件资料保留供应商来源和适用条款。未包含订单、个人照片、固件备份、外壳和宣传素材。使用或修改设计时请保留相应声明，并记录修改。

## 核对接口和焊盘

[焊盘网络表](design/connected-pads.csv)按网络名列出 PCB 中实际分配的 164 个焊盘，合计 38 个网络。表中的数字是器件焊盘号。模组焊盘号与 GPIO 编号分别使用，空接焊盘不列入表格。检查脚本读取归档中的最新记录并处理删除，再与该表逐项比较。

| 功能 | 归档中的对应关系 |
|---|---|
| 吉他输入 | J3.2 为 GTR_TIP，经过模拟输入级到 U3.22 的 ADC_L。U3.21 空接。固件选择 L |
| 音箱输出 | U3.27 为 DAC_L，经过模拟输出级到 J4.2 的 AMP_TIP。U3.28 空接 |
| 启动和复位 | J2.1 为 BOOT_PAD，J2.2 为 GND，J2.3 为 ESP_EN |
| 显示 | J7 从 1 到 8 依次为 GND、3V3、TFT_SCK、TFT_MOSI、TFT_RST、TFT_DC、TFT_CS、TFT_BL |
| 按键 | SW1 与 SW2 经过各自的输入网络到 U3.4 的 FS1_N、U3.5 的 FS2_N |

本版提供含原理图页的 EasyEDA Pro 源工程。网络表便于快速检索，可结合原理图查看电路。离线检查不判断走线几何、实际焊接和模拟性能。提交生产前请在编辑器中复查原理图与 PCB 并运行 DRC。
