#! python3  # noqa: E265

"""Layout elements built with a real QGIS (run in the QGIS Docker image of the CI).

Usage from the repo root folder, in a QGIS Python environment:

    python3 -m pytest tests/qgis
"""

import math
import unittest

from qgis.testing import start_app

start_app()

# PyQGIS (after start_app)
from qgis.core import (  # noqa: E402
    QgsApplication,
    QgsCoordinateReferenceSystem,
    QgsFeature,
    QgsGeometry,
    QgsPointXY,
    QgsPrintLayout,
    QgsProject,
    QgsRectangle,
    QgsVectorLayer,
)

# project
from AutoLayoutTool.core import geometry, layout_builder  # noqa: E402
from AutoLayoutTool.core.layers import is_online_or_tiles, layer_has_extent, layers_extent  # noqa: E402


def point_layer(points, crs="EPSG:2154", name="points"):
    """Memory point layer with the given (x, y) points."""
    layer = QgsVectorLayer(f"Point?crs={crs}", name, "memory")
    features = []
    for x, y in points:
        feature = QgsFeature()
        feature.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(x, y)))
        features.append(feature)
    layer.dataProvider().addFeatures(features)
    layer.updateExtents()
    return layer


class TestLayoutBuilder(unittest.TestCase):
    def setUp(self):
        self.project = QgsProject.instance()
        self.project.clear()
        self.project.setCrs(QgsCoordinateReferenceSystem("EPSG:4326"))
        self.layout = QgsPrintLayout(self.project)
        self.layout.initializeDefaults()
        # extent of the bug report: map collapsed to 0 x 0 mm, extent with nan
        self.extent = QgsRectangle(6.7421655825, 43.4017963332, 6.9294611175, 43.4553836668)

    def build_map(self, margin=10):
        landscape = geometry.is_landscape(self.extent.width(), self.extent.height())
        page_width, page_height, known = layout_builder.set_page_orientation(self.layout, landscape, "")
        self.assertTrue(known)
        size = geometry.fit_map_size(self.extent.width(), self.extent.height(), page_width, page_height, margin)
        return (
            page_width,
            page_height,
            size,
            layout_builder.add_map(self.layout, self.extent, page_width, page_height, size[0], size[1]),
        )

    def test_page_orientation(self):
        width, height, known = layout_builder.set_page_orientation(self.layout, True, "")
        self.assertTrue(known)
        self.assertGreater(width, height)
        width, height, known = layout_builder.set_page_orientation(self.layout, False, "A3")
        self.assertTrue(known)
        self.assertAlmostEqual(width, 297)
        self.assertAlmostEqual(height, 420)

    def test_map_fits_every_page_size(self):
        """Regression: screen sizes (1920x1080...) are in pixels and were read as millimetres."""
        for entry in QgsApplication.pageSizeRegistry().entries():
            with self.subTest(page_size=entry.name):
                layout = QgsPrintLayout(self.project)
                layout.initializeDefaults()
                width, height, known = layout_builder.set_page_orientation(layout, True, entry.name)
                self.assertTrue(known)
                size = geometry.fit_map_size(self.extent.width(), self.extent.height(), width, height, 10)
                my_map = layout_builder.add_map(layout, self.extent, width, height, size[0], size[1])[0]
                page = layout.pageCollection().page(0).rect()
                frame = my_map.mapRectToScene(my_map.rect())
                self.assertGreaterEqual(min(frame.left(), frame.top()), 10 - 1e-3)
                self.assertLessEqual(frame.right(), page.width() - 10 + 1e-3)
                self.assertLessEqual(frame.bottom(), page.height() - 10 + 1e-3)

    def test_unknown_page_size(self):
        width, height, known = layout_builder.set_page_orientation(self.layout, True, "no such size")
        self.assertFalse(known)
        self.assertGreater(width, height)

    def test_map_keeps_its_size(self):
        """Regression: with setRect() the map collapsed to 0 x 0 mm and its extent became nan."""
        page_width, page_height, size, (my_map, x, y, width, height) = self.build_map()
        self.assertAlmostEqual(width, size[0], places=3)
        self.assertAlmostEqual(height, size[1], places=3)
        extent = my_map.extent()
        for value in (extent.xMinimum(), extent.yMinimum(), extent.xMaximum(), extent.yMaximum()):
            self.assertTrue(math.isfinite(value))
        self.assertGreater(my_map.scale(), 0)
        # centred, never closer to the edge than the margin
        self.assertAlmostEqual(x, (page_width - width) / 2)
        self.assertGreaterEqual(min(x, y), 10 - 1e-6)

    def test_round_scale(self):
        """Round scale: same size on the page, the whole extent is still visible."""
        for crs, extent in (
            ("EPSG:4326", self.extent),
            ("EPSG:2154", QgsRectangle(700000, 6600000, 712345, 6607000)),
        ):
            with self.subTest(crs=crs):
                self.project.setCrs(QgsCoordinateReferenceSystem(crs))
                page_width, page_height, _ = layout_builder.set_page_orientation(self.layout, True, "A4")
                size = geometry.fit_map_size(extent.width(), extent.height(), page_width, page_height, 10)
                my_map, _, _, width, height = layout_builder.add_map(
                    self.layout, extent, page_width, page_height, size[0], size[1], round_scale=True
                )
                self.assertAlmostEqual(my_map.scale() / geometry.rounded_scale(my_map.scale()), 1, places=5)
                self.assertAlmostEqual(width, size[0], places=3)
                self.assertAlmostEqual(height, size[1], places=3)
                self.assertTrue(my_map.extent().contains(extent))

    def test_scalebar_is_valid(self):
        _, _, _, (my_map, x, y, width, height) = self.build_map()
        scalebar = layout_builder.add_scalebar(self.layout, my_map, x, y, width, height, geometry.BOTTOM_LEFT)
        self.assertGreater(scalebar.unitsPerSegment(), 0)
        self.assertIs(scalebar.linkedMap(), my_map)

    def test_legend_anchored_on_the_map_corner(self):
        _, _, _, (my_map, x, y, width, height) = self.build_map()
        legend = layout_builder.add_legend(self.layout, x, y, width, height, "Legend", geometry.BOTTOM_RIGHT)
        position = legend.positionWithUnits()
        self.assertAlmostEqual(position.x(), x + width, places=3)
        self.assertAlmostEqual(position.y(), y + height, places=3)

    def test_legend_filter(self):
        """The legend is only linked to the map and filtered when asked."""
        _, _, _, (my_map, x, y, width, height) = self.build_map()
        corner = geometry.BOTTOM_LEFT
        legend = layout_builder.add_legend(self.layout, x, y, width, height, "Legend", corner, my_map)
        self.assertTrue(legend.legendFilterByMapEnabled())
        self.assertIsNotNone(legend.linkedMap())
        legend = layout_builder.add_legend(self.layout, x, y, width, height, "Legend", corner)
        self.assertFalse(legend.legendFilterByMapEnabled())

    def test_north_arrow(self):
        from AutoLayoutTool.__about__ import DIR_PLUGIN_ROOT

        _, _, _, (my_map, x, y, width, height) = self.build_map()
        svg = DIR_PLUGIN_ROOT / "resources" / "images" / "north-arrow.svg"
        north = layout_builder.add_north_arrow(self.layout, svg, x, y, width, height, geometry.TOP_LEFT)
        self.assertAlmostEqual(north.positionWithUnits().x(), x + 3, places=3)


class TestLayers(unittest.TestCase):
    def setUp(self):
        self.project = QgsProject.instance()
        self.project.clear()
        self.project.setCrs(QgsCoordinateReferenceSystem("EPSG:2154"))

    def test_layer_has_extent(self):
        self.assertTrue(layer_has_extent(point_layer([(700000, 6600000)])))
        self.assertFalse(layer_has_extent(point_layer([])))
        self.assertFalse(layer_has_extent(None))

    def test_memory_layer_is_not_a_basemap(self):
        self.assertFalse(is_online_or_tiles(point_layer([(700000, 6600000)])))

    def test_extent_with_buffer(self):
        layer = point_layer([(700000, 6600000), (700100, 6600050)])
        extent, not_reprojected = layers_extent([layer], 5, self.project)
        self.assertEqual(not_reprojected, [])
        self.assertAlmostEqual(extent.xMinimum(), 699995)
        self.assertAlmostEqual(extent.xMaximum(), 700105)
        self.assertAlmostEqual(extent.yMinimum(), 6599997.5)

    def test_single_point(self):
        extent, _ = layers_extent([point_layer([(700000, 6600000)])], 0, self.project)
        self.assertAlmostEqual(extent.width(), 1000)
        self.assertAlmostEqual(extent.height(), 1000)

    def test_reprojection(self):
        """A layer in another CRS is reprojected into the project CRS."""
        layer = point_layer([(3.0, 46.0), (3.1, 46.1)], crs="EPSG:4326")
        extent, not_reprojected = layers_extent([layer], 0, self.project)
        self.assertEqual(not_reprojected, [])
        self.assertTrue(650000 < extent.center().x() < 750000)  # Lambert-93 easting near 3°E

    def test_no_usable_layer(self):
        extent, _ = layers_extent([point_layer([])], 5, self.project)
        self.assertIsNone(extent)


if __name__ == "__main__":
    unittest.main()
