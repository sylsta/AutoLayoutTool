# Quick start

1. Open a QGIS project and zoom on the area you want to print.
2. Click the **Create a new layout based on current extent** button of the AutoLayoutTool toolbar, or
   press ++ctrl+exclam++.
3. The layout opens in the layout designer, ready to print or export.

The layout holds:

- the map, as large as possible inside the margins (10 mm by default), centred on the page;
- the legend, with the visible layers and groups (bottom left corner by default);
- the scale bar, in metres, kilometres, feet or miles depending on the map (top right corner by default);
- the north arrow (top left corner by default).

The page is in landscape orientation when the area is wider than high, in portrait orientation
otherwise.

!!! tip "A layout with the same name already exists"
    The layout is named *Automatic Layout* by default. When a layout with this name already exists,
    AutoLayoutTool asks whether to delete it or to create *Automatic Layout (1)*.

To frame the map differently, draw a rectangle or use the extent of some layers: see
[Creating a layout](usage/create.md). To move the elements, change the margin, the page size or the
names, see [Settings](usage/settings.md).
