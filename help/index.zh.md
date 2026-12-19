---
hide:
  - navigation
---

# AutoLayoutTool

![AutoLayoutTool 标志](assets/AutoLayoutTool_logo.png){ align=left width=96 }

**AutoLayoutTool** 是一个 QGIS 插件，只需单击一次即可创建打印布局：所选区域的地图，附带图例、比例尺和
指北针。地图大小经过计算，在页边距内填满页面；页面方向（纵向或横向）随区域形状而定。

[快速入门](quickstart.md){ .md-button .md-button--primary }
[安装](install.md){ .md-button }

![AutoLayoutTool 运行演示](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## 选择区域的三种方式

| 模式 | 地图区域 |
|---|---|
| 当前范围 | QGIS 地图当前显示的内容 |
| 矩形 | 在地图上绘制的矩形 |
| 图层范围 | 在列表中勾选的图层的范围，四周留有空白 |

参见[创建布局](usage/create.md)和[图层范围](usage/layers.md)。

## 主要功能

- 页面方向取决于区域形状；页面大小取自设置或 QGIS 默认大小。
- 地图在页边距内尽可能大，并居中于页面。
- 图例包含可见图层及其分组，比例尺使用合适的单位（m、km、ft、mi），并添加指北针。
- 各元素所在的地图角、图例标题、页边距、布局名称和页面大小均可在[设置](usage/settings.md)中调整。
- 比例尺取整（1:25 000、1:50 000 等），图例仅包含地图上显示的内容；两者均可关闭。
- 支持 QGIS 3.0 至 4.99；界面提供中文、英文、法文、西班牙文、意大利文、葡萄牙文、俄文、希腊文和阿拉伯文。

## 如何引用

如果您在工作中使用了 AutoLayoutTool，请按以下格式引用：

> Théry, S. *AutoLayoutTool: one-click print layout creator for QGIS* [QGIS plugin]. CNRS, UMR 5281
> ART-Dev. <https://doi.org/10.13140/RG.2.2.25576.55047/1>

请注明所用版本。[CITATION.cff](https://github.com/sylsta/AutoLayoutTool/blob/main/CITATION.cff) 文件包含完整的引用元数据；在 GitHub 上，*Cite this repository*
按钮可给出 APA 和 BibTeX 格式的引用。

作者：Sylvain Théry ([ORCID](https://orcid.org/0000-0001-5511-7343), [HAL](https://cv.hal.science/sylvain-thery),
[Google Scholar](https://scholar.google.fr/citations?user=n4aZu84AAAAJ)).
