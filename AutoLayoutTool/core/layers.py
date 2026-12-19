#! python3  # noqa: E265

"""
Layers used to frame the map: which layers have an extent, which are basemaps,
and the combined extent of a set of layers in the project CRS.
"""

# PyQGIS
from qgis.core import QgsCoordinateTransform, QgsCsException, QgsProject, QgsRectangle, QgsUnitTypes

# project
from ..toolbelt.qgis_compat import DISTANCE_M
from . import geometry

# Half size (in metres) of the extent used when the selected layers have a zero-size extent (e.g. a single point)
MIN_HALF_EXTENT_M = 500

# Data providers of online services and tiles (WMS / WMTS / XYZ tiles all use the 'wms' provider)
ONLINE_PROVIDERS = {
    "wms",
    "arcgismapserver",
    "arcgisfeatureserver",
    "wcs",
    "wfs",
    "oapif",
    "xyzvectortiles",
    "arcgisvectortileservice",
    "mbtilesvectortiles",
    "vtpkvectortiles",
}


def layer_has_extent(layer):
    """
    :return: True if the layer can be used to compute an extent
    """
    return layer is not None and layer.isValid() and layer.isSpatial() and not layer.extent().isNull()


def is_online_or_tiles(layer):
    """
    :return: True for online services and tiled layers (basemaps), which usually cover a much larger area
             than the data and should not drive the layout extent by default
    """
    try:
        if layer.providerType() in ONLINE_PROVIDERS:
            return True
    except AttributeError:
        # Oldest QGIS 3 versions: providerType() only exists for vector and raster layers
        pass
    try:
        # Imported here: this class does not exist in the oldest QGIS 3 versions
        from qgis.core import QgsVectorTileLayer

        return isinstance(layer, QgsVectorTileLayer)
    except ImportError:
        return False


def layers_extent(layers, buffer_percent, project=None):
    """
    Combined extent of the layers, in the project CRS, enlarged by buffer_percent on each side
    :param layers: list of QgsMapLayer
    :param buffer_percent: float, % of width / height added on each side
    :param project: QgsProject, the current project by default
    :return: the extent (None if no layer has a usable extent), and the names of the layers
             that could not be reprojected (ignored)
    :rtype: QgsRectangle or None, list of str
    """
    project = project or QgsProject.instance()
    dest_crs = project.crs()
    if not dest_crs.isValid() and layers:
        dest_crs = layers[0].crs()
    extent = None
    not_reprojected = []
    for layer in layers:
        if not layer_has_extent(layer):
            continue
        layer_extent = layer.extent()
        if layer.crs().isValid() and layer.crs() != dest_crs:
            try:
                transform = QgsCoordinateTransform(layer.crs(), dest_crs, project)
                layer_extent = transform.transformBoundingBox(layer_extent)
            except QgsCsException:
                not_reprojected.append(layer.name())
                continue
        if layer_extent.isNull() or not layer_extent.isFinite():
            continue
        if extent is None:
            extent = QgsRectangle(layer_extent)
        else:
            extent.combineExtentWith(layer_extent)
    if extent is None:
        return None, not_reprojected

    point_half_size = MIN_HALF_EXTENT_M * QgsUnitTypes.fromUnitToUnitFactor(DISTANCE_M, dest_crs.mapUnits())
    xmin, ymin, xmax, ymax = geometry.enlarged_extent(
        extent.xMinimum(),
        extent.yMinimum(),
        extent.xMaximum(),
        extent.yMaximum(),
        buffer_percent,
        point_half_size,
    )
    return QgsRectangle(xmin, ymin, xmax, ymax), not_reprojected
