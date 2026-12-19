#! python3  # noqa: E265

"""
Layout geometry: page orientation, map size and scale, extent enlargement, element positions.

Pure Python, without QGIS: every function works on numbers (millimetres on the page,
map units for extents), so that it can be unit tested without QGIS.
"""

import math

# Corners of the map, as numbered in the settings (0 to 3); 4 means "none"
TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT, NO_PLACEMENT = range(5)

# First figures of round scales, e.g. 2.5 for 1:25 000 and 1:250 000. Two neighbours are never more
# than 1.5 times apart, so that rounding never shrinks the content of the map too much.
ROUND_SCALE_STEPS = (1, 1.5, 2, 2.5, 3, 4, 5, 7.5, 10)


def is_landscape(extent_width: float, extent_height: float) -> bool:
    """Landscape page when the extent is wider than high."""
    return extent_width > extent_height


def oriented_page_size(width: float, height: float, landscape: bool) -> tuple:
    """Page size (width, height) with the long side horizontal for a landscape page."""
    short_side, long_side = sorted((width, height))
    return (long_side, short_side) if landscape else (short_side, long_side)


def rounded_scale(scale: float) -> float:
    """
    Round a map scale to the next round one: 23847 gives 25000 (1:25 000).
    The denominator is never reduced (apart from the tiny errors of floating point
    numbers): the map shows the whole extent, plus a little more around it.
    :param scale: float, scale denominator
    :return: float, round denominator; scale itself if it is not a usable number
    """
    if not math.isfinite(scale) or scale <= 0:
        return scale
    power = 10.0 ** math.floor(math.log10(scale))
    for step in ROUND_SCALE_STEPS:
        if step * power >= scale * (1 - 1e-6):
            return step * power
    return 10 * power


def fit_map_size(extent_width, extent_height, page_width, page_height, margin):
    """
    Largest map size with the proportions of the extent that fits in the page minus the margins.
    The margin is exact on the limiting axis and larger on the other one (the map is centred).
    :param extent_width: float, map units
    :param extent_height: float, map units
    :param page_width: float, mm
    :param page_height: float, mm
    :param margin: float, mm on each side
    :return: (map_width, map_height) in mm, or None if the margins leave no room for the map
    :rtype: tuple or None
    """
    available_width = page_width - 2 * margin
    available_height = page_height - 2 * margin
    if available_width <= 0 or available_height <= 0 or extent_width <= 0 or extent_height <= 0:
        return None
    ratio = extent_width / extent_height
    map_width = available_width
    map_height = map_width / ratio
    if map_height > available_height:
        map_height = available_height
        map_width = map_height * ratio
    return map_width, map_height


def centred_offset(page_size: float, item_size: float) -> float:
    """Position of an item centred on the page, along one axis."""
    return (page_size - item_size) / 2


def enlarged_extent(xmin, ymin, xmax, ymax, buffer_percent, point_half_size):
    """
    Extent enlarged by buffer_percent of its width and height on each side.

    A zero-size extent (a single point) gets point_half_size on each side of the point;
    an extent with one zero dimension (aligned points) gets the size of the other one.
    :param buffer_percent: float, % of the width / height added on each side
    :param point_half_size: float, map units, half size around a single point
    :return: (xmin, ymin, xmax, ymax)
    :rtype: tuple
    """
    width, height = xmax - xmin, ymax - ymin
    if width == 0 and height == 0:
        # Single point: use a fixed size around it
        half_width = half_height = point_half_size
    else:
        # Aligned points: give the null dimension the size of the other one
        half_width = (width or height) / 2
        half_height = (height or width) / 2
    # Buffer on each side
    half_width *= 1 + 2 * buffer_percent / 100
    half_height *= 1 + 2 * buffer_percent / 100
    center_x, center_y = (xmin + xmax) / 2, (ymin + ymax) / 2
    return center_x - half_width, center_y - half_height, center_x + half_width, center_y + half_height


def unique_name(base_name: str, existing_names) -> str:
    """
    Name not used yet, made by adding an increment suffix if needed
    :param base_name: the base layout name
    :param existing_names: names already used
    :return: e.g. 'Automatic Layout', 'Automatic Layout (1)', 'Automatic Layout (2)'...
    """
    existing = set(existing_names)
    if base_name not in existing:
        return base_name
    increment = 1
    while f"{base_name} ({increment})" in existing:
        increment += 1
    return f"{base_name} ({increment})"


def map_corner(placement: int, left: float, top: float, right: float, bottom: float) -> tuple:
    """
    Corner of the map for a placement (0 top left, 1 top right, 2 bottom left, 3 bottom right).
    Any other value gives the top left corner.
    :return: (placement, x, y)
    """
    corners = {
        TOP_LEFT: (left, top),
        TOP_RIGHT: (right, top),
        BOTTOM_LEFT: (left, bottom),
        BOTTOM_RIGHT: (right, bottom),
    }
    if placement not in corners:
        placement = TOP_LEFT
    x, y = corners[placement]
    return placement, x, y


def scalebar_position(placement, map_x, map_y, map_width, map_height, bar_width, bar_height):
    """
    Top left position of the scale bar in a corner of the map, or None for "none" (placement 4).
    The offsets (3, 2 and 15 mm) are those of the previous versions.
    """
    if placement == TOP_LEFT:
        return 3 + map_x, map_y - bar_height + 15
    if placement == TOP_RIGHT:
        return map_width + map_x - bar_width - 2, map_y - bar_height + 15
    if placement == BOTTOM_LEFT:
        return 3 + map_x, map_height + map_y - bar_height - 2
    if placement == BOTTOM_RIGHT:
        return map_width + map_x - bar_width - 2, map_height + map_y - bar_height - 2
    return None


def north_arrow_position(placement, map_x, map_y, map_width, map_height, arrow_width, arrow_height):
    """
    Top left position of the north arrow in a corner of the map, or None for "none" (placement 4).
    The offsets (3 and 2 mm) are those of the previous versions.
    """
    if placement == TOP_LEFT:
        return 3 + map_x, 3 + map_y
    if placement == TOP_RIGHT:
        return map_width + map_x - arrow_width - 3, 3 + map_y
    if placement == BOTTOM_LEFT:
        return 3 + map_x, map_height + map_y - arrow_height - 2
    if placement == BOTTOM_RIGHT:
        return map_width + map_x - arrow_width - 3, map_height + map_y - arrow_height - 2
    return None
