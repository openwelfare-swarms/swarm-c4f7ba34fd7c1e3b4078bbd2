"""Right-padding helper."""


def pad_right(s, width, fillchar=' '):
    """Pad ``s`` on the right to ``width``, like ``str.ljust``.

    >>> pad_right('ab', 5)
    'ab   '
    >>> pad_right('ab', 5, '*')
    'ab***'
    >>> pad_right('abcdef', 3)
    'abcdef'
    """
    return s.ljust(width, fillchar)
