import unittest


class LeatherTestCase(unittest.TestCase):
    """
    Unittest case for quickly asserting logic about charts.
    """
    def render_chart(self, chart):
        """
        Verify the column names in the given table match what is expected.
        """
        pass

    def parse_svg(self, text):
        pass

    def assertElementCount(self, svg, selector, count):
        pass

    def assertTickLabels(self, svg, orient, compare):
        pass
