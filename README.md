# Y4 · MYGO Pedalboard 硬件

60 × 75 mm 自制效果器 PCB。配 ESP32-A1S-ES8388 模组、ST7789 竖屏、SW1 / SW2 双键和 CH340C。对应固件仓 esp32-a1s-guitar-pedalboard 的 boards/y4 分支，构建目标 build-y4-v3。请从项目发布页取得相同版次的配套固件。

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
