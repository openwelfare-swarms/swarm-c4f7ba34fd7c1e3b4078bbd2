def pad_left(s, width, fillchar=" "):
    """Pad s on the left to width, like str.rjust.

    >>> pad_left("ab", 5)
    '   ab'
    >>> pad_left("ab", 5, "*")
    '***ab'
    >>> pad_left("abcdef", 3)
    'abcdef'
    """
    return s.rjust(width, fillchar)
