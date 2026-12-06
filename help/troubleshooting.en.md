# Troubleshooting

AutoLayoutTool shows its messages in the message bar, above the map. The details are written in the
QGIS log: **View → Panels → Log Messages**, tab *AutoLayoutTool*. Join this log to a bug report.

| Message | Cause and solution |
|---|---|
| *No loaded data - aborting* | The area of the map is empty (no layer, or a map with no extent). Load a layer or zoom on your data. |
| *Click and drag on the map to draw a rectangle* | The rectangle tool received a simple click. Press the mouse button, drag, then release. |
| *Margin (… mm) is too large for the page size - aborting* | The margins leave no room for the map. Lower the margin or choose a larger page in the [settings](usage/settings.md). |
| *Unknown page size '…' - using QGIS default page size* | The saved page size does not exist in this QGIS. Choose a page size again in the settings. |
| *There is no layer in the project* / *There is no layer with a spatial extent in the project* | The layers extent mode needs at least one layer with geometries. |
| *Layer '…' could not be reprojected - ignored* | The layer cannot be converted into the projection of the project; check its projection. |
| *Could not compute an extent for the selected layers* | None of the checked layers has a usable extent. |
| *Layout creation failed: …* | Unexpected error. Report it with the content of the log. |

## The basemap gives a world map

In the layers extent mode, uncheck the online services and tiles (OpenStreetMap, WMS…): their extent is
often the whole world. They are unchecked by default.

## The legend lists too many layers

The legend shows the layers visible in QGIS. Hide the layers you do not want before creating the
layout, or edit the legend in the layout designer.

## Reporting a bug

Report bugs on the [issue tracker](https://github.com/sylsta/AutoLayoutTool/issues), with your QGIS
version, the steps to reproduce the problem and the content of the *AutoLayoutTool* tab of the log.
