#! python3  # noqa: E265

"""Layout geometry: orientation, map size, margins, extent, positions (no QGIS needed)."""

import itertools
import unittest

from AutoLayoutTool.core import geometry


def placed_margins(page_width, page_height, map_width, map_height, ratio):
    """Margins once the map is placed: QgsLayoutItemMap.setExtent() keeps the width and
    recomputes the height from the extent proportions, then the map is centred."""
    map_height = map_width / ratio
    return geometry.centred_offset(page_width, map_width), geometry.centred_offset(page_height, map_height)


class TestOrientation(unittest.TestCase):
    def test_is_landscape(self):
        self.assertTrue(geometry.is_landscape(2, 1))
        self.assertFalse(geometry.is_landscape(1, 2))
        self.assertFalse(geometry.is_landscape(1, 1))  # square: portrait, as before

    def test_oriented_page_size(self):
        self.assertEqual(geometry.oriented_page_size(210, 297, landscape=True), (297, 210))
        self.assertEqual(geometry.oriented_page_size(297, 210, landscape=False), (210, 297))
        self.assertEqual(geometry.oriented_page_size(210, 297, landscape=False), (210, 297))


class TestFitMapSize(unittest.TestCase):
    def test_example(self):
        """A4 landscape, 10 mm margin, extent ratio 1.2: exactly 10 mm at the top and bottom."""
        width, height = geometry.fit_map_size(1.2, 1.0, 297, 210, 10)
        self.assertAlmostEqual(height, 190)
        self.assertAlmostEqual(width, 228)
        margin_x, margin_y = placed_margins(297, 210, width, height, 1.2)
        self.assertAlmostEqual(margin_x, 34.5)
        self.assertAlmostEqual(margin_y, 10)

    def test_margin_never_below_requested(self):
        """Margins are never smaller than requested, and exact on the limiting axis."""
        pages = [(210, 297), (297, 210), (420, 297), (216, 279)]
        ratios = [0.2, 0.5, 0.7, 0.9, 1, 1.1, 1.2, 1.41, 2, 3, 5]
        for (page_w, page_h), margin, ratio in itertools.product(pages, [0, 5, 10, 25], ratios):
            page_w, page_h = geometry.oriented_page_size(page_w, page_h, geometry.is_landscape(ratio, 1))
            width, height = geometry.fit_map_size(ratio, 1.0, page_w, page_h, margin)
            margin_x, margin_y = placed_margins(page_w, page_h, width, height, ratio)
            with self.subTest(page=(page_w, page_h), margin=margin, ratio=ratio):
                self.assertGreaterEqual(margin_x, margin - 1e-9)
                self.assertGreaterEqual(margin_y, margin - 1e-9)
                self.assertLess(min(abs(margin_x - margin), abs(margin_y - margin)), 1e-9)

    def test_proportions_of_the_extent(self):
        """The map has the extent proportions: setExtent() then does not resize it (see add_map)."""
        width, height = geometry.fit_map_size(0.187, 0.0536, 297, 210, 10)
        self.assertAlmostEqual(width / height, 0.187 / 0.0536)
        self.assertAlmostEqual(width, 277)

    def test_no_room(self):
        self.assertIsNone(geometry.fit_map_size(1, 1, 210, 297, 105))
        self.assertIsNone(geometry.fit_map_size(1, 1, 210, 297, 200))
        self.assertIsNone(geometry.fit_map_size(0, 1, 210, 297, 10))
        self.assertIsNone(geometry.fit_map_size(1, 0, 210, 297, 10))


class TestEnlargedExtent(unittest.TestCase):
    def test_no_buffer(self):
        self.assertEqual(geometry.enlarged_extent(0, 0, 200, 80, 0, 500), (0, 0, 200, 80))

    def test_buffer_on_each_side(self):
        for value, expected in zip(geometry.enlarged_extent(0, 0, 100, 50, 5, 500), (-5, -2.5, 105, 52.5)):
            self.assertAlmostEqual(value, expected)

    def test_single_point(self):
        self.assertEqual(geometry.enlarged_extent(1000, 2000, 1000, 2000, 0, 500), (500, 1500, 1500, 2500))

    def test_aligned_points(self):
        """A null dimension gets the size of the other one: square extent."""
        self.assertEqual(geometry.enlarged_extent(0, 10, 40, 10, 0, 500), (0, -10, 40, 30))
        self.assertEqual(geometry.enlarged_extent(10, 0, 10, 40, 0, 500), (-10, 0, 30, 40))


class TestUniqueName(unittest.TestCase):
    def test_free_name(self):
        self.assertEqual(geometry.unique_name("Automatic Layout", []), "Automatic Layout")
        self.assertEqual(geometry.unique_name("Automatic Layout", ["Other"]), "Automatic Layout")

    def test_increment(self):
        self.assertEqual(geometry.unique_name("A", ["A"]), "A (1)")
        self.assertEqual(geometry.unique_name("A", ["A", "A (1)", "A (2)"]), "A (3)")
        self.assertEqual(geometry.unique_name("A", ["A", "A (2)"]), "A (1)")


class TestPositions(unittest.TestCase):
    MAP = (10, 20, 200, 150)  # x, y, width, height

    def test_map_corner(self):
        left, top, right, bottom = 10, 20, 210, 170
        self.assertEqual(geometry.map_corner(0, left, top, right, bottom), (0, 10, 20))
        self.assertEqual(geometry.map_corner(1, left, top, right, bottom), (1, 210, 20))
        self.assertEqual(geometry.map_corner(2, left, top, right, bottom), (2, 10, 170))
        self.assertEqual(geometry.map_corner(3, left, top, right, bottom), (3, 210, 170))
        self.assertEqual(geometry.map_corner(9, left, top, right, bottom), (0, 10, 20))  # unknown: top left

    def test_scalebar(self):
        x, y, w, h = self.MAP
        self.assertEqual(geometry.scalebar_position(0, x, y, w, h, 40, 10), (13, 25))
        self.assertEqual(geometry.scalebar_position(1, x, y, w, h, 40, 10), (168, 25))
        self.assertEqual(geometry.scalebar_position(2, x, y, w, h, 40, 10), (13, 158))
        self.assertEqual(geometry.scalebar_position(3, x, y, w, h, 40, 10), (168, 158))
        self.assertIsNone(geometry.scalebar_position(geometry.NO_PLACEMENT, x, y, w, h, 40, 10))

    def test_north_arrow(self):
        x, y, w, h = self.MAP
        self.assertEqual(geometry.north_arrow_position(0, x, y, w, h, 8, 13), (13, 23))
        self.assertEqual(geometry.north_arrow_position(1, x, y, w, h, 8, 13), (199, 23))
        self.assertEqual(geometry.north_arrow_position(2, x, y, w, h, 8, 13), (13, 155))
        self.assertEqual(geometry.north_arrow_position(3, x, y, w, h, 8, 13), (199, 155))
        self.assertIsNone(geometry.north_arrow_position(geometry.NO_PLACEMENT, x, y, w, h, 8, 13))

    def test_elements_inside_the_map(self):
        """Every element placed in a corner stays inside the map frame."""
        x, y, w, h = self.MAP
        for placement in range(4):
            for position, (ew, eh) in (
                (geometry.scalebar_position(placement, x, y, w, h, 40, 10), (40, 10)),
                (geometry.north_arrow_position(placement, x, y, w, h, 8, 13), (8, 13)),
            ):
                with self.subTest(placement=placement, size=(ew, eh)):
                    self.assertGreaterEqual(position[0], x)
                    self.assertGreaterEqual(position[1], y)
                    self.assertLessEqual(position[0] + ew, x + w)
                    self.assertLessEqual(position[1] + eh, y + h)


class TestRoundedScale(unittest.TestCase):
    def test_next_round_scale(self):
        for scale, expected in (
            (23847, 25000),
            (25001, 30000),
            (51000, 75000),
            (76000, 100000),
            (812, 1000),
            (1.2, 1.5),
            (12345678, 15000000),
        ):
            with self.subTest(scale=scale):
                self.assertAlmostEqual(geometry.rounded_scale(scale), expected)

    def test_round_scale_is_kept(self):
        """A round scale stays the same, also with a tiny floating point error."""
        for scale in (1000, 25000, 100000, 25000.0001, 99999.9999):
            with self.subTest(scale=scale):
                self.assertAlmostEqual(geometry.rounded_scale(scale), round(scale))

    def test_never_cuts_nor_shrinks_too_much(self):
        for exponent in range(0, 900):
            scale = 10 ** (exponent / 100)
            ratio = geometry.rounded_scale(scale) / scale
            self.assertGreaterEqual(ratio, 1 - 1e-6)
            self.assertLessEqual(ratio, 1.5 + 1e-3)

    def test_unusable_scale(self):
        self.assertEqual(geometry.rounded_scale(0), 0)
        self.assertEqual(geometry.rounded_scale(float("inf")), float("inf"))


if __name__ == "__main__":
    unittest.main()
