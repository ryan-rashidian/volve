"""Unit test: Logex"""

import pytest

from volve.air.logex import Logex, Atom
from volve.air.nom import Nom

_ = Nom()

child = _ < 18
senior = _ >= 65
adult = ~child & ~senior
not_child = adult | senior
dependent = child ^ senior

# --- Test native call syntax ---

def test_call():
    assert adult(18)
    assert child(17)
    assert senior(65)
    assert not_child(20)
    assert dependent(70)
    assert dependent(10)

# --- Test equality call syntax ---

def test_equality():
    assert 18 == adult
    assert 17 != adult
    assert 17 == child
    assert 18 != child
    assert 65 == senior
    assert 64 != senior
    assert 20 == not_child
    assert 17 != not_child
    assert 70 == dependent
    assert 30 != dependent

# --- Test Atom constructor ---

def fn1(x: int) -> bool:
    return 18 <= x < 65


def fn2(x: int) -> bool:
    return x >= 18 and x < 65


adult1 = Atom(fn1, "18 <= _ < 65")
adult2 = Atom(fn2, "18 <= _ < 65")
adult3 = Atom(lambda x: 18 <= x < 65, "18 <= _ < 65")


def test_atom_constructor():
    assert 18 == adult1
    assert 17 != adult1
    assert 65 != adult1
    assert 18 == adult2
    assert 17 != adult2
    assert 65 != adult2
    assert 18 == adult3
    assert 17 != adult3
    assert 65 != adult3

