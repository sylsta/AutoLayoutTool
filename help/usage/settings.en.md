# Settings

Open the settings with the **settings** button ![](../assets/button_config.png){ width=20 } of the toolbar, **Plugins → AutoLayoutTool →
AutoLayoutTool custom configuration**, or ++ctrl+"*"++.

## Layout options

| Setting | Default | Role |
|---|---|---|
| North arrow | Top left corner | Corner of the map where the north arrow is placed, or *None* |
| Scale bar | Top right corner | Corner of the scale bar, or *None* |
| Legend | Bottom left corner | Corner of the legend, or *None* |
| Legend title | Legend | Title shown at the top of the legend |
| Margin (mm) | 10 | Minimum space between the map and the edge of the page (0 to 200 mm) |
| Layout name | Automatic Layout | Name of the created layouts |
| Layout size | QGIS default | Page size (A4, A3, Letter…); *QGIS default* uses the size QGIS gives to new layouts, shown in brackets |
| Round map scale | yes | Rounds the scale up to 1:25 000, 1:50 000… The map keeps its size and shows a little more than the chosen area |
| Legend limited to what the map shows | yes | Hides the symbols and layers that are not visible on the map |

The default legend title and layout name are shown in the QGIS language. Once changed, they are
kept as typed.

Two elements cannot share a corner: choosing a corner already used sets the other element to *None*.

When the margin leaves no room for the map on the chosen page, no layout is created and a message says
so.

## User interface options

**Show configuration icon in toolbar** and **Show help icon in toolbar** hide or show these two buttons.
The menu entries stay available.

## Saving the settings

- **OK** applies the settings until QGIS is closed.
- **Save values** keeps them for the next sessions. They are stored in your QGIS profile, so plugin
  updates keep them.
- **Restore default values** puts the default values back in the window; the saved values are removed
  when you click **OK**, and kept if you click **Cancel**.

The window opens with the settings in use, including those applied with **OK** without saving;
**Cancel** leaves them unchanged.

## Visual help

The **help** button ![](../assets/button_help.png){ width=20 } of the toolbar, **Plugins → AutoLayoutTool → AutoLayoutTool
visual help** or ++ctrl+shift+f4++ shows an animation of
the plugin at work.

## Online help

**Plugins → AutoLayoutTool → AutoLayoutTool online help** opens this documentation in the web browser,
in the language of QGIS when it is available, in English otherwise.
The same entry is in the QGIS menu **Help → Plugins → AutoLayoutTool**.
