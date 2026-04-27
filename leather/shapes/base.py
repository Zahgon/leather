import xml.etree.ElementTree as ET

from leather import theme


class Shape:
    """
    Base class for shapes that can be used to render data :class:`.Series`.
    """
    def validate_series(self, series):
        """
        Verify this shape can be used to render a given series.
        """
        raise NotImplementedError

    def to_svg(self, width, height, x_scale, y_scale, series, palette):
        """
        Render this shape to an SVG.
        """
        raise NotImplementedError

    def legend_to_svg(self, series, palette):
        """
        Render the legend entries for these shapes.
        """
        pass


def style_function(datum):
    """
    This example shows how to define a function to specify style values for
    individual data points.

    :param datum:
        A :class:`.Datum` instance for the data row.
    """
    pass
