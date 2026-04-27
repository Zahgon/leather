import xml.etree.ElementTree as ET

from leather import theme
from leather.data_types import Text
from leather.series import CategorySeries
from leather.shapes.base import Shape
from leather.utils import X, Y


class Line(Shape):
    """
    Render a series of data as a line.

    :param stroke_color:
        The color to stroke the lines. If not provided, default chart colors
        will be used.
    :param width:
        The width of the lines. Defaults to :data:`.theme.default_line_width`.
    """
    def __init__(self, stroke_color=None, width=None, stroke_dasharray=None):
        self._stroke_color = stroke_color
        self._width = width or theme.default_line_width
        self._stroke_dasharray = stroke_dasharray or theme.default_stroke_dasharray

    def validate_series(self, series):
        """
        Verify this shape can be used to render a given series.
        """
        pass

    def _new_path(self, stroke_color):
        """
        Start a new path.
        """
        pass

    def to_svg(self, width, height, x_scale, y_scale, series, palette):
        """
        Render lines to SVG elements.
        """
        pass
