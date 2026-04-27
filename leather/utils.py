from collections import namedtuple
from datetime import date, datetime, timedelta
from decimal import Decimal

try:
    __IPYTHON__
    from IPython.display import SVG as IPythonSVG
except (NameError, ImportError):
    def IPythonSVG(x):
        return x


# Shorthand
ZERO = Decimal('0')
NINE_PLACES = Decimal('1e-9')

#: X data dimension index
X = 0

#: Y data dimension index
Y = 1

#: Z data dimension index
Z = 2


DIMENSION_NAMES = ['X', 'Y', 'Z']

#: Data structure for representing margins or other CSS-edge like properties
Box = namedtuple('Box', ['top', 'right', 'bottom', 'left'])

#: Data structure for a single series data point
Datum = namedtuple('Datum', ['i', 'x', 'y', 'z', 'row'])

#: Dummy object used in place of a series when rendering legends for categories
DummySeries = namedtuple('DummySeries', ['name'])


def to_year_count(d):
    """
    date > n years
    """
    pass


def from_year_count(n, t=date):
    """
    n years > date
    """
    pass


def to_month_count(d):
    """
    date > n months
    """
    pass


def from_month_count(n, t=date):
    """
    n months > date
    """
    pass


def to_day_count(d):
    """
    date > n days
    """
    pass


def from_day_count(n, t=date):
    """
    n days > date
    """
    pass


def to_hour_count(d):
    """
    date > n hours
    """
    pass


def from_hour_count(n, t=datetime):
    """
    n hours > date
    """
    pass


def to_minute_count(d):
    """
    date > n minutes
    """
    pass


def from_minute_count(n, t=datetime):
    """
    n minutes > date
    """
    pass


def to_second_count(d):
    """
    date > n seconds
    """
    pass


def from_second_count(n, t=datetime):
    """
    n seconds > date
    """
    pass


def to_microsecond_count(d):
    """
    date > n microseconds
    """
    pass


def from_microsecond_count(n, t=datetime):
    """
    n microseconds > date
    """
    pass
