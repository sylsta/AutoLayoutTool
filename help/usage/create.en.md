# Creating a layout

AutoLayoutTool creates a layout from an area of the map, chosen in one of three ways. The layout is
the same whatever the mode: only the area of the map changes.

| Button | Mode | Menu entry (**Plugins → AutoLayoutTool**) | Shortcut |
|---|---|---|---|
| ![Current extent](../assets/button_layout.png){ width=24 } | Current extent | Create a new layout based on current extent | ++ctrl+exclam++ |
| ![Rectangle](../assets/button_rectangle.png){ width=24 } | Rectangle | *(toolbar only)* | |
| ![Layers extent](../assets/button_layers_extent.png){ width=24 } | Layers extent | Create a new layout based on the extent of selected layers… | |

## Current extent

The map of the layout shows what the QGIS map shows. Zoom and pan the QGIS map first, then click the
button.

## Rectangle

1. Click the rectangle button ![](../assets/button_rectangle.png){ width=20 } of the toolbar: it stays pressed.
2. On the QGIS map, press the mouse button, drag, then release: the layout is created from the
   rectangle you drew.

The tool stays active, so you can draw several rectangles in a row. Click the button again to leave it.
A simple click, without dragging, draws nothing: AutoLayoutTool asks you to click and drag.

## Layers extent

A window lists the layers of the project: the map of the layout covers the extent of the layers you
check, with a buffer around it. See [Layers extent](layers.md).

## What the layout holds

- **Page**: the page size set in the [settings](settings.md) (by default, the size QGIS gives to new
  layouts), in landscape orientation when the area is wider than high, in portrait orientation
  otherwise.
- **Map**: as large as possible on the page, the margin being kept on every side, and centred. The
  margin is exact on one side and larger on the other one, since the map keeps the proportions of the
  area.
- **Legend**: the visible layers of the project, in their groups. Groups with no visible layer are
  left out. The legend is anchored by its corner on the corner of the map, so it stays inside the map
  whatever its size.
- **Scale bar**: its unit is chosen by QGIS from the projection and the scale of the map: metres or
  kilometres for metric and geographic projections, feet or miles for imperial ones.
- **North arrow**.

Each element can be placed in another corner of the map, or left out: see [Settings](settings.md).

## Name of the layout

The layout gets the name set in the settings (*Automatic Layout* by default). If a layout or a report
with this name already exists, AutoLayoutTool asks what to do:

- **Delete existing**: the former layout is replaced;
- **Create '*name* (1)'**: the new layout gets the next free number;
- **Cancel**: nothing is created.
