import pytest
from bank import value

def test_output():
    assert value("Hello") == 0
    assert value("Htey") == 20
    assert value("what's up?") == 100
