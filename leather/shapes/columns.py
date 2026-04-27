import xml.etree.ElementTree as ET

from leather.data_types import Number, Text
from leather.series import CategorySeries
from leather.shapes.base import Shape
from leather.utils import X, Y


class Columns(Shape):
    """
    Render a series of data as columns.

    :param fill_color:
        The color to fill the columns. You may also specify a
        :func:`.style_function`.
    """
    def __init__(self, fill_color=None):
        self._fill_color = fill_color

    def validate_series(self, series):
        """
        Verify this shape can be used to render a given series.
        """
        pass

    def to_svg(self, width, height, x_scale, y_scale, series, palette):
        """
        Render columns to SVG elements.
        """
        pass
