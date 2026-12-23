#! python3  # noqa: E265

"""
Build the elements of the print layout: page, map, legend, scale bar and north arrow.

These functions show no message to the user: they return what the caller needs to
report (see plugin_main.py), so that translations stay in one place.
"""

# standard library
import math

# PyQGIS
from qgis.core import (
    QgsLayerTree,
    QgsLayoutItemLegend,
    QgsLayoutItemMap,
    QgsLayoutItemPicture,
    QgsLayoutItemScaleBar,
    QgsLayoutPoint,
    QgsLayoutSize,
    QgsProject,
    QgsUnitTypes,
)
from qgis.PyQt.QtGui import QColor

# project
from ..toolbelt.qgis_compat import (
    LAYOUT_MM,
    PAGE_LANDSCAPE,
    PAGE_PORTRAIT,
    REF_LOWER_LEFT,
    REF_LOWER_RIGHT,
    REF_UPPER_LEFT,
    REF_UPPER_RIGHT,
)
from . import geometry

# Reference point of the legend for each corner: the legend is anchored by this corner
_LEGEND_REFERENCE = {
    geometry.TOP_LEFT: REF_UPPER_LEFT,
    geometry.TOP_RIGHT: REF_UPPER_RIGHT,
    geometry.BOTTOM_LEFT: REF_LOWER_LEFT,
    geometry.BOTTOM_RIGHT: REF_LOWER_RIGHT,
}


def set_page_orientation(layout, landscape, page_size_name):
    """
    Set the size and orientation of the first page of the layout.
    :param layout: QgsPrintLayout, initialised with initializeDefaults()
    :param landscape: bool
    :param page_size_name: str, page size registry name ('A4'...); '' keeps the QGIS default size
    :return: page width, page height (mm), and False if page_size_name is unknown (default size used)
    :rtype: float, float, bool
    """
    orientation = PAGE_LANDSCAPE if landscape else PAGE_PORTRAIT
    page = layout.pageCollection().page(0)
    # Empty page size = keep the size QGIS gives to new layouts (initializeDefaults())
    use_default = not page_size_name
    known = True
    if not use_default and not page.setPageSize(page_size_name, orientation):
        known = False
        use_default = True
    if use_default:
        # Apply orientation to the default page size itself, which may have no name in the registry
        size = page.pageSize()
        width, height = geometry.oriented_page_size(size.width(), size.height(), landscape)
        page.setPageSize(QgsLayoutSize(width, height, size.units()))
    # pageSize() keeps the unit of the page size, which is pixels for the screen sizes (1920x1080...):
    # read the real size of the page item instead, and convert it to millimetres
    page_size = layout.convertFromLayoutUnits(page.rect().size(), LAYOUT_MM)
    return page_size.width(), page_size.height(), known


def round_map_scale(my_map):
    """
    Give the map a round scale (1:25 000 instead of 1:23 847), without changing its size on the page:
    the extent grows around its centre, nothing is cut.
    :param my_map: QgsLayoutItemMap, with its size and extent already set
    """
    target = geometry.rounded_scale(my_map.scale())
    # setScale() resizes the extent by a ratio. With a geographic CRS, the length of a degree depends
    # on the latitude, so one call may not give the exact scale: repeat, 2 or 3 times are enough.
    for _ in range(5):
        current = my_map.scale()
        if not math.isfinite(current) or current <= 0 or abs(current / target - 1) < 1e-7:
            break
        my_map.setScale(target)


def add_map(layout, extent, page_width, page_height, map_width, map_height, round_scale=False):
    """
    Add the map to the layout, centred on the page
    :param layout: QgsLayout
    :param extent: QgsRectangle, map extent
    :param page_width: float, mm
    :param page_height: float, mm
    :param map_width: float, mm, margins already removed
    :param map_height: float, mm, margins already removed
    :param round_scale: bool, True to use a round scale, see round_map_scale()
    :return: map item, x and y position, width and height (mm) of the map on the page
    :rtype: QgsLayoutItemMap, float, float, float, float
    """
    my_map = QgsLayoutItemMap(layout)
    # Use attemptResize(), not setRect(): QGIS stores the item size internally and only attemptResize()
    # updates it. With setRect(), the stored size stays at 0 x 0 and refresh() shrinks the map to nothing
    # (setExtent() does not resize the map when its proportions already match the extent, as here).
    my_map.attemptResize(QgsLayoutSize(map_width, map_height, LAYOUT_MM))
    # setExtent() keeps the width and recomputes the height from the extent proportions
    my_map.setExtent(extent)
    if round_scale:
        round_map_scale(my_map)
    my_map.refresh()
    real_width = my_map.rect().size().width()
    real_height = my_map.rect().size().height()
    x = geometry.centred_offset(page_width, real_width)
    y = geometry.centred_offset(page_height, real_height)
    my_map.setBackgroundColor(QColor(255, 255, 255, 255))
    my_map.setFrameEnabled(True)
    my_map.attemptMove(QgsLayoutPoint(x, y, LAYOUT_MM))
    layout.addLayoutItem(my_map)
    return my_map, x, y, real_width, real_height


def fill_legend_group(target, source):
    """
    Recursively copy visible groups and layers of the project layer tree into the legend tree.
    Uses QgsLayerTree.isGroup()/isLayer() instead of comparing nodeType() to ints,
    which does not work with PyQt6 enums (QGIS 4).
    :param target: QgsLayerTreeGroup, legend group to fill
    :param source: QgsLayerTreeGroup, project group to read
    """
    for node in source.children():
        if not node.itemVisibilityChecked():
            continue
        if QgsLayerTree.isGroup(node):
            subgroup = target.addGroup(node.name())
            fill_legend_group(subgroup, node)
            if not subgroup.children():
                # No visible layer in this group: do not show an empty group title
                target.removeChildNode(subgroup)
        elif QgsLayerTree.isLayer(node) and node.layer() is not None:
            target.addLayer(node.layer())


def add_legend(layout, map_x, map_y, map_width, map_height, title, placement, filter_map=None):
    """
    Add the legend to the layout, in a corner of the map
    :param layout: QgsLayout
    :param map_x: float, map left position (mm)
    :param map_y: float, map top position (mm)
    :param map_width: float, mm
    :param map_height: float, mm
    :param title: str
    :param placement: int, 0 top left, 1 top right, 2 bottom left, 3 bottom right
    :param filter_map: QgsLayoutItemMap or None, only show the symbols visible on this map
    :return: QgsLayoutItemLegend
    """
    legend = QgsLayoutItemLegend(layout)
    legend.setTitle(title)
    legend.setId("legend")
    legend.setAutoUpdateModel(False)
    group = legend.model().rootGroup()
    group.clear()
    fill_legend_group(group, QgsProject.instance().layerTreeRoot())
    if filter_map is not None:
        # Option "Only show items inside linked maps" of QGIS. The filter is applied when the legend is
        # drawn, and QGIS then adapts the size of the legend to what is left.
        legend.setLinkedMap(filter_map)
        legend.setLegendFilterByMapEnabled(True)
    layout.addItem(legend)
    legend.adjustBoxSize()
    legend.setFrameEnabled(True)

    # The legend size is often not known yet at this point (sizeWithUnits() returns 0), so it can not be
    # used to compute the position. Instead, anchor the legend by the corner matching its placement:
    # attemptMove() places this reference point, and it stays fixed when the legend is resized later.
    corner, x, y = geometry.map_corner(placement, map_x, map_y, map_x + map_width, map_y + map_height)
    legend.setReferencePoint(_LEGEND_REFERENCE[corner])
    legend.attemptMove(QgsLayoutPoint(x, y, LAYOUT_MM))
    legend.refresh()
    return legend


def add_scalebar(layout, my_map, map_x, map_y, map_width, map_height, placement):
    """
    Add the scale bar to the layout, in a corner of the map
    :param layout: QgsLayout
    :param my_map: QgsLayoutItemMap, the map the scale bar is linked to
    :param map_x: float, map left position (mm)
    :param map_y: float, map top position (mm)
    :param map_width: float, mm
    :param map_height: float, mm
    :param placement: int, 0 top left, 1 top right, 2 bottom left, 3 bottom right
    :return: QgsLayoutItemScaleBar
    """
    # The constructor already calls applyDefaultSettings(). Calling it again after applyDefaultSize()
    # resets the units to "unknown".
    scalebar = QgsLayoutItemScaleBar(layout)
    scalebar.setStyle("Single Box")
    scalebar.setLinkedMap(my_map)
    # Let QGIS pick the unit from the map CRS and scale: m / km for metric and geographic CRS
    # (distances are computed on the ellipsoid), ft / mi for imperial CRS
    units = scalebar.guessUnits()
    # Sets units, a rounded segment length (bar = 1/5 of map width) and resizes the item
    scalebar.applyDefaultSize(units)
    try:
        scalebar.setUnitLabel(QgsUnitTypes.toAbbreviatedString(units))
    except (AttributeError, TypeError):
        # Keep the label set by applyDefaultSize()
        pass
    scalebar.update()
    layout.addLayoutItem(scalebar)
    size = scalebar.rect().size()
    position = geometry.scalebar_position(placement, map_x, map_y, map_width, map_height, size.width(), size.height())
    if position is not None:
        scalebar.attemptMove(QgsLayoutPoint(position[0], position[1], LAYOUT_MM))
    return scalebar


def add_north_arrow(layout, svg_path, map_x, map_y, map_width, map_height, placement):
    """
    Add the north arrow to the layout, in a corner of the map
    :param layout: QgsLayout
    :param svg_path: str, path of the north arrow picture
    :param map_x: float, map left position (mm)
    :param map_y: float, map top position (mm)
    :param map_width: float, mm
    :param map_height: float, mm
    :param placement: int, 0 top left, 1 top right, 2 bottom left, 3 bottom right
    :return: QgsLayoutItemPicture
    """
    north = QgsLayoutItemPicture(layout)
    north.setPicturePath(str(svg_path))
    layout.addLayoutItem(north)
    north.attemptResize(QgsLayoutSize(8, 13, LAYOUT_MM))
    size = north.rect().size()
    position = geometry.north_arrow_position(
        placement, map_x, map_y, map_width, map_height, size.width(), size.height()
    )
    if position is not None:
        north.attemptMove(QgsLayoutPoint(position[0], position[1], LAYOUT_MM))
    return north
