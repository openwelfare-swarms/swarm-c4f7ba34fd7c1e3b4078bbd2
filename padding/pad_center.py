"""Center-padding helper."""


def pad_center(s, width, fillchar=' '):
    """Center ``s`` in ``width`` using ``fillchar``, like ``str.center``.

    >>> pad_center('ab', 6)
    '  ab  '
    >>> pad_center('abc', 6, '*')
    '*abc**'
    >>> pad_center('ab', 5, '-')
    '--ab-'
    >>> pad_center('abcdef', 3)
    'abcdef'
    """
    return s.center(width, fillchar)
