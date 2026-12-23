"""Pod object.

Conditional Nom checker.
"""

from .logex import Atom
from collections.abc import Callable, Sequence


class Pod(Atom):
    """Single conditional check on a Nom value.

    Check whether a wildcard the satisfies condition.
    Example: (_ < 0)
    """
    def __init__(self, predicate: Callable) -> None:
        super().__init__(predicate);

