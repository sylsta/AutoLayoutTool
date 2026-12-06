# Layers extent

This mode frames the map on some layers of the project, for example your study area, whatever the
QGIS map shows.

Click the **layers extent** button ![](../assets/button_layers_extent.png){ width=20 } of the toolbar, or **Plugins → AutoLayoutTool → Create a new layout
based on the extent of selected layers…**. A window lists the layers of the project, in their groups.

## Choosing the layers

- Check the layers whose extent the map must cover. Checking a group checks all its layers.
- **Check all** and **Uncheck all** change every layer at once.
- Visible layers are checked when the window opens, **except online services and tiles** (WMS, WMTS,
  XYZ tiles such as OpenStreetMap, ArcGIS services, WCS, WFS, OGC API Features, vector tiles): a
  basemap usually covers the whole world and would give a world map. You can still check them.
- Layers with no extent (an empty or invalid layer) are greyed out. Tables without geometry are not
  listed.

The **OK** button is available once at least one layer is checked.

!!! note "Checked layers only frame the map"
    The checked layers are only used to compute the area of the map. As in the other modes, the map
    and the legend show the layers that are **visible** in QGIS. A layer hidden in QGIS can be checked:
    it frames the map, but does not appear on it.

## Buffer

**Buffer (% on each side)** adds space around the layers: 5 % (the default) adds 5 % of the width on
the left and on the right, and 5 % of the height at the top and at the bottom, so that the features do
not touch the frame of the map. The value can go from 0 to 50 %; the last value used is remembered.

## Details

- Layers in another projection are reprojected into the projection of the project before their extents
  are combined. A layer that cannot be reprojected is ignored, with a message.
- A single point gives an area of 1 km × 1 km around it; points on a line give a square area.
- When the project has no layer, or no layer with a spatial extent, the window does not open and a
  message says why.
