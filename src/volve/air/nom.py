"""Nom - Nominal object

"The aNomymous constructor."

Special constructor object that turns a Python expression into an assigned
definition for a volve expression. An underscore identifier is the recommended
convention. For example:
_ = Nom()
But traditional constructors can be used as well if preferred:
_ > 42 is equivalent to Atom(lambda v: v > other)
"""

from .logex import Logex, Atom


class Nom:
    """Nominal object (anonymous Pod value).

    Overrides operators to contruct Logex objects.
    """
    __hash__ = object.__hash__

    def __eq__(self, other) -> Logex: #type:ignore[override]
        return Atom(lambda v: v == other, f"_ == {other!r}")

    def __ne__(self, other) -> Logex: #type:ignore[override]
        return Atom(lambda v: v != other, f"_ != {other!r}")

    def __lt__(self, other) -> Logex:
        return Atom(lambda v: v < other, f"_ < {other!r}")

    def __gt__(self, other) -> Logex:
        return Atom(lambda v: v > other, f"_ > {other!r}")

    def __le__(self, other) -> Logex:
        return Atom(lambda v: v <= other, f"_ <= {other!r}")

    def __ge__(self, other) -> Logex:
        return Atom(lambda v: v >= other, f"_ >= {other!r}")

