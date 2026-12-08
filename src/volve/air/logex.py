"""Logex (Logical Expressions)

Logex is internally represented as an expression tree of nodes.

Logex - Base class for Logex objects
Atom  - Atomic predicate (terminal/leaf node)
And   - Combination for binary AND expression (internal/branch node)
Or    - Combination for binary OR  expression (internal/branch node)
Xor   - Combination for binary XOR expression (internal/branch node)
Not   - Wrapper     for unary  NOT expression (internal/branch node)
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


class Logex:
    """Base class for all logical expression nodes."""
    __hash__ = object.__hash__

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Logex):
            return NotImplemented
        return self(other)

    def __ne__(self, other: object) -> bool:
        if isinstance(other, Logex):
            return NotImplemented
        return not self(other)

    def __and__(self, other: Logex) -> And:
        return And(self, other)

    def __or__(self, other: Logex) -> Or:
        return Or(self, other)

    def __xor__(self, other: Logex) -> Xor:
        return Xor(self, other)

    def __invert__(self) -> Not:
        return Not(self)

    def __call__(self, value: Any) -> bool:
        return _evaluate(self, value)

    def __repr__(self) -> str:
        return _format(self)

# --- Logex node dataclasses (Atom, And, Or, Not) ---

@dataclass(frozen=True, repr=False, eq=False)
class Atom(Logex):
    """Terminal Logex node.

    predicate: single parameter lambda
    desc: string representation
    """
    predicate: Callable[[Any], bool]
    # Build the repr here maybe? even in REPL source will exist in env?
    # Parsing the AST of the predicate fails if it's a bytecode object
    desc: str = "<no desc>"


@dataclass(frozen=True, repr=False, eq=False)
class And(Logex):
    """Internal Logex node for binary AND expression."""
    left: Logex
    right: Logex


@dataclass(frozen=True, repr=False, eq=False)
class Or(Logex):
    """Internal Logex node for binary OR expression."""
    left: Logex
    right: Logex


@dataclass(frozen=True, repr=False, eq=False)
class Xor(Logex):
    """Internal Logex node for binary XOR expression."""
    left: Logex
    right: Logex


@dataclass(frozen=True, repr=False, eq=False)
class Not(Logex):
    """Wrapper Logex node for unary NOT expression."""
    inner: Logex

# --- Logex internal functions ---

def _evaluate(node: Logex, value: Any) -> bool:
    """Evaluate Logex nodes; Recursively evaluate internal nodes."""
    match node:
        case Atom(predicate=predicate):
            return predicate(value)
        case And(left=l, right=r):
            return _evaluate(l, value) and _evaluate(r, value)
        case Or(left=l, right=r):
            return _evaluate(l, value) or _evaluate(r, value)
        case Xor(left=l, right=r):
            return _evaluate(l, value) != _evaluate(r, value)
        case Not(inner=i):
            return not _evaluate(i, value)
        case _:
            raise TypeError(f"Logex - Unknown node: {node!r}")


def _format(node: Logex) -> str:
    """Return formatted string representation for a Logex."""
    match node:
        case Atom(desc=desc):
            return f"({desc})"
        case And(left=l, right=r):
            return f"{_format(l)} & {_format(r)}"
        case Or(left=l, right=r):
            return f"{_format(l)} | {_format(r)}"
        case Xor(left=l, right=r):
            return f"{_format(l)} ^ {_format(r)}"
        case Not(inner=i):
            return f"~{_format(i)}"
        case _:
            raise TypeError(f"Logex - Unknown node: {node!r}")

