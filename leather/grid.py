import math
import os
import xml.etree.ElementTree as ET

import leather.svg as svg
from leather import theme
from leather.utils import IPythonSVG


class Grid:
    """
    A container for a set of :class:`.Chart` instances that are rendered in a
    grid layout.
    """
    def __init__(self):
        self._charts = []

    def add_one(self, chart):
        """
        Add a :class:`.Chart` to the grid.
        """
        pass

    def add_many(self, charts):
        """
        Add a sequence of charts to this grid.
        """
        pass

    def to_svg(self, path=None, width=None, height=None):
        """
        Render the grid to an SVG.

        The :code:`width` and :code:`height` arguments refer to the size of the
        entire grid. The size of individual charts will be inferred
        automatically.

        See :meth:`.Chart.to_svg` for arguments.
        """
        pass
