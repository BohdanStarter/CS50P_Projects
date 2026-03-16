import pytest
from um import count

def test_count():
    assert count("um, hello, World Um") == 2
    assert count("Um! You look so um, yummy") == 2
